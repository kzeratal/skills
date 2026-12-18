#!/usr/bin/env bash
# Check subject length and forbidden trailers; prose style needs separate review.

set -euo pipefail

MSG="${1:?usage: validate-message.sh <message>}"
FIRST_LINE="${MSG%%$'\n'*}"
FIRST_LINE="${FIRST_LINE%$'\r'}"
LEN=${#FIRST_LINE}

if [ "$LEN" -gt 50 ]; then
    echo "FAIL: commit subject is ${LEN} chars (max 50)" >&2
    exit 1
fi

if grep -qiE '^Co-Authored-By:' <<< "$MSG"; then
    echo "FAIL: commit message contains Co-Authored-By trailer" >&2
    exit 1
else
    status=$?
    [[ $status == 1 ]] || exit "$status"
fi

echo "OK: ${LEN}/50 chars"
