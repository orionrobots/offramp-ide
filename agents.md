# AI Agent Guidelines for offramp-ide

The key words **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**,
**SHOULD**, **SHOULD NOT**, **RECOMMENDED**, **MAY**, and **OPTIONAL** in this document
are to be interpreted as described in
[RFC 2119](https://datatracker.ietf.org/doc/html/rfc2119).

---

## 1. Security

### 1.1 Secrets Management

- Agents **MUST NOT** commit secrets, credentials, API keys, tokens, passwords,
  private keys, or any other sensitive information to the repository under any
  circumstances, including test fixtures, documentation, and configuration files.
- Agents **MUST** use environment variables or GitHub Actions Secrets for all
  sensitive configuration values.
- Agents **MUST NOT** hard-code credentials in source code, configuration files,
  scripts, or CI workflow definitions.
- Agents **SHOULD** use the `detect-private-key` and `detect-aws-credentials`
  pre-commit hooks (already configured) to scan for accidental secret inclusion
  before every commit.
- If a secret is accidentally committed, agents **MUST** treat it as compromised,
  rotate it immediately, and purge it from git history using `git filter-repo`.

### 1.2 Dependency Security

- Agents **MUST NOT** add dependencies with known, unmitigated security
  vulnerabilities.
- Agents **SHOULD** verify new dependencies with `pip-audit` or the GitHub Advisory
  Database before adding them.
- Dependencies **MUST** be pinned to the latest stable compatible versions in
  `pyproject.toml`.

---

## 2. Code Quality Tools

### 2.1 Ruff

- Agents **MUST** run `uv run ruff check .` and resolve all reported errors before
  submitting changes.
- Agents **MUST** run `uv run ruff format .` to ensure consistent code style.
- Agents **SHOULD** fix linting issues directly rather than suppressing them with
  `# noqa` comments.
- Where a `# noqa` suppression is unavoidable, agents **MUST** include a comment
  explaining the reason.
- Ruff configuration is defined in `pyproject.toml` under `[tool.ruff]`.

### 2.2 EditorConfig

- Agents **MUST** respect the `.editorconfig` settings for indentation style,
  indentation size, line endings, and file encoding.
- Agents **SHOULD** use an editor or tool that natively supports EditorConfig to
  avoid reformatting files in unintended ways.

### 2.3 Bandit

- Agents **MUST** run `uv run bandit -c pyproject.toml -r src/` and resolve all
  **HIGH** severity findings before submitting changes.
- Agents **SHOULD** resolve all **MEDIUM** severity findings.
- Agents **MAY** suppress **LOW** severity findings with a `# nosec` comment, but
  **MUST** include a documented justification in the same comment.

### 2.4 Semgrep

- Agents **MUST** run `uv run semgrep --config=auto --error` and resolve all
  blocking findings before submitting changes.
- Agents **SHOULD** use project-specific Semgrep rules if they are provided in a
  `.semgrep/` directory.
- Agents **MUST NOT** disable Semgrep rules without documented justification.

### 2.5 Pre-commit

- Agents **MUST** ensure all pre-commit hooks pass before creating a pull request.
- Agents **SHOULD** run `uv run pre-commit run --all-files` locally before pushing.
- Agents **MUST NOT** disable or bypass pre-commit hooks without documented
  justification approved by a maintainer.
- Agents **MUST NOT** use `git commit --no-verify` to bypass pre-commit checks.

### 2.6 Pytest

- Agents **MUST** ensure all existing tests pass before submitting changes.
- Agents **SHOULD** add tests for any new functionality they introduce.
- Agents **MUST NOT** delete or modify existing tests solely to make them pass
  without also fixing the underlying issue.
- Test coverage **SHOULD** be maintained or improved with each change.
- Agents **MUST** run `uv run pytest` and confirm a clean run before opening a pull
  request.

---

## 3. Dependencies

- All runtime and development dependencies **MUST** be declared in `pyproject.toml`.
- Dependencies **MUST** use the latest stable compatible version constraints
  (e.g. `>=x.y.z`).
- Agents **MUST NOT** pin to a specific patch version unless a regression requires it,
  and such a pin **MUST** be accompanied by a comment explaining when to remove it.
- Agents **MUST** use `uv` for dependency management. Direct editing of `uv.lock` is
  **NOT RECOMMENDED**.

---

## 4. Workflow and Pull Requests

- Agents **MUST** create pull requests for all changes rather than committing
  directly to `main`.
- Agents **SHOULD** ensure all CI checks (lint, test, build) pass before requesting
  review.
- Agents **MUST** follow the commit message convention:
  `type(scope): short description`
  (e.g. `feat(browser): add sprite preview panel`).
- Agents **SHOULD** keep pull requests small and focused on a single concern.

---

## 5. Documentation

- Agents **SHOULD** update `README.md`, `CONTRIBUTING.md`, or `ROADMAP.md` when
  their changes affect user-facing behaviour or project setup.
- Agents **MUST** keep `agents.md` up to date if tooling or conventions change.
