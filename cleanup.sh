#!/bin/bash
cd "$( dirname "${BASH_SOURCE[0]}" )"

if [ -f "input.txt" ]; then
    rm -v "input.txt"
fi

day=$( date +%d )
dir="python/${day}"
cd "${dir}"

find . -maxdepth 1 -type f -size 0 -name "test_*.txt" -delete -print