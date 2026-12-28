#!/bin/sh
# Install the toolchain pinned in workspace.blood, Clang, our packages, and the matching agent skill.
# Safe to re-run.
set -eu
cd "$(dirname "$0")/.."

version=$(sed -n 's/^ *toolchain: *"\([0-9.]*\)".*/\1/p' workspace.blood)
[ -n "$version" ] || { echo "setup: no toolchain pin in workspace.blood" >&2; exit 1; }
toolchain="$HOME/.blood/toolchains/v$version"

if ! command -v clang >/dev/null 2>&1; then
  if command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update -qq
    sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends clang lld libc6-dev
  else
    echo "setup: install Clang 16 or newer, then re-run" >&2
    exit 1
  fi
fi

if [ ! -x "$toolchain/blood" ]; then
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  # The installer comes from the same tag it installs, and verifies SHA-256 itself.
  curl -fsSL "https://raw.githubusercontent.com/anomalyco/blood/v$version/tools/install/install.sh" -o "$tmp/install.sh"
  # Leave another default toolchain as it is. `blood` picks the pinned one by itself.
  keep=
  [ ! -e "$HOME/.blood/default" ] || keep=--no-default
  sh "$tmp/install.sh" --version "$version" $keep
fi

mkdir -p .claude/skills
ln -sfn "$toolchain/share/skill" .claude/skills/blood

# The packages in package.lock.
"$toolchain/blood" pkg fetch

"$toolchain/blood" --version
echo "setup: ok. If 'blood' is not found, run: export PATH=\"\$HOME/.blood/bin:\$PATH\""
