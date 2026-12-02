"""Trace bindings of all US Quality Core 0.5.0 profiles/extensions through US Core 6.1.0 to
base FHIR R4, resolve the bound value sets, and gather the referenced code systems."""
import json, os, glob, collections, csv, sys

PKG = os.path.expanduser('~/.fhir/packages')
BUILD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build')
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.makedirs(BUILD, exist_ok=True)
# resolution order: USQC first, then its dependencies, then US Core's
ORDER = ['fhir.onc.us-quality-core#0.5.0', 'hl7.fhir.us.core#6.1.0', 'hl7.fhir.uv.extensions.r4#5.3.0',
         'hl7.terminology.r4#7.1.0', 'hl7.fhir.r4.core#4.0.1', 'fhir.dicom#2024.1.20240120',
         'us.nlm.vsac#0.11.0', 'us.nlm.vsac#0.18.0', 'hl7.fhir.uv.sdc#3.0.0', 'ihe.formatcode.fhir#1.1.0',
         'hl7.fhir.uv.extensions.r4#1.0.0', 'hl7.terminology.r4#5.0.0']

res = {'StructureDefinition': {}, 'ValueSet': {}, 'CodeSystem': {}}
origin_pkg = {}
_index = {}  # (rt, key) -> file
for p in ORDER:
    idx = os.path.join(PKG, p, 'package', '.index.json')
    if not os.path.exists(idx):
        continue
    for e in json.load(open(idx, encoding='utf-8')).get('files', []):
        rt, u = e.get('resourceType'), e.get('url')
        if rt not in res or not u:
            continue
        for key in (u, f"{u}|{e.get('version')}"):
            if (rt, key) not in _index:
                _index[(rt, key)] = os.path.join(PKG, p, 'package', e['filename'])
                origin_pkg[(rt, key)] = p


class Lazy(dict):
    def __init__(self, rt):
        super().__init__(); self.rt = rt
    def get(self, key, default=None):
        if key in self:
            return self[key]
        f = _index.get((self.rt, key))
        if not f:
            return default
        d = json.load(open(f, encoding='utf-8'))
        self[key] = d
        return d
    def keys_all(self):
        return [k for (rt, k) in _index if rt == self.rt]


res = {k: Lazy(k) for k in res}


def sd(url):
    return res['StructureDefinition'].get(url) or res['StructureDefinition'].get(url.split('|')[0])


def level_of(s):
    p = origin_pkg.get(('StructureDefinition', s['url']), '')
    return {'fhir.onc.us-quality-core#0.5.0': 'USQC', 'hl7.fhir.us.core#6.1.0': 'USCore',
            'hl7.fhir.r4.core#4.0.1': 'FHIR'}.get(p, p)


PRIMITIVE_OR_SKIP = {'Extension', 'Meta', 'Narrative', 'Reference', 'Resource', 'Element', 'BackboneElement',
                     'xhtml', 'canonical', 'Element'}

bindings = []  # dicts


def binding_vsets(el):
    out = []
    b = el.get('binding') or {}
    if b.get('valueSet'):
        out.append((b['valueSet'], b.get('strength')))
    for ext in b.get('extension', []):
        u = ext.get('url', '')
        if u.endswith('elementdefinition-maxValueSet') and ext.get('valueCanonical'):
            out.append((ext['valueCanonical'], 'max'))
        if u.endswith('elementdefinition-minValueSet') and ext.get('valueCanonical'):
            out.append((ext['valueCanonical'], 'min'))
        if u.endswith('additional-binding') or u.endswith('additionalBinding'):
            vs = [x for x in ext.get('extension', []) if x.get('url') == 'valueSet']
            pur = [x for x in ext.get('extension', []) if x.get('url') == 'purpose']
            if vs:
                out.append((vs[0].get('valueCanonical'), 'additional:' + (pur[0].get('valueCode') if pur else '')))
    return out


_memo = {}


def local_bindings(s, stack=frozenset()):
    """Bindings of a structure, relative to its root, including nested datatypes and extensions."""
    key = s['url']
    if key in _memo:
        return _memo[key]
    out = []
    _memo[key] = out  # guard recursion
    for el in s.get('snapshot', {}).get('element', []):
        if el.get('max') == '0':
            continue
        path = el['path']
        rel = path.split('.', 1)[1] if '.' in path else ''
        types = '|'.join(sorted({t.get('code') for t in el.get('type', []) if t.get('code')}))
        for vs, strength in binding_vsets(el):
            out.append((rel, vs, strength, el.get('mustSupport', False), level_of(s), s['url'], types))
        if not rel:
            continue
        for t in el.get('type', []):
            code = t.get('code')
            if code == 'Extension':
                for prof in t.get('profile', []):
                    e = sd(prof)
                    if e and prof not in stack:
                        name = e.get('name') or prof.split('/')[-1]
                        for r, vs, st, ms, lv, u, ty in local_bindings(e, stack | {prof}):
                            out.append((f'{rel}[{name}]' + ('.' + r if r else ''), vs, st, ms, lv, u, ty))
                continue
            if not code or code in PRIMITIVE_OR_SKIP or code[0].islower():
                continue
            dt = sd('http://hl7.org/fhir/StructureDefinition/' + code)
            if dt and dt.get('kind') == 'complex-type' and code not in stack and len(stack) < 4:
                for r, vs, st, ms, lv, u, ty in local_bindings(dt, stack | {code}):
                    out.append((rel + ('.' + r if r else ''), vs, st, False, 'FHIR-datatype', u, ty))
    return out


usqc_sds = [res['StructureDefinition'].get(k) for k in res['StructureDefinition'].keys_all()
            if origin_pkg[('StructureDefinition', k)] == 'fhir.onc.us-quality-core#0.5.0' and '|' not in k]
for s in usqc_sds:
    # the profile itself and every ancestor up to base FHIR
    chain, cur = [], s
    while cur is not None and cur['url'] not in [c['url'] for c in chain]:
        chain.append(cur)
        bd = cur.get('baseDefinition')
        cur = sd(bd) if bd else None
    for c in chain:
        if c.get('kind') in ('resource', 'complex-type') or c.get('type') == 'Extension':
            for r, vs, st, ms, lv, u, ty in local_bindings(c):
                bindings.append(dict(root=s['url'], level=lv, sd=u, path=c['type'] + ('.' + r if r else ''),
                                     vs=vs, strength=st, mustSupport=ms, types=ty))

print('profiles and extensions:', len(usqc_sds), 'binding rows:', len(bindings), file=sys.stderr)

# ---- resolve value sets to code systems ----
vs_systems = {}


def resolve_vs(url, seen=()):
    if url in vs_systems:
        return vs_systems[url]
    base = url.split('|')[0]
    v = res['ValueSet'].get(url) or res['ValueSet'].get(base)
    out = {'found': v is not None, 'pkg': origin_pkg.get(('ValueSet', url)) or origin_pkg.get(('ValueSet', base)),
           'systems': {}, 'title': (v or {}).get('title') or (v or {}).get('name')}
    vs_systems[url] = out
    if not v:
        return out
    for inc in v.get('compose', {}).get('include', []):
        if inc.get('system'):
            out['systems'].setdefault(inc['system'], set()).add(inc.get('version') or '')
        for sub in inc.get('valueSet', []):
            if sub not in seen:
                for sysu, vers in resolve_vs(sub, seen + (url,))['systems'].items():
                    out['systems'].setdefault(sysu, set()).update(vers)
    for c in v.get('expansion', {}).get('contains', []):
        if c.get('system'):
            out['systems'].setdefault(c['system'], set()).add(c.get('version') or '')
    return out


cs_rows = collections.defaultdict(lambda: {'versions': set(), 'valuesets': set(), 'paths': set(), 'levels': set(),
                                          'strengths': set(), 'ms': False, 'roots': set()})
unresolved = collections.defaultdict(set)
for b in bindings:
    r = resolve_vs(b['vs'])
    if not r['found'] or not r['systems']:
        unresolved[b['vs']].add(b['path'])
    for sysu, vers in r['systems'].items():
        row = cs_rows[sysu]
        row['versions'].update(x for x in vers if x)
        row['valuesets'].add(b['vs'].split('|')[0])
        row['paths'].add(b['path'])
        row['levels'].add(b['level'])
        row['strengths'].add(b['strength'])
        row['roots'].add(b['root'].split('/')[-1])
        row['ms'] = row['ms'] or b['mustSupport']

out = []
for sysu, row in sorted(cs_rows.items()):
    cs = res['CodeSystem'].get(sysu)
    cs = {k: cs.get(k) for k in ('title','name','version','content','concept')} if cs else None
    out.append({
        'system': sysu,
        'title': (cs or {}).get('title') or (cs or {}).get('name') or '',
        'cs_pkg': origin_pkg.get(('CodeSystem', sysu), ''),
        'cs_version': (cs or {}).get('version', ''),
        'cs_content': (cs or {}).get('content', ''),
        'cs_count': len((cs or {}).get('concept', []) or []),
        'vs_versions': ';'.join(sorted(row['versions'])),
        'levels': ';'.join(sorted(row['levels'])),
        'strengths': ';'.join(sorted(x or '' for x in row['strengths'])),
        'mustSupport': row['ms'],
        'n_profiles': len(row['roots']),
        'n_paths': len(row['paths']),
        'valuesets': ' '.join(sorted(row['valuesets'])),
        'sample_paths': ' ; '.join(sorted(row['paths'])[:8]),
    })

d = BUILD
with open(os.path.join(d, 'codesystems.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
with open(os.path.join(d, 'bindings.json'), 'w', encoding='utf-8') as f:
    json.dump(bindings, f)
with open(os.path.join(d, 'unresolved.json'), 'w', encoding='utf-8') as f:
    json.dump({k: sorted(v)[:5] for k, v in unresolved.items()}, f, indent=1)
print('code systems:', len(out), 'unresolved value sets:', len(unresolved), file=sys.stderr)
