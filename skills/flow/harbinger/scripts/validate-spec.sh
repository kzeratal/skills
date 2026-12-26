#!/usr/bin/env bash
# Checks that a harbinger spec has one **Revision:** N line and requirement IDs
# (### R1 — ...) that never repeat, since later skills compare revisions and
# trace requirements by ID. Headings may be in any language; content is left to
# the reviewer.
set -u

spec="${1:?usage: validate-spec.sh <spec.md>}"
[[ -f "$spec" ]] || { echo "FAIL: file not found: $spec"; exit 1; }

awk '
  { sub(/\r$/, "") }
  /^\*\*Revision:\*\*/ {
    revisions++
    if ($0 !~ /^\*\*Revision:\*\* [1-9][0-9]*$/) {
      print "FAIL: revision must be a whole number of at least 1: " $0
      failed = 1
    }
  }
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
    if (revisions != 1) {
      print "FAIL: expected exactly one **Revision:** N line, found " revisions + 0
      failed = 1
    }
    if (!count) {
      print "FAIL: no requirement IDs found (expected ### R1 — ...)"
      failed = 1
    }
    exit failed
  }
' < "$spec" || exit 1

echo "OK: $spec has one revision and unique requirement IDs"
