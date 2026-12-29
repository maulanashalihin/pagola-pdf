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

- **One external program:** `pagola` starts only the pinned
  `blood-browser` engine binary (or the path given by `--engine` /
  `BLOOD_BROWSER_BIN`). It runs with fixed flags and paths supplied on the
  command line or in the template location; template and JSON content are
  written to an HTML file and are never passed as shell commands or as
  arbitrary command-line arguments. No shell is invoked.
- **Local only:** rendering reads local template/JSON files and writes
  local PDF/HTML files. `pagola` makes no network requests itself.
- **Escaped by construction:** every `{{placeholder}}` substitution is
  HTML-escaped; missing data keys fail before rendering.

Keep `blood-browser` on the pinned version documented in `SKILL.md` and
verified by checksum in Setup.
