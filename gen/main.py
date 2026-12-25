"""Prints the test vectors of SipHash's authors.

Run it with `vectors.h` of https://github.com/veorq/SipHash. Each line has the
8 and the 16 bytes for one byte more than the line before.
"""

import re
import sys

with open(sys.argv[1], encoding="utf-8") as file:
    source = file.read()
rows = {}
for name in ("sip64", "sip128"):
    body = re.search(r"vectors_" + name + r"\[64\]\[\d+\] = \{(.*?)\n\};", source, re.S).group(1)
    rows[name] = ["".join(re.findall(r"0x([0-9a-f]{2})", row)) for row in re.findall(r"\{([^{}]*)\}", body)]
for short, wide in zip(rows["sip64"], rows["sip128"]):
    print(short, wide)
