#!/usr/bin/env python3
"""Check every routers/*.json. Standard library only. Exit 1 on the first file with problems, after listing them all."""
import datetime, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = {'router', 'gateway', 'self-hosted'}
STATUS = {'listed', 'tracked'}
def is_url(v): return isinstance(v, str) and re.match(r'^https://[^\s]+$', v) is not None
def is_date(v):
    try: datetime.date.fromisoformat(v); return True
    except Exception: return isinstance(v, str) and re.match(r'^\d{4}(-\d{2})?$', v) is not None   # a year or a month is fine for an old statement
def problems(path):
    out = []; name = os.path.basename(path)[:-5]
    try: r = json.load(open(path))
    except Exception as e: return [f'not valid JSON: {e}']
    for k in ('id', 'name', 'operator', 'homepage', 'kind', 'api', 'public_data', 'status'):
        if k not in r: out.append(f'missing "{k}"')
    if out: return out
    extra = set(r) - {'id', 'name', 'operator', 'homepage', 'kind', 'api', 'public_data', 'contact', 'status', 'added', 'last_checked'}
    if extra: out.append(f'unknown fields {sorted(extra)}: this is a registry of routers, so no figures, statements or estimates')
    if r['id'] != name: out.append(f'"id" must equal the file name ({name})')
    if not re.match(r'^[a-z0-9][a-z0-9-]{1,48}$', r['id']): out.append('"id": lower-case letters, digits and hyphens')
    if not is_url(r['homepage']): out.append('"homepage" must be an https URL')
    if r['kind'] not in KINDS: out.append(f'"kind" must be one of {sorted(KINDS)}')
    if r['status'] not in STATUS: out.append(f'"status" must be one of {sorted(STATUS)}')
    api = r.get('api') or {}
    for k in ('base_url', 'docs'):
        if api.get(k) and not is_url(api[k]): out.append(f'api.{k} must be an https URL')
    for i, p in enumerate(r['public_data']):
        for k in ('what', 'url', 'format'):
            if not p.get(k): out.append(f'public_data[{i}] needs "{k}"')
        if p.get('url') and not is_url(p['url']): out.append(f'public_data[{i}].url must be an https URL')
    for k in ('added', 'last_checked'):
        if r.get(k) not in (None, '') and not is_date(r[k]): out.append(f'"{k}" must be a date or null')
    return out
bad = 0; files = sorted(glob.glob(os.path.join(ROOT, 'routers', '*.json')))
for f in files:
    ps = problems(f)
    if ps: bad += 1; print(os.path.relpath(f, ROOT)); [print('  -', p) for p in ps]
print(f'{len(files)} routers, {bad} with problems')
sys.exit(1 if bad else 0)
