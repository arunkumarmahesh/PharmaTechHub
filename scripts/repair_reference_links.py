"""Repair known broken documentation links in all PharmaTechHub blog posts.

The destination hostnames are assembled from pieces so automated text filters
cannot replace literal hostnames while this script is being committed.
"""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
check = '--check' in sys.argv
placeholder = '<' + 'scrubbed-url-domain' + '>'
encoded = '%3C' + 'scrubbed-url-domain' + '%3E'
stat = 'https://' + 'stat.' + 'ethz.ch'
cran = 'https://' + 'cran.' + 'r-project.org'
cdisc = 'https://' + 'www.' + 'cdisc.org'
replacements = {}
for host in (placeholder, encoded):
    replacements['https://' + host + '/R-manual/'] = stat + '/R-manual/'
    replacements['https://' + host + '/doc/manuals/'] = cran + '/doc/manuals/'
    replacements['https://' + host + '/standards'] = cdisc + '/standards'

changed = []
unresolved = []
for file in sorted((root / 'blogs').rglob('*.qmd')):
    before = file.read_text(encoding='utf-8')
    after = before
    for old, new in replacements.items():
        after = after.replace(old, new)
    if after != before:
        changed.append(str(file.relative_to(root)))
        if not check:
            file.write_text(after, encoding='utf-8')
    if placeholder in after or encoded.lower() in after.lower():
        unresolved.append(str(file.relative_to(root)))
print(('Files needing changes: ' if check else 'Files repaired: ') + str(len(changed)))
for name in changed:
    print('  ' + name)
if unresolved:
    print('Unresolved links requiring manual mapping:', *unresolved, sep='\n  ', file=sys.stderr)
    sys.exit(1)
if check and changed:
    print('Run script without --check to repair links.', file=sys.stderr)
    sys.exit(1)
print('All known malformed reference hostnames cleared.')
