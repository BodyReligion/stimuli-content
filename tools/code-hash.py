#!/usr/bin/env python3
"""Print the fingerprint of a discount code for codes.json (the app compares fingerprints, so codes never appear publicly)."""
import hashlib, re, sys
for c in sys.argv[1:]:
    c = re.sub(r'[^A-Z0-9]', '', c.upper())
    print(c, hashlib.sha256(('stimuli-code:' + c).encode()).hexdigest())
