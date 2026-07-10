#!/bin/bash

# Verifier entrypoint. pytest and pytest-json-ctrf are pre-installed in the
# single environment image (environment/Dockerfile) — nothing is installed
# at verify time.
#
# Deliberately no `set -e`: a failing pytest must still fall through to
# writing reward 0.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# The verifier script itself must always exit 0 — pass/fail is communicated
# via reward.txt, never via this script's exit code.
exit 0
