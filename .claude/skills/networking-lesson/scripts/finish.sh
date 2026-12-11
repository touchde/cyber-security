#!/bin/zsh
# Finish a Networking for Security lesson (book only) from its template:
#   finish.sh <lesson folder> <TMP>      TMP holds <lesson>-out.json (capture.py) and <lesson>/book.md (the template)
set -e
F=$1; TMP=$2
cd "$(dirname $0)/../../../.."
L=04-networking/sections/$F; SK=.claude/skills/networking-lesson/scripts
python3 $SK/fill_template.py $L/examples $TMP/$F-out.json $L/en/book.md $TMP/$F/book.md | tail -1
npx --yes prettier@3.3.3 --write $L/en >/dev/null
python3 $SK/check.py $L $TMP/$F-out.json | tail -8
python3 tools/build_lessons.py networking $F 2>&1 | tail -2
