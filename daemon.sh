#!/bin/bash
cd "$( dirname "${BASH_SOURCE[0]}" )"
day=$( date +%d )
dir="python/${day}"

cd "${dir}"
inotifywait -m "." -e close_write --include '.*\.py$' |
    while read -r directory events filename; do
        echo ""
        python3 "${filename}"
    done