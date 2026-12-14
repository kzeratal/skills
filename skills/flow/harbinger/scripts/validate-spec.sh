#!/usr/bin/env bash
# Structural validation of a harbinger spec against references/spec-template.md.
# Shared gate: harbinger runs it before approval, cartographer runs it on intake.
# Only proves the format contract — semantic checks (scope coverage,
# contradictions) stay with the model.
set -u

spec="${1:?usage: validate-spec.sh <spec.md>}"
fail=0
err() { echo "FAIL: $1"; fail=1; }

[[ -f "$spec" ]] || { echo "FAIL: file not found: $spec"; exit 1; }

grep -qE '^Target repo: *[^<[:space:]]' "$spec" \
  || err "'Target repo:' header missing or still a placeholder"

for sec in 'Requirements' 'Out of Scope' 'Assumptions' 'Open Questions'; do
  grep -qE "^## ${sec}\$" "$spec" || err "missing section: ## ${sec}"
done

awk '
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

  /^## Requirements$/ { finish_requirement(); in_requirements = 1; next }
  /^##?[[:blank:]]/   { finish_requirement(); in_requirements = 0; next }
  !in_requirements     { next }

  /^###[[:blank:]]+R[0-9]+[[:blank:]]+—[[:blank:]]+[^[:blank:]]/ { start_requirement(); next }
  /^###[[:blank:]]/    { finish_requirement(); next }
  id != "" && /^(-[[:blank:]]+)?Success:[[:blank:]]*[^<[:blank:]]/ { has_success = 1 }

  END {
    finish_requirement()
    if (!count) error("no requirement IDs found under Requirements (expected ### R1 — ...)")
    exit failed
  }
' "$spec" || fail=1

if [[ $fail -eq 0 ]]; then
  echo "OK: $spec passes the format contract"
fi
exit $fail
