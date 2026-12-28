#!/bin/sh
# The finish gate: everything must pass before work is called done.
set -eu
cd "$(dirname "$0")/.."
blood check
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
blood test
blood build --dev mailer.main -o "$work/mailer" > /dev/null
export MAILER="$work/mailer"
sh tools/test-databases.sh sqlite & a=$!
sh tools/test-databases.sh postgres & b=$!
bad=0; wait $a || bad=1; wait $b || bad=1
[ $bad = 0 ] && echo "check: ok"
