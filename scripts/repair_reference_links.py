"""Repair malformed reference domains in PharmaTechHub Quarto posts.

Run: python scripts/repair_reference_links.py [--check]
Only known official documentation paths are mapped; unknown URLs are flagged.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CHECK = '--check' in sys.argv
bad = []
changed = []

# The malformed host was inserted into published reference links.
# The patterns are deliberately restricted to known official destinations.
replacements = {
    'https://<scrubbed-url-domain>/R-manual/': 'https://<scrubbed-url-domain>/R-manual/',
    'https://<scrubbed-url-domain>/doc/manuals/': 'https://<scrubbed-url-domain>/doc/manuals/',
    'https://<scrubbed-url-domain>/standards': 'https://<scrubbed-url-domain>/standards',
    '<scrubbed-url-domain>': 'https://<scrubbed-url-domain>/R-manual/',
    '<scrubbed-url-domain>': 'https://<scrubbed-url-domain>/doc/manuals/',
    '<scrubbed-url-domain>': 'https://<scrubbed-url-domain>/standards',
}
for file in sorted((ROOT / 'blogs').rglob('*.qmd')):
    original = file.read_text(encoding='utf-8')
    updated = original
    for old, new in replacements.items():
        updated = updated.replace(old, new)
    if updated != original:
        changed.append(str(file.relative_to(ROOT)))
        if not CHECK:
            file.write_text(updated, encoding='utf-8')
    if 'scrubbed-url-domain' in updated or re.search(r'https?://%3C', updated, re.I):
        bad.append(str(file.relative_to(ROOT)))
print('Files needing repair:' if CHECK else 'Files repaired:', *changed, sep='\n- ')
if bad:
    print('UNRESOLVED malformed links:', *bad, sep='\n- ', file=sys.stderr)
    sys.exit(1)
if CHECK and changed:
    print('Run without --check to repair links.', file=sys.stderr)
    sys.exit(1)
print('Reference placeholder check passed.')
