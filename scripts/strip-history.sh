#!/usr/bin/env bash
# strip-history.sh — remove restricted data files from ALL git history.
#
# DESTRUCTIVE. Rewrites every commit hash on every branch and force-pushes.
# Run exactly once, immediately before making the repository public, after
# every collaborator has pushed their work. Anyone who cloned before this
# run keeps the old history — coordinate first.
#
# What it strips (per research/PLAN.md §11 + the 2026-06-10 repo review):
#   research/weighing/country_SCI.csv                (Facebook SCI — in history at f9b7d5a)
#   research/weighing/cultural_distance_PSW2024.csv  (PSW 2024)
#   research/weighing/religious_distance_PSW2024.csv (PSW 2024)
#   research/nature/*.pdf                            (embargoed preprints)
#   data/characteristics/ccpcnc_v5.csv               (CCP — license caution)
#   data/chronology/ccpcce_v6.csv                    (CCP — untracked 2026-06-10, in history)
#   .DS_Store, research/.DS_Store                    (tracked until 2026-06-10)
#
# Usage:  scripts/strip-history.sh          # dry-run: prints the plan
#         scripts/strip-history.sh --run    # executes (asks once more)

set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

PATHS=(
  "research/weighing/country_SCI.csv"
  "research/weighing/cultural_distance_PSW2024.csv"
  "research/weighing/religious_distance_PSW2024.csv"
  "data/characteristics/ccpcnc_v5.csv"
  "data/chronology/ccpcce_v6.csv"
  ".DS_Store"
  "research/.DS_Store"
)
GLOBS=( "research/nature/*.pdf" )

echo "== strip-history pre-flight =="

if ! command -v git-filter-repo >/dev/null 2>&1; then
  echo "MISSING: git-filter-repo   →  brew install git-filter-repo"; exit 1
fi
if [[ -n "$(git status --porcelain)" ]]; then
  echo "ABORT: working tree not clean — commit or stash first."; exit 1
fi

echo "History hits per path:"
for p in "${PATHS[@]}" "${GLOBS[@]}"; do
  n=$(git log --all --oneline -- "$p" | wc -l | tr -d ' ')
  printf "  %-55s %s commit(s)\n" "$p" "$n"
done

if [[ "${1:-}" != "--run" ]]; then
  cat <<'EOF'

Dry run only. To execute:
  1. Make a backup:   git bundle create ../uma-pre-strip.bundle --all
  2. Run:             scripts/strip-history.sh --run
  3. Re-add origin (filter-repo removes it) and force-push:
                      git remote add origin git@github.com:laszlosandor/uj-magyar-alkotmany.git
                      git push --force --all origin && git push --force --tags origin
  4. Tell every collaborator to re-clone; close/reopen any PRs.
  5. Verify:          git log --all --oneline -- research/weighing/country_SCI.csv   # must be empty
EOF
  exit 0
fi

read -r -p "This rewrites ALL history. Backup bundle made? Type 'strip' to proceed: " ans
[[ "$ans" == "strip" ]] || { echo "aborted"; exit 1; }

ARGS=()
for p in "${PATHS[@]}"; do ARGS+=(--path "$p"); done
for g in "${GLOBS[@]}"; do ARGS+=(--path-glob "$g"); done
git filter-repo "${ARGS[@]}" --invert-paths

echo "Done. Now re-add origin and force-push (see the dry-run output, step 3)."
