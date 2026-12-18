#!/usr/bin/env bash
# Structural validation of a harbinger spec against references/spec-template.md.
# Shared gate: harbinger runs it before approval, cartographer runs it on intake.
# Only proves the format contract — semantic checks (scope coverage,
# contradictions) stay with the model.
set -u

spec="${1:?usage: validate-spec.sh <spec.md>}"
[[ -f "$spec" ]] || { echo "FAIL: file not found: $spec"; exit 1; }

awk '
  BEGIN {
    required[1] = "Requirements"
    required[2] = "Out of Scope"
    required[3] = "Assumptions"
    required[4] = "Open Questions"
  }
  function error(message) {
    print "FAIL: " message
    failed = 1
  }
  function finish_requirement() {
    if (id != "" && !has_success) error(id " has no filled \047Success:\047 line")
    id = ""
  }
  function start_requirement() {
    finish_requirement()
    match($0, /R[0-9]+/)
    id = substr($0, RSTART, RLENGTH)
    if (++seen[id] == 2) error("duplicate requirement ID: " id)
    count++
    has_success = 0
  }

  { sub(/\r$/, "") }
  /^Target repo:[[:blank:]]*[^<[:space:]]/ { target = 1 }
  /^## / { sections[substr($0, 4)] = 1 }
  /^## Requirements$/ { finish_requirement(); in_requirements = 1; next }
  /^##?[[:blank:]]/   { finish_requirement(); in_requirements = 0; next }
  !in_requirements     { next }

  /^###[[:blank:]]+R[0-9]+[[:blank:]]+—[[:blank:]]+[^[:blank:]]/ { start_requirement(); next }
  /^###[[:blank:]]/    { finish_requirement(); next }
  id != "" && /^(-[[:blank:]]+)?Success:[[:blank:]]*[^<[:blank:]]/ { has_success = 1 }

  END {
    finish_requirement()
    if (!target) error("\047Target repo:\047 header missing or still a placeholder")
    for (i = 1; i <= 4; i++)
      if (!(required[i] in sections)) error("missing section: ## " required[i])
    if (!count) error("no requirement IDs found under Requirements (expected ### R1 — ...)")
    if (failed) exit 1
  }
' < "$spec" || exit 1

echo "OK: $spec passes the format contract"
