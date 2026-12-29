#!/usr/bin/env python3
"""pagola — Python fallback CLI: render HTML templates to PDF via blood-browser.

Fallback for machines where the native `pagola` binary will not execute
(wrong CPU architecture, older macOS/glibc, OS protections such as
Gatekeeper or Smart App Control blocking the unsigned binary). The native binary remains
the primary distribution; this script ships in the same tarball and is only
run by the agent when the binary fails (see SKILL.md, "Troubleshooting").

It implements the render/doctor/templates/version/update commands with the
same semantics as `src/main.blood` (which was ported from this implementation):
  * data binding (JSON -> {{placeholders}} and {{#each}} loops, HTML-escaped)
  * template discovery (PAGOLA_TEMPLATES, installed share, cwd templates/)
  * doctor: engine presence, version, and a smoke render
The `deck` generator is NOT ported: it needs the native binary
(`src/deck.blood`); the fallback says so and exits 2 instead of guessing.
The blood-browser engine is still a native binary — if it will not execute
on the machine either, no CLI (native or Python) can render.
Exit codes: 0 ok, 2 usage/template/data, 3 engine missing, 4 render failed.
Python >= 3.9, standard library only. Run: python3 pagola.py ... (`py` on Windows).
"""
import argparse
import hashlib
import html
import json
import os
import platform
import re
import shutil
import ssl
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

VERSION = "0.12.0"  # keep in sync with the VERSION file and src/main.blood
PINNED_ENGINE = "0.1.12"

TOKEN_RE = re.compile(r"\{\{\s*([^}]+?)\s*\}\}")
EACH_OPEN_RE = re.compile(r"\{\{#each\s+([^}]+?)\s*\}\}")
EACH_TOKEN_RE = re.compile(r"\{\{#each\s+[^}]+\}\}|\{\{/each\s*\}\}")
PAPER_HINT_RE = re.compile(r"(?:pagola|blood-pdf):paper\s+([0-9a-zA-Z.]+(?:\s+[0-9a-zA-Z.]+)?)")


class UserError(Exception):
    def __init__(self, message, code=2):
        super().__init__(message)
        self.code = code


# --------------------------------------------------------------------------
# template engine (escaping by construction, like html.Buffer in fondasi)
# --------------------------------------------------------------------------
def _lookup(data, path, missing):
    cur = data
    for part in path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            missing.append(path)
            return ""
    return cur


def render_template(text, data):
    """Substitute {{dotted.path}} (HTML-escaped) and {{#each list}} blocks.

    Loops may nest (e.g. slides -> bullets, chapters -> paragraphs).
    Inside a loop, {{field}} resolves against the innermost item first,
    then outer items, then the root data; {{@index}} is the 1-based index
    of the innermost loop; {{.}} is a scalar item itself. Missing keys
    raise UserError listing every missing path — agents can then fix the
    data file in one pass.
    """
    missing = []

    def resolve(key, chain):
        if key in (".", "@value"):
            return chain[0] if chain else ""
        first = key.split(".")[0]
        for ctx in chain:
            if isinstance(ctx, dict) and first in ctx:
                return _lookup(ctx, key, missing)
        return _lookup(data, key, missing)

    def substitute_vars(segment, chain, index):
        def rep(m):
            key = m.group(1).strip()
            if key == "@index":
                return str(index) if index is not None else ""
            if key.startswith("#") or key.startswith("/"):
                missing.append("unsupported syntax: {{" + key + "}}")
                return ""
            return html.escape(str(resolve(key, chain)))
        return TOKEN_RE.sub(rep, segment)

    def render_segment(segment, chain, index):
        out = []
        pos = 0
        while True:
            m = EACH_OPEN_RE.search(segment, pos)
            if not m:
                break
            out.append(substitute_vars(segment[pos:m.start()], chain, index))
            path = m.group(1).strip()
            depth = 1
            scan = m.end()
            body_end = None
            after = None
            while True:
                nm = EACH_TOKEN_RE.search(segment, scan)
                if not nm:
                    raise UserError("template syntax: {{#each " + path + "}} is not closed with {{/each}}")
                if nm.group(0).startswith("{{#"):
                    depth += 1
                else:
                    depth -= 1
                    if depth == 0:
                        body_end = nm.start()
                        after = nm.end()
                        break
                scan = nm.end()
            body = segment[m.end():body_end]
            items = resolve(path, chain)
            if not isinstance(items, list):
                if path not in missing:
                    missing.append(path + " (not a list for #each)")
                items = []
            for idx, item in enumerate(items):
                out.append(render_segment(body, [item] + chain, idx + 1))
            pos = after
        out.append(substitute_vars(segment[pos:], chain, index))
        return "".join(out)

    result = render_segment(text, [], None)
    if missing:
        uniq = sorted(set(missing))
        raise UserError("missing data for placeholder: " + ", ".join(uniq))
    return result


def paper_hint(text):
    """Optional default paper size declared by a template itself:
    <!-- pagola:paper 338.7mm 190.5mm -->"""
    m = PAPER_HINT_RE.search(text)
    return m.group(1).strip() if m else None


# --------------------------------------------------------------------------
# engine + template discovery (mirrors template_dirs()/find_engine() in
# src/main.blood, plus this script's own directory for repo/share layouts)
# --------------------------------------------------------------------------
def find_engine(explicit=None):
    if explicit:
        p = Path(explicit).expanduser()
        if p.exists():
            return p
        raise UserError("blood-browser not found at: %s" % p, code=3)
    env = os.environ.get("BLOOD_BROWSER_BIN")
    if env:
        p = Path(env).expanduser()
        if p.exists():
            return p
        raise UserError("BLOOD_BROWSER_BIN points to a missing file: %s" % p, code=3)
    found = shutil.which("blood-browser")
    if found:
        return Path(found)
    raise UserError(
        "blood-browser not found. Install it once (single binary %s):\n"
        "  see the Setup section in SKILL.md" % PINNED_ENGINE,
        code=3,
    )


def engine_version(engine):
    try:
        r = subprocess.run([str(engine), "version"], capture_output=True, text=True, timeout=15)
        out = (r.stdout or r.stderr).strip().splitlines()
        return out[0].strip() if out else "?"
    except Exception as e:  # noqa: BLE001 - doctor must report, not crash
        return "unreadable (%s)" % e


def template_dirs():
    dirs = []
    env = os.environ.get("PAGOLA_TEMPLATES") or os.environ.get("BLOOD_PDF_TEMPLATES")
    if env:
        dirs.append(Path(env).expanduser())
    script_dir = Path(__file__).resolve().parent
    dirs.append(script_dir / "templates")
    # bin/../share layout (Homebrew keg, ~/.local install): the script may
    # sit in a bin/ directory beside the share payload (mirrors
    # exe_template_dirs() in src/main.blood).
    dirs.append(script_dir.parent / "share" / "pagola" / "templates")
    dirs.append(Path.home() / ".local/share/pagola/templates")
    dirs.append(Path.cwd() / "templates")
    seen = []
    for d in dirs:
        if d not in seen:
            seen.append(d)
    return seen


def resolve_template(name):
    # Explicit file paths (.html or containing a separator) resolve from cwd;
    # bare names always resolve in the template directories so a local folder
    # such as financial-report/ can never shadow a template name (src/main.blood).
    p = Path(name)
    if (name.endswith(".html") or "/" in name or "\\" in name) and p.exists():
        return p
    fname = name if name.endswith(".html") else name + ".html"
    for d in template_dirs():
        cand = d / fname
        if cand.exists():
            return cand
    searched = ", ".join(str(d / fname) for d in template_dirs())
    raise UserError("template not found: %s\nsearched in:\n  %s" % (name, searched))


def list_templates():
    names = {}
    for d in template_dirs():
        if d.is_dir():
            for f in sorted(d.glob("*.html")):
                names.setdefault(f.stem, f)
    return names


# --------------------------------------------------------------------------
# commands
# --------------------------------------------------------------------------
def cmd_render(args):
    engine = find_engine(args.engine)
    template_path = resolve_template(args.template)
    text = template_path.read_text(encoding="utf-8")
    data = {}
    if args.data:
        try:
            data = json.loads(Path(args.data).read_text(encoding="utf-8"))
        except FileNotFoundError:
            raise UserError("data file not found: %s" % args.data)
        except json.JSONDecodeError as e:
            raise UserError("invalid JSON data (%s): %s" % (args.data, e))
    rendered = render_template(text, data)
    paper = args.paper or paper_hint(text) or "A4"

    out = Path(args.output)
    if out.parent and str(out.parent) != "":
        out.parent.mkdir(parents=True, exist_ok=True)

    tmp = None
    try:
        # Render beside the template so relative assets (images/, fonts/) resolve.
        with tempfile.NamedTemporaryFile("w", suffix=".rendered.html", delete=False,
                                         dir=str(template_path.parent), encoding="utf-8") as fh:
            fh.write(rendered)
            tmp = Path(fh.name)
        if args.keep_html:
            Path(args.keep_html).write_text(rendered, encoding="utf-8")
        cmd = [str(engine), "pdf", "--paper", paper, "--print-background",
               "--margin", args.margin, "-o", str(out), "file://" + str(tmp)]
        t0 = time.time()
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        dt = time.time() - t0
        if r.returncode != 0:
            raise UserError("blood-browser failed (exit %d):\n%s%s" %
                            (r.returncode, r.stdout.strip(), r.stderr.strip()), code=4)
    except subprocess.TimeoutExpired:
        raise UserError("render timed out after 300 s (document too large?)", code=4)
    finally:
        if tmp is not None:
            try:
                tmp.unlink()
            except OSError:
                pass

    if not out.exists() or out.stat().st_size == 0 or out.read_bytes()[:4] != b"%PDF":
        raise UserError("invalid output (not a PDF): %s" % out, code=4)
    print("ok: %s (%d KB, %.2fs, engine %s)" % (out, out.stat().st_size // 1024, dt, engine_version(engine)))
    return 0


SMOKE_HTML = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>smoke</title>"
              "<style>@page{size:A4;margin:16mm}</style></head>"
              "<body><h1>pagola smoke</h1><p>render ok</p></body></html>")


def cmd_doctor(args):
    ok = True
    try:
        engine = find_engine(args.engine)
    except UserError as e:
        print("FAIL engine: %s" % e)
        return 3
    print("PASS engine: %s (%s)" % (engine, engine_version(engine)))
    tmpdir = Path(tempfile.mkdtemp(prefix="pagola-doctor-"))
    html_path = tmpdir / "smoke.html"
    pdf_path = tmpdir / "smoke.pdf"
    html_path.write_text(SMOKE_HTML, encoding="utf-8")
    try:
        r = subprocess.run([str(engine), "pdf", "--paper", "A4", "--print-background",
                            "-o", str(pdf_path), "file://" + str(html_path)],
                           capture_output=True, text=True, timeout=120)
        good = r.returncode == 0 and pdf_path.exists() and pdf_path.read_bytes()[:4] == b"%PDF"
    except Exception as e:  # noqa: BLE001
        print("FAIL smoke render: %s" % e)
        ok = False
        good = False
    if good:
        print("PASS smoke render: %s (%d KB)" % (pdf_path, pdf_path.stat().st_size // 1024))
    else:
        print("FAIL smoke render: engine did not produce a valid PDF")
        ok = False
    names = list_templates()
    print("INFO templates installed: %s" % (", ".join(sorted(names)) if names else "(none)"))
    return 0 if ok else 4


TEMPLATE_DESCRIPTIONS = {
    "financial-report": "annual/periodic financial report (KPIs, income statement, balance sheet, cash flow) [A4]",
    "invoice": "invoice with line items and totals [A4]",
    "letter": "formal letter with letterhead and signature [A4]",
    "slides": "quick 6-slide narrative deck, 16:9 landscape [338.7x190.5mm]",
    "book": "book chapter layout with binding margins [A5]",
    "poster": "event poster, art-led, large format [A3]",
    "infographic": "data infographic, single page [A4]",
}


def cmd_templates(args):
    names = list_templates()
    if not names:
        print("(no templates installed)")
        return 0
    for name in sorted(names):
        desc = TEMPLATE_DESCRIPTIONS.get(name)
        if desc:
            print("%-12s %s — %s" % (name, desc, names[name]))
        else:
            print("%-12s %s" % (name, names[name]))
    return 0


RELEASES_REPO = "maulanashalihin/pagola-pdf"
API_LATEST = "https://api.github.com/repos/%s/releases/latest" % RELEASES_REPO


def _ver_tuple(v):
    parts = []
    for seg in v.split("."):
        digits = ""
        for ch in seg:
            if ch.isdigit():
                digits += ch
            else:
                break
        parts.append(int(digits) if digits else 0)
    return tuple(parts)


def _cmp_versions(a, b):
    pa, pb = _ver_tuple(a), _ver_tuple(b)
    n = max(len(pa), len(pb))
    pa += (0,) * (n - len(pa))
    pb += (0,) * (n - len(pb))
    return (pa > pb) - (pa < pb)


def _platform_asset():
    system = platform.system()
    machine = platform.machine()
    if system == "Windows":
        if machine in ("AMD64", "x86_64", "amd64"):
            return "windows-x64"
        raise UserError("no prebuilt pagola release for this Windows architecture; see SKILL.md Setup", code=3)
    os_part = {"Darwin": "darwin", "Linux": "linux"}.get(system)
    arch_part = {"arm64": "arm64", "aarch64": "arm64", "x86_64": "x64", "amd64": "x64"}.get(machine)
    if not os_part or not arch_part:
        raise UserError("no prebuilt pagola release for %s/%s; see SKILL.md Setup" % (system, machine), code=3)
    return "%s-%s" % (os_part, arch_part)


_CA_CANDIDATES = (
    "/etc/ssl/cert.pem",
    "/etc/pki/tls/certs/ca-bundle.crt",
    "/etc/ssl/certs/ca-certificates.crt",
    "/usr/local/etc/openssl@3/cert.pem",
    "/opt/homebrew/etc/openssl@3/cert.pem",
    "/usr/local/etc/openssl/cert.pem",
    "/opt/homebrew/etc/openssl/cert.pem",
)


def _open_verified(req):
    """urlopen with TLS verification always on. Some python.org/Homebrew
    installs ship without a default CA bundle (CERTIFICATE_VERIFY_FAILED);
    retry once with a system CA bundle that exists. Never unverified."""
    try:
        return urllib.request.urlopen(req, timeout=300)
    except ssl.SSLCertVerificationError:
        pass
    except urllib.error.URLError as e:
        if not isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError):
            raise
    for cafile in _CA_CANDIDATES:
        if os.path.exists(cafile):
            ctx = ssl.create_default_context(cafile=cafile)
            return urllib.request.urlopen(req, timeout=300, context=ctx)
    raise ssl.SSLCertVerificationError("no usable system CA bundle found; install certificates for this Python")


def _download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "pagola-fallback/%s" % VERSION})
    with _open_verified(req) as r, open(dest, "wb") as fh:
        shutil.copyfileobj(r, fh, length=1024 * 256)


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 256), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_update(args):
    """Latest-release self-update, mirroring `pagola update` in src/main.blood:
    fetch the newest GitHub release for this platform, verify the tarball's
    SHA-256, install the share payload, then replace the native binary.
    Exit codes: 0 up to date/updated, 1 update available (--check only),
    3 network/platform/tool missing, 4 checksum/install failure."""
    # Homebrew owns installs under a Cellar keg: redirect to brew (mirrors
    # is_brew_install() in src/main.blood).
    for cand in (Path(__file__).resolve(), Path(sys.argv[0])):
        if "/Cellar/" in str(cand) or "\\Cellar\\" in str(cand):
            raise UserError(
                "pagola was installed via Homebrew (%s); run `brew upgrade pagola` instead" % cand,
                code=3,
            )
    plat = _platform_asset()
    tmpdir = Path(tempfile.mkdtemp(prefix="pagola-update-"))
    try:
        json_path = tmpdir / "latest.json"
        try:
            _download(API_LATEST, json_path)
            latest = json.loads(json_path.read_text(encoding="utf-8"))["tag_name"].lstrip("v")
        except Exception as e:  # noqa: BLE001 - report, not crash
            raise UserError("could not fetch the latest release from GitHub (network?): %s" % e, code=3)
        cmp = _cmp_versions(VERSION, latest)
        print("pagola %s (latest %s, platform %s)" % (VERSION, latest, plat))
        if cmp >= 0:
            print("already up to date" if cmp == 0 else "this build is newer than the latest release; left unchanged")
            return 0
        if args.check:
            print("update available: pagola %s — run `pagola update` to install it" % latest)
            return 1
        rel = "https://github.com/%s/releases/download/v%s" % (RELEASES_REPO, latest)
        asset = "pagola-pdf-%s-%s.tar.gz" % (latest, plat)
        asset_path = tmpdir / asset
        sha_path = tmpdir / (asset + ".sha256")
        try:
            _download("%s/%s" % (rel, asset), asset_path)
            _download("%s/%s.sha256" % (rel, asset), sha_path)
        except Exception as e:  # noqa: BLE001
            raise UserError("download failed from %s: %s" % (rel, e), code=3)
        want = sha_path.read_text(encoding="utf-8").split()[0].lower() if sha_path.stat().st_size else ""
        got = _sha256_file(asset_path)
        if not want or want != got:
            raise UserError("checksum mismatch (want %s, got %s); nothing installed" % (want, got), code=4)
        print("checksum OK: %s" % asset)
        try:
            with tarfile.open(asset_path, "r:gz") as tf:
                try:
                    tf.extractall(tmpdir, filter="data")
                except TypeError:  # Python < 3.12 without extraction filters
                    tf.extractall(tmpdir)
        except Exception as e:  # noqa: BLE001
            raise UserError("tar extraction failed: %s" % e, code=4)
        payload = tmpdir / ("pagola-pdf-%s-%s" % (latest, plat))
        bin_name = "pagola.exe" if plat.startswith("windows") else "pagola"
        new_bin = payload / bin_name
        if not new_bin.exists():
            raise UserError("release tarball has no %s for %s" % (bin_name, plat), code=4)
        share = Path.home() / ".local" / "share" / "pagola"
        try:
            share.mkdir(parents=True, exist_ok=True)
            for d in ("templates", "examples", "gallery", "references"):
                shutil.copytree(payload / d, share / d, dirs_exist_ok=True)
            for f in ("SKILL.md", "pagola.py"):
                shutil.copy2(payload / f, share / f)
        except Exception as e:  # noqa: BLE001
            raise UserError("could not install the share payload under %s: %s" % (share, e), code=4)
        dest = Path.home() / ".local" / "bin" / bin_name
        if not dest.exists():
            found = shutil.which("pagola")
            dest = Path(found) if found else None
        if not dest:
            raise UserError(
                "share payload updated under %s, but no pagola binary was found to replace; "
                "install manually from %s/%s" % (share, rel, asset), code=4)
        data = new_bin.read_bytes()
        staged = dest.parent / (dest.name + ".new-" + latest)
        staged.write_bytes(data)
        if os.name == "posix":
            staged.chmod(0o755)
        try:
            os.replace(staged, dest)
        except PermissionError:
            # Windows: a running .exe cannot be overwritten, but it can be
            # renamed aside; swap the new binary in, then drop the old copy.
            if plat.startswith("windows"):
                aside = dest.parent / (dest.name + ".old")
                try:
                    os.replace(dest, aside)
                    os.replace(staged, dest)
                    aside.unlink(missing_ok=True)
                except OSError:
                    try:
                        os.replace(aside, dest)
                    except OSError:
                        pass
                    raise UserError("replacing %s failed; install manually from %s/%s" % (dest, rel, asset), code=4)
            else:
                raise
        print("updated pagola %s → %s: %s (+ share %s)" % (VERSION, latest, dest, share))
        print("note: run `pagola doctor`; if it reports an engine problem, re-run the Setup section in SKILL.md to update blood-browser")
        return 0
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def cmd_deck(args):
    raise UserError(
        "deck is not available in the Python fallback: the deck generator "
        "needs the native pagola binary (src/deck.blood). "
        "render/templates/doctor/version work in the fallback.",
        code=2,
    )


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pagola", description="Render HTML templates to PDF via blood-browser (Python fallback).")
    ap.add_argument("--version", action="store_true", help="print version and exit")
    sub = ap.add_subparsers(dest="command")

    r = sub.add_parser("render", help="render a template (+ optional JSON data) to PDF")
    r.add_argument("template", help="template name (e.g. invoice) or path to .html")
    r.add_argument("--data", help="JSON data file for placeholders")
    r.add_argument("-o", "--output", required=True, help="output PDF path")
    r.add_argument("--paper", default=None, help="paper size or CSS dimensions (default: template hint, else A4)")
    r.add_argument("--margin", default="16mm 16mm 18mm 16mm", help="CSS margin shorthand (top right bottom left)")
    r.add_argument("--engine", help="path to the blood-browser binary (default: PATH / BLOOD_BROWSER_BIN)")
    r.add_argument("--keep-html", help="save the substituted HTML to this path (debug)")

    dk = sub.add_parser("deck", help="full slide decks (native binary only; fallback reports this)")
    dk.add_argument("rest", nargs=argparse.REMAINDER, help="deck arguments (rejected: native binary only)")

    u = sub.add_parser("update", help="download the latest release, verify SHA-256, replace binary + share (--check only reports)")
    u.add_argument("--check", action="store_true", help="only report current vs latest (exit 1 if an update is available)")

    d = sub.add_parser("doctor", help="check engine presence and smoke-render")
    d.add_argument("--engine", help="path to the blood-browser binary")

    sub.add_parser("templates", help="list installed templates")
    sub.add_parser("version", help="print version")

    args = ap.parse_args(argv)
    if args.version or args.command == "version":
        print("pagola %s" % VERSION)
        return 0
    try:
        if args.command == "render":
            return cmd_render(args)
        if args.command == "deck":
            return cmd_deck(args)
        if args.command == "update":
            return cmd_update(args)
        if args.command == "doctor":
            return cmd_doctor(args)
        if args.command == "templates":
            return cmd_templates(args)
    except UserError as e:
        print("error: %s" % e, file=sys.stderr)
        return e.code
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
