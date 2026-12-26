#!/usr/bin/env bash
# Checks that a harbinger spec is named spec-<requirements>-<revision>.md and that
# its requirement IDs (### R1 — ...) never repeat, since later skills compare
# revisions by file name and trace requirements by ID. Headings may be in any
# language; content is left to the reviewer.
set -u

spec="${1:?usage: validate-spec.sh spec-<requirements>-<revision>.md}"
[[ -f "$spec" ]] || { echo "FAIL: file not found: $spec"; exit 1; }
[[ "${spec##*/}" =~ ^spec-.+-[1-9][0-9]*\.md$ ]] ||
  { echo "FAIL: expected a name like spec-<requirements>-<revision>.md: ${spec##*/}"; exit 1; }

awk '
  /^###[[:blank:]]+R[0-9]+([^[:alnum:]]|$)/ {
    match($0, /R[0-9]+/)
    id = substr($0, RSTART, RLENGTH)
    count++
    if (++seen[id] == 2) {
      print "FAIL: duplicate requirement ID: " id
      failed = 1
    }
  }
  END {
    if (!count) {
      print "FAIL: no requirement IDs found (expected ### R1 — ...)"
      failed = 1
    }
    exit failed
  }
' < "$spec" || exit 1

echo "OK: $spec has a revision in its name and unique requirement IDs"
