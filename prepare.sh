#!/bin/bash
cd "$( dirname "${BASH_SOURCE[0]}" )"
day=$( date +%d )
dir="python/${day}"

mkdir -pv "${dir}"
if [ ! -f "${dir}/first.py" ]; then
    cp -v "python/first.py" "${dir}/first.py"
fi
if [ ! -f "${dir}/second.py" ]; then
    cp -v "python/first.py" "${dir}/second.py"
fi
