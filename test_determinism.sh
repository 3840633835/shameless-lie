#!/bin/sh
# Check that two runs of main.py write byte-identical output, that the
# output matches entry.txt in this repo, and that it passes the gate
# (UTF-8 text, 1 to 88 characters, 1 to 5 words, not only white space).
set -e
cd "$(dirname "$0")"
rm -rf /tmp/sl_a /tmp/sl_b
mkdir -p /tmp/sl_a /tmp/sl_b
MAKEFUN_OUTPUT_DIR=/tmp/sl_a python3 main.py > /tmp/sl_a.stdout
MAKEFUN_OUTPUT_DIR=/tmp/sl_b python3 main.py > /tmp/sl_b.stdout
cmp /tmp/sl_a/entry.txt /tmp/sl_b/entry.txt && echo "deterministic: identical bytes"
cmp /tmp/sl_a/entry.txt entry.txt && echo "matches entry.txt in repo"
cmp /tmp/sl_a.stdout /tmp/sl_b.stdout && echo "stdout deterministic"
python3 -c "
import os
p = '/tmp/sl_a/entry.txt'
d = open(p, 'rb').read()
t = d.decode('utf-8')
assert 1 <= len(t) <= 88, len(t)
w = t.split()
assert 1 <= len(w) <= 5, len(w)
assert t.strip(), 'only white space'
assert not t.endswith('\n'), 'no trailing newline'
assert (os.stat(p).st_mode & 0o777) == 0o644, oct(os.stat(p).st_mode)
print('gate ok: %d chars, %d words, %d bytes, mode 0644' % (len(t), len(w), len(d)))
print('entry:', t)
"
