#!/bin/sh
# Real worker processes on a real database: shared work, a killed worker, long jobs, a clean stop.
# Usage: test-databases.sh [sqlite|postgres]. PostgreSQL is started here and thrown away. Its
# programs are found on PATH, in /usr/lib/postgresql/*/bin, or in HEMOCYTE_PG_BIN.
# MAILER names a built example, to save building it.
set -eu
cd "$(dirname "$0")/.."
kind=${1:-sqlite}
work=$(mktemp -d); bin=; pids=
finish() { for p in $pids; do kill -9 "$p" 2> /dev/null || true; done; [ -z "$bin" ] || "$bin/pg_ctl" -D "$work/data" -m immediate stop > /dev/null 2>&1 || true; rm -rf "$work"; }
trap finish EXIT; trap 'exit 1' HUP INT TERM
fail() { echo "test-databases ($kind): $1" >&2; tail -n 20 "$work"/*.out >&2; exit 1; }
if [ "$kind" = postgres ]; then
  bin=${HEMOCYTE_PG_BIN:-}
  if [ -z "$bin" ] && command -v initdb > /dev/null; then bin=$(dirname "$(command -v initdb)"); fi
  if [ -z "$bin" ]; then for d in /usr/lib/postgresql/*/bin; do [ -x "$d/initdb" ] && bin=$d; done; fi
  if [ -z "$bin" ]; then echo "SKIPPED: no PostgreSQL here, so it wasn't tested"; [ -z "${HEMOCYTE_NO_SKIPS:-}" ]; exit; fi
  # Below 32768, where Linux takes ports for outgoing connections.
  port=$((20000 + $$ % 12000)); printf secret > "$work/pw"
  "$bin/initdb" -D "$work/data" -U owner --pwfile="$work/pw" -A scram-sha-256 -E UTF8 --locale=C > /dev/null
  "$bin/pg_ctl" -D "$work/data" -w -l "$work/server.log" -o "-p $port -k $work -c listen_addresses=localhost -c fsync=off" start > /dev/null
  export DATABASE_URL="postgres://owner:secret@127.0.0.1:$port/postgres?sslmode=disable"
else export DATABASE_URL="sqlite:$work/jobs.db"; fi
m=${MAILER:-$work/mailer}
[ -n "${MAILER:-}" ] || blood build --dev mailer.main -o "$m" > /dev/null
start() { "$m" work > "$work/$1.out" 2>&1 & last=$!; pids="$pids $last"; }
until_true() { n=0; until eval "$2"; do n=$((n + 1)); [ $n -lt 150 ] || fail "$1"; sleep 0.1; done; }
empty() { [ "$("$m" counts)" = "live 0, dead ${1:-0}" ]; }

"$m" setup
# Two processes share 60 jobs, and each job runs once.
i=0; while [ $i -lt 60 ]; do "$m" welcome "n$i"; i=$((i + 1)); done
start a; a=$last; start b; b=$last
until_true "60 jobs weren't done" empty
[ "$(cat "$work/a.out" "$work/b.out" | sort -u | wc -l)" -eq 60 ] && [ "$(cat "$work/a.out" "$work/b.out" | wc -l)" -eq 60 ] || fail "a job was lost or ran twice"
echo "$kind: 60 jobs, $(wc -l < "$work/a.out") and $(wc -l < "$work/b.out")"

# Jobs use the database themselves, several at once.
i=0; while [ $i -lt 20 ]; do "$m" count; i=$((i + 1)); done
until_true "jobs that use the database weren't done" empty
[ "$(cat "$work/a.out" "$work/b.out" | grep -c counted)" -eq 20 ] || fail "a job that uses the database was lost or ran twice"

# Longer than the 1.5 s lease, with another worker ready to take it.
"$m" slow 4000; until_true "the long job wasn't done" empty
[ "$(cat "$work/a.out" "$work/b.out" | grep -c slept)" -eq 1 ] || fail "a long job ran twice"

# SIGTERM waits for the running job, and nothing is left behind.
kill -9 "$b"; "$m" slow 1500; sleep 0.8; kill -TERM "$a"; wait "$a" || fail "a stopped worker reports $?"
[ "$(grep -c slept "$work/a.out")" -ge 1 ] && empty || fail "the running job was cut short"

# A worker killed in the middle: another one does the job.
start c; c=$last; "$m" slow 1000; sleep 0.6; kill -9 "$c"
[ "$(grep -c slept "$work/c.out")" -eq 0 ] || fail "killed too late to prove anything"
start d; until_true "a killed worker's job was lost" empty
grep -q slept "$work/d.out" || fail "the job of a killed worker didn't run"

"$m" break; until_true "a broken job isn't dead" "empty 1"
"$m" dead | grep -q 'broken on purpose' || fail "no reason is saved"
echo "$kind: ok"
