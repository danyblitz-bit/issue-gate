# Issue Gate

Generate native GitHub issue forms with a required field for steps to reproduce a bug. Issue Gate checks for existing templates before writing any file.

## How it works

The generator creates a bug report form, a feature request form and a chooser configuration. It can add a question form or direct users to Discussions. Review the proposed changes with `--dry-run` and commit the files you want to use.

## Used on

Running on our own public repos, merged as PRs:

- [danyblitz-bit/data-scraper](https://github.com/danyblitz-bit/data-scraper/pull/1) (Rust)
- [danyblitz-bit/site-auditor](https://github.com/danyblitz-bit/site-auditor/pull/1) (Python)
- [danyblitz-bit/pdf-metaclean](https://github.com/danyblitz-bit/pdf-metaclean/pull/1) (Python)
- [danyblitz-bit/photo-metaclean](https://github.com/danyblitz-bit/photo-metaclean/pull/1) (Python)

## Install and run

On macOS or Linux with [Homebrew](https://github.com/danyblitz-bit/homebrew-tap), run `brew install danyblitz-bit/tap/issue-gate`.

To install the Python package from [this release](https://github.com/danyblitz-bit/issue-gate/releases/tag/v1.0.1), run the following command in a virtual environment.

```sh
python -m pip install https://github.com/danyblitz-bit/issue-gate/releases/download/v1.0.1/issue_gate-1.0.1-py3-none-any.whl
```

### Examples

```sh
issuegate --version

# See the diff, write nothing
issuegate /path/to/repo --dry-run

# A Node library, questions routed to Discussions
issuegate ~/code/my-lib --discussions

# Add contact links, then write
issuegate ~/code/my-lib \
  --docs https://mylib.dev/docs \
  --upstream https://github.com/vendor/base-lib \
  --discussions

# Print the generated files in full
issuegate ~/code/my-lib --verbose

# Verify the tool works on your machine
issuegate --self-check
```

Then push and open `/issues/new/choose` on the repo to see the gate.

## Options

| Flag | Description |
|------|-------------|
| `--docs URL` | Add a Documentation contact link (first in the chooser) |
| `--upstream URL` | Add an Upstream project contact link (for wrappers) |
| `--discussions` | Add a Discussions contact link, URL taken from `git origin` |
| `--dry-run` | Print a unified diff and write nothing |
| `--verbose` | Print the full generated files |
| `--self-check` | Run a built-in correctness test |
| `--report` | Open a pre-filled email to report an issue |

## What you get

| File | Purpose |
|------|---------|
| `.github/ISSUE_TEMPLATE/config.yml` | `blank_issues_enabled: false` plus contact links, ordered docs → upstream → Discussions |
| `.github/ISSUE_TEMPLATE/bug.yml` | Repro steps, expected behaviour and environment are `required: true` |
| `.github/ISSUE_TEMPLATE/feature.yml` | Problem before solution, alternatives optional |
| `.github/ISSUE_TEMPLATE/question.yml` | Only when there is no Discussions link, so nothing is left unrouted |

**It never overwrites.** An existing file is reported and left alone; merge by hand.

Two manual steps GitHub does not do for you: **create the labels** (`needs-triage`, `bug`, `enhancement`, `question` — a form cannot add a label that does not exist) and open `/issues/new/choose` to confirm the chooser renders.

## Why `required: true` and not a bot

GitHub enforces a required form field at submit time, before the issue exists. A triage bot has to run afterwards, costs money per issue, and is exactly the "hostile gate" maintainers complain about — a comment bot telling someone their issue is invalid. The form just asks once, politely, and GitHub does the rest.

## Report a bug

[Open an issue](https://github.com/danyblitz-bit/issue-gate/issues/new/choose) with your version, operating system, reproduction steps and the expected and actual results. Use a synthetic example. Keep personal files, configurations, tokens and sensitive logs out of public reports.

## License

MIT
