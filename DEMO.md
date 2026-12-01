# Demo 2: Finding errors and fixing them, with the GitHub MCP server

**Story:** `invoicing` is a small billing library with three bugs:

1. **VAT rounding.** Bad rounding loses a penny. A failing test exists.
2. **Discount boundary.** A `>` should be `>=`. A failing test exists.
3. **Shared invoice lines.** A mutable default argument causes it. It exists **only as a GitHub issue**, with no test.

Claude finds the first two from the tests. It reads the third through the GitHub MCP server, fixes it test-first, and opens a PR.

**Shows:** default/manual mode with permission prompts, plan mode, a PostToolUse hook that auto-runs tests, project-scoped MCP (`.mcp.json`), auto mode, CI on the PR.

**Time:** about 20 minutes, plus a one-off setup.

## What's already in the repo

```
CLAUDE.md                       # commands, business rules (round half up, inclusive tiers), test-first + PR workflow
.mcp.json                       # GitHub MCP server, project scope, token from ${GITHUB_PAT}
.claude/settings.json           # allows pytest, denies force-push / push to main,
                                #   registers the PostToolUse hook
.claude/hooks/run-tests.sh      # after any .py edit: run pytest, exit 2 on failure
.github/workflows/tests.yml     # CI: pytest on every push / PR
issues/*.md + scripts/create_issues.sh   # the three bug reports
```

## 0. Setup (once, about 3 minutes)

```bash
cd ~/claude-code-demos/cc-demo-bugfix
python3 -m venv .venv && .venv/bin/pip install -q pytest
.venv/bin/python -m pytest -q
```

You should see **4 failed, 5 passed**. Next, put the repo on GitHub and file the bug reports as issues #1, #2 and #3:

```bash
gh repo create cc-demo-bugfix --private --source=. --push
```

```bash
./scripts/create_issues.sh
```

Give the MCP server a token. Your `gh` login token works, or use a fine-grained PAT with Contents, Issues and Pull requests set to read and write on this repo:

```bash
export GITHUB_PAT=$(gh auth token)
```

> ⚠️ The CI run on `main` will be red. That's expected, because the bugs are real.

---

## 1. Find the errors (default mode: Claude asks first)

```bash
claude --permission-mode default
```

On first launch Claude asks you to **approve the project MCP server** from `.mcp.json`. Approve it, then run `/mcp` to show `github` connected.

> Run the test suite and explain the root cause of each failure. Don't fix anything yet.

**Point to make:** pytest runs without a prompt because `settings.json` allow-lists it. Anything else would ask. Claude should trace failures to `round()` float behaviour and to `>` versus `>=`.

It knows the *right* behaviour because `CLAUDE.md` states the business rules (round half up, inclusive tiers). Without that file, it would have to guess whether the code or the test is wrong. This is the slide 5 point: specific context means fewer wrong guesses and fewer tokens.

## 2. Plan the fix (plan mode)

Press **Shift+Tab** until the footer shows **plan mode**.

> Plan fixes for both failures. Keep the changes minimal.

Review the plan. When Claude asks, approve it and choose to **auto-accept edits**.

## 3. Watch the hook test every edit (PostToolUse)

As Claude edits `vat.py`, the hook runs pytest straight away. After the first fix the discount tests still fail, so the hook **exits 2 and feeds the failures back**. Claude carries on without being asked. After the second fix it reports that everything passes.

**Point to make:** this is "automatically testing fixes" (slide 17). It's a deterministic loop in `.claude/hooks/run-tests.sh`, not the model remembering to run tests (slide 15).

## 4. Pull the next bug from GitHub (MCP)

> What open issues does this repo have on GitHub? Which ones do our fixes close?

**Point to make:** this goes through the GitHub MCP server's tools, not `gh` in Bash. The server is hosted and maintained by GitHub, and Claude Code is only the client (slides 10 to 12). Show `.mcp.json` and how `${GITHUB_PAT}` keeps the secret out of git.

## 5. Fix issue #3 test-first and open a PR (auto mode)

Quit with `/exit`, then resume the same conversation in auto mode:

```bash
claude --continue --permission-mode auto
```

> Read issue #3. Write a failing regression test first, then fix it. Then create a branch fix/invoice-bugs, commit all three fixes with messages that reference #1, #2 and #3, push, and open a PR that closes all three issues.

**Point to make:** auto mode lets Claude work through the steps without prompting, while a safety classifier still checks risky actions. The `deny` rules in `settings.json` mean it still **cannot** push to `main` or force-push.

## 6. Close the loop

> Check the CI status of the PR you just opened.

Open the PR in the browser and show green CI, the new regression test, and "Closes #1 #2 #3".

## Reset between runs

```bash
git checkout main && git reset --hard origin/main && git clean -fd -e .venv
```

Close the PR, delete the branch, and reopen issues #1 to #3 on GitHub.
