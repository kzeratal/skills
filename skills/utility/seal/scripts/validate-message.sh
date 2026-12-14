#!/bin/bash
# Validate commit message length.
# Usage: validate-message.sh "commit message"
# Exits 0 if valid, 1 if first line exceeds 50 characters.

set -euo pipefail

MSG="$1"
FIRST_LINE="${MSG%%$'\n'*}"
LEN=${#FIRST_LINE}

if [ "$LEN" -gt 50 ]; then
    echo "FAIL: commit message is ${LEN} chars (max 50): \"${FIRST_LINE}\"" >&2
    exit 1
fi

if printf '%s\n' "$MSG" | grep -qiE '^Co-Authored-By:'; then
    echo "FAIL: commit message contains Co-Authored-By trailer" >&2
    exit 1
fi

echo "OK: ${LEN}/50 chars"
