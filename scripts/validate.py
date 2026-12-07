#!/usr/bin/env python3
"""Structural check; no external services, no runtime execution."""
from pathlib import Path
import json, re, sys, xml.etree.ElementTree as ET
root = Path(__file__).resolve().parents[1]
errors = []
skills = sorted((root / 'skills').glob('*/SKILL.md'))
for f in skills:
    text = f.read_text()
    parts = text.split('---', 2)
    if len(parts) != 3 or parts[0].strip():
        errors.append(f'{f}: missing frontmatter'); continue
    if not re.search(r'^name: '+re.escape(f.parent.name)+r'\s*$', parts[1], re.M): errors.append(f'{f}: name mismatch')
    if not re.search(r'^description: .+', parts[1], re.M): errors.append(f'{f}: missing description')
for f in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', f.read_text()):
        if re.match(r'^(https?://|mailto:|#)', link): continue
        if not (f.parent / link.split('#')[0]).exists(): errors.append(f'{f.relative_to(root)}: missing {link}')
for f in root.rglob('*.json'):
    try: json.loads(f.read_text())
    except ValueError as e: errors.append(f'{f}: {e}')
for f in (root/'assets').glob('*.svg'):
    try: ET.parse(f)
    except ET.ParseError as e: errors.append(f'{f}: {e}')
scenarios=json.loads((root/'evaluations/scenarios.json').read_text())
if len({s['id'] for s in scenarios}) != len(scenarios): errors.append('duplicate scenario IDs')
if len(skills) < 18: errors.append('missing skills')
catalog=(root/'skills/README.md').read_text(); meta=(root/'skills/anbos-architect/SKILL.md').read_text()
for f in skills:
    n=f.parent.name
    if n=='anbos-architect': continue
    if f'{n}/SKILL.md' not in catalog: errors.append(f'{n}: not in skills/README.md')
    if f'../{n}/SKILL.md' not in meta: errors.append(f'{n}: not routed by anbos-architect')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'PASS: {len(skills)} skills, Markdown local links, JSON fixtures, SVG XML, {len(scenarios)} evaluation scenarios. No runtime tests executed.')
