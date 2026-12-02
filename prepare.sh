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

cd "${dir}"
touch "test_0.txt"
touch "test_1.txt"
touch "test_2.txt"
touch "test_3.txt"
touch "test_4.txt"
touch "test_5.txt"
touch "test_6.txt"
touch "test_7.txt"
touch "test_8.txt"
touch "test_9.txt"