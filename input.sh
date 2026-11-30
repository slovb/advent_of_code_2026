#!/bin/bash
cd "$( dirname "${BASH_SOURCE[0]}" )"
year=$( date +%Y )
dayNoPad=$( date +%-d )
session=$( <session.txt )
filename="input.txt"

day=$( date +%d )
daydir="python/${day}"

if [ ! -f "${filename}" ]; then
    curl https://adventofcode.com/${year}/day/${dayNoPad}/input --cookie "session=${session}" > "${filename}"
    cat "${filename}"
fi
if [ -f "${filename}" ] && [ -d "${daydir}" ] && [ ! -f "${daydir}/input.txt" ]; then
    cp -v "${filename}" "${daydir}"
fi
