#!/usr/bin/env bash
set -euo pipefail

if [[ $(git rev-parse --is-shallow-repository) == true ]]; then
    git fetch --no-tags --unshallow origin "$GITHUB_SHA"
fi
changes=$(git diff --name-only --no-renames "$BASE...$HEAD_SHA" -- \
    dashboard/ icon.png .mise.toml .github/workflows/dashboard.yml .github/actions/pr-test/)
if [[ -n $changes ]]; then
    mise exec node@24.22.2 pnpm@10.33.0 -- dashboard/check
else
    echo "No dashboard changes in this PR."
fi
