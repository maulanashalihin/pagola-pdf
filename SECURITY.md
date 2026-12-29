# Security

## Reporting a vulnerability

Report a problem privately through GitHub's private vulnerability reporting:
<https://github.com/maulanashalihin/pagola-pdf/security/advisories/new>
(or the repository's **Security → Report a vulnerability** tab).

Please do not open a public issue for an unfixed vulnerability. Include the
affected version (`pagola version`), a minimal reproduction, and the
impact you observed. No response-time or bounty commitment is made.

## Scope

In scope: the `pagola` CLI (`src/main.blood`), the bundled templates,
and the release packaging.

Out of scope:

- The rendering engine [`blood-browser`](https://github.com/context-dot-dev/blood-browser),
  which is a separate project — report engine vulnerabilities there.
- The [Blood programming language](https://github.com/anomalyco/blood)
  toolchain, which is early pre-alpha software.

## What Pagola runs and reads

- **One external program (render path):** `pagola` starts only the pinned
  `blood-browser` engine binary (or the path given by `--engine` /
  `BLOOD_BROWSER_BIN`) to render. It runs with fixed flags and paths supplied on the
  command line or in the template location; template and JSON content are
  written to an HTML file and are never passed as shell commands or as
  arbitrary command-line arguments. No shell is invoked.
- **Update path:** `pagola update` additionally runs the fixed-argument
  system tools `curl`, `tar`, and `shasum`/`sha256sum`/`certutil` (no shell)
  to download the latest release tarball and its `.sha256` from
  `api.github.com`/`github.com`, verifies the checksum before extracting,
  and atomically replaces the CLI binary and the installed share payload.
  It never runs the downloaded binary during the update itself.
- **Local rendering:** rendering reads local template/JSON files and writes
  local PDF/HTML files and makes no network requests; only `update`
  accesses the network, as described above.
- **Escaped by construction:** every `{{placeholder}}` substitution is
  HTML-escaped; missing data keys fail before rendering.

Keep `blood-browser` on the pinned version documented in `SKILL.md` and
verified by checksum in Setup.
