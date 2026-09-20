#!/usr/bin/env python3
"""Check every routers/*.json. Standard library only. Exit 1 on the first file with problems, after listing them all."""
import datetime, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = {'router', 'gateway', 'self-hosted'}
STATUS = {'listed', 'tracked'}
VOLUME = {'published', 'estimated', 'not published'}
def is_url(v): return isinstance(v, str) and re.match(r'^https://[^\s]+$', v) is not None
def is_date(v):
    try: datetime.date.fromisoformat(v); return True
    except Exception: return isinstance(v, str) and re.match(r'^\d{4}(-\d{2})?$', v) is not None   # a year or a month is fine for an old statement
def problems(path):
    out = []; name = os.path.basename(path)[:-5]
    try: r = json.load(open(path))
    except Exception as e: return [f'not valid JSON: {e}']
    for k in ('id', 'name', 'operator', 'homepage', 'kind', 'publishes', 'volume_statements', 'routerflow'):
        if k not in r: out.append(f'missing "{k}"')
    if out: return out
    if r['id'] != name: out.append(f'"id" must equal the file name ({name})')
    if not re.match(r'^[a-z0-9][a-z0-9-]{1,48}$', r['id']): out.append('"id": lower-case letters, digits and hyphens')
    if not is_url(r['homepage']): out.append('"homepage" must be an https URL')
    if r['kind'] not in KINDS: out.append(f'"kind" must be one of {sorted(KINDS)}')
    for i, p in enumerate(r['publishes']):
        for k in ('what', 'url', 'unit', 'export'):
            if not p.get(k): out.append(f'publishes[{i}] needs "{k}"')
        if p.get('url') and not is_url(p['url']): out.append(f'publishes[{i}].url must be an https URL')
    for i, s in enumerate(r['volume_statements']):
        for k in ('quote', 'url', 'date', 'who'):
            if not s.get(k): out.append(f'volume_statements[{i}] needs "{k}"')
        if s.get('url') and not is_url(s['url']): out.append(f'volume_statements[{i}].url must be an https URL')
        if s.get('date') and not is_date(s['date']): out.append(f'volume_statements[{i}].date must be YYYY, YYYY-MM or YYYY-MM-DD')
        if not isinstance(s.get('read_by_us', False), bool): out.append(f'volume_statements[{i}].read_by_us must be true or false')
    rf = r['routerflow']
    if rf.get('status') not in STATUS: out.append(f'routerflow.status must be one of {sorted(STATUS)}')
    if rf.get('volume') not in VOLUME: out.append(f'routerflow.volume must be one of {sorted(VOLUME)}')
    if r.get('last_checked') not in (None, '') and not is_date(r['last_checked']): out.append('"last_checked" must be a date or null')
    api = r.get('api') or {}
    if api.get('base_url') and not is_url(api['base_url']): out.append('api.base_url must be an https URL')
    return out
bad = 0; files = sorted(glob.glob(os.path.join(ROOT, 'routers', '*.json')))
for f in files:
    ps = problems(f)
    if ps: bad += 1; print(os.path.relpath(f, ROOT)); [print('  -', p) for p in ps]
print(f'{len(files)} routers, {bad} with problems')
sys.exit(1 if bad else 0)
