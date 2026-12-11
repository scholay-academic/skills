#!/usr/bin/env bash
# Copy Scholay Workbench's entry skills into workbench/ from the public
# workbench repository. The workbench repository is their source: change them
# there, then run this. Usage: scripts/sync_workbench_skills.sh [ref]
set -euo pipefail
ref="${1:-main}"
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 --branch "$ref" https://github.com/scholay-academic/workbench.git "$tmp/workbench"
rev="$(git -C "$tmp/workbench" rev-parse HEAD)"
rm -rf "$root/workbench"
mkdir -p "$root/workbench"
cp -R "$tmp/workbench/resources/skills/." "$root/workbench/"
printf 'scholay-academic/workbench %s resources/skills\n' "$rev" > "$root/workbench/SOURCE"
echo "Synced workbench/ from scholay-academic/workbench@${rev:0:12}"
