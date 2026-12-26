#!/usr/bin/env bash
# Checks that a task's design is approved and links the spec's latest revision.
# Revisions are sibling files named spec-<requirements>-<revision>.md; a spec with
# another name counts as revision 1.
# Exit: 0 allowed, 1 blocked, 2 error, 3 ask the user.
set -u

die() { echo "ERROR: $*"; exit 2; }

readable() { [[ -f "$1" && -r "$1" ]] || die "cannot read file: $1"; }

absolute() { (cd "$(dirname "$1")" 2>/dev/null && printf '%s/%s\n' "$(pwd)" "$(basename "$1")"); }

# Value of a header line, which must come before the first section.
field() {
  awk -v label="$2" '
    { sub(/\r$/, "") }
    /^## / { exit }
    index($0, label) == 1 {
      value = substr($0, length(label) + 1)
      gsub(/`/, "", value)
      gsub(/^[ \t]+|[ \t]+$/, "", value)
      print value
      exit
    }
  ' "$1"
}

# Path from a plain value or a Markdown link.
path_field() {
  field "$1" "$2" | sed -e 's/^\[.*\](\(.*\))$/\1/' -e 's/^<\(.*\)>$/\1/' -e 's/#.*$//'
}

[[ $# == 1 ]] || { echo "usage: check-spec-revision.sh <handoff>" >&2; exit 2; }
readable "$1"
handoff=$(absolute "$1")

index=$(path_field "$handoff" '- **Design:**')
[[ -n "$index" ]] || die "no Design link in $handoff"
[[ "$index" == /* ]] || index="$(dirname "$handoff")/$index"
readable "$index"
index=$(absolute "$index")

spec=$(path_field "$index" '- **Spec:**')
[[ "$spec" == /* ]] || die "Spec is not an absolute path in $index"
readable "$spec"

name=${spec##*/}
stem=${name%.*}
stem=spec-${stem#spec-}
design_revision=1
if [[ "$name" =~ ^(spec-.+)-([1-9][0-9]*)\.md$ ]]; then
  stem=${BASH_REMATCH[1]}
  design_revision=${BASH_REMATCH[2]}
fi

latest=$spec
latest_revision=$design_revision
for file in "${spec%/*}/$stem"-*.md; do
  number=${file##*/}
  number=${number#"$stem"-}
  number=${number%.md}
  [[ "$number" =~ ^[1-9][0-9]*$ ]] || continue
  if ((number > latest_revision)); then
    latest=$file
    latest_revision=$number
  fi
done

if [[ -n "$(field "$index" '- **Approval:**')" ]]; then
  echo "BLOCKED: design awaits approval: $index"
  exit 1
elif ((design_revision != latest_revision)); then
  echo "ASK: design is for spec revision $design_revision; the spec is at revision $latest_revision"
  echo "Spec: $latest"
  exit 3
fi
echo "ALLOWED: design matches spec revision $latest_revision"
