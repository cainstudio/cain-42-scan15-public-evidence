#!/usr/bin/env python3
from pathlib import Path
import sys
p = Path('/root/AGENTS.md')
t = p.read_text(encoding='utf-8')
bad = [
    'Independent scientific replications: 0. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.', # old stale blanket line
    'INDEPENDENT EXTERNAL REPLICATIONS: 0',
    'Signed verifications: 3 (Amanda, paid review; Darla Brown, signed engine run; Grokbot, commissioned AI audit). Always show this count (user, 2026-12-28).',
]
missing = []
for s in ['Never assert a stale zero', 'Class E', 'Darla Brown', 'Amanda']:
    if s not in t:
        missing.append(s)
found_bad = [s for s in bad if s in t]
if found_bad or missing:
    print('FAIL')
    for s in found_bad: print('BAD:', s[:80])
    for s in missing: print('MISSING:', s)
    sys.exit(1)
print('OK')
