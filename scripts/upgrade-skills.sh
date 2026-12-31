#!/bin/sh

set -u

for command in omp jq; do
    if ! command -v "$command" >/dev/null 2>&1; then
        printf 'Required command not found: %s\n' "$command" >&2
        exit 1
    fi
done

marketplace=jimmy-kao
plugin=skills@$marketplace

upgrade_profile() {
    profile=$1
    printf '\n==> %s\n' "$profile"
    installed=$(omp --profile="$profile" plugin list --json) || return 1
    present=$(printf '%s\n' "$installed" | jq -r --arg id "$plugin" \
        'any(.marketplace[]; .id == $id and any(.entries[]; .scope == "user"))') || return 1
    if [ "$present" = false ]; then
        printf 'Skipping: %s is not installed at user scope.\n' "$plugin"
        return 0
    fi

    omp --profile="$profile" plugin marketplace update "$marketplace" &&
        omp --profile="$profile" plugin upgrade "$plugin" --scope=user
}

status=0
run_profile() {
    if ! upgrade_profile "$1"; then
        printf 'Upgrade failed for profile: %s\n' "$1" >&2
        status=1
    fi
}

run_profile default
for dir in "$HOME"/.omp/profiles/*; do
    [ -d "$dir" ] || continue
    name=${dir##*/}
    [ "$name" != default ] || continue
    run_profile "$name"
done
exit "$status"
