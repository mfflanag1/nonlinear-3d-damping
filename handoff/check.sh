#!/bin/sh
# Verify the review baseline in this working tree without inspecting new releases.
set -eu
cd "$(dirname "$0")/.."
base=8a08350edbb137d532c1f3ef08351d71f1d4c939
export GIT_OPTIONAL_LOCKS=0
test "$(git rev-parse "forward-xvii-audit-20261213^{commit}")" = "$base"
# Check the current files against the pinned manifest blobs, not local replacements.
count=0
for file in $(git ls-tree -r --name-only "$base" | grep -E '^([^/]+/)?verify/SHA256SUMS$'); do
    dir=$(dirname "$(dirname "$file")")
    git show "$base:$file" | cmp - "$file"
    (cd "$dir" && shasum -a 256 -c verify/SHA256SUMS >/dev/null)
    count=$((count+1))
done
test "$count" -eq 29
echo "PASS $count release manifests and their files"
for dir in freeze_universal_20261212 freeze_quantitative_20261212; do
    git show "$base:$dir/ROOT.sha256" | cmp - "$dir/ROOT.sha256"
    (
        cd "$dir"
        shasum -a 256 -c ROOT.sha256 >/dev/null
        cd snapshot
        shasum -a 256 -c ../SNAPSHOT.sha256 >/dev/null
    )
    echo "PASS $dir packet and snapshot"
done
# Include all baseline files, including review scripts that have no release manifest.
git diff --no-ext-diff --no-textconv --exit-code --no-renames --diff-filter=DMRTUXB --stat "$base" --
echo "PASS baseline tracked files, ignoring additions"
