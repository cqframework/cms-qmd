"""Combine the binding trace with usage evidence and classify each code system."""
import json, csv, glob, os, re, base64, collections

BUILD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build')
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.makedirs(BUILD, exist_ok=True)
PKG = os.path.expanduser('~/.fhir/packages')

bindings = json.load(open(os.path.join(BUILD, 'bindings.json'), encoding='utf-8'))
cs_rows = {r['system']: r for r in csv.DictReader(open(os.path.join(BUILD, 'codesystems.csv'), encoding='utf-8'))}

# value set -> systems, from the trace's resolution (recompute cheaply from csv)
sys_vs = {s: set(r['valuesets'].split()) for s, r in cs_rows.items()}
vs_sys = collections.defaultdict(set)
for s, vss in sys_vs.items():
    for v in vss:
        vs_sys[v].add(s)

# --- evidence: measure value sets (VSAC expansions used by the measures in this guide) ---
vsac = collections.defaultdict(lambda: {'n': 0, 'versions': set()})
for f in glob.glob(os.path.join(REPO, 'input/vocabulary/valueset/external/*.json')):
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    seen = set()
    for inc in d.get('compose', {}).get('include', []):
        if inc.get('system'):
            seen.add(inc['system']); vsac[inc['system']]['versions'].add(inc.get('version') or '')
    for c in d.get('expansion', {}).get('contains', []):
        if c.get('system'):
            seen.add(c['system']); vsac[c['system']]['versions'].add(c.get('version') or '')
    for s in seen:
        vsac[s]['n'] += 1

# --- evidence: codesystem declarations in shared and local CQL ---
decl = collections.defaultdict(set)
CS_RE = re.compile(r"^codesystem \"[^\"]*\": '([^']*)'", re.M)
for f in glob.glob(os.path.join(REPO, 'input/cql/*.cql')):
    name = os.path.basename(f)[:-4]
    if name.startswith('_') or name.startswith('Test'):
        continue
    for u in CS_RE.findall(open(f, encoding='utf-8').read()):
        decl[u].add(name)
for p, lib in [('hl7.fhir.uv.cql#2.0.0', 'FHIRCommon'), ('hl7.fhir.us.cql#2.0.0', 'USCoreCommon'),
               ('hl7.fhir.us.cql#2.0.0', 'USCoreElements'), ('fhir.onc.us-quality-core#0.5.0', 'USQualityCoreCommon')]:
    d = json.load(open(os.path.join(PKG, p, 'package', f'Library-{lib}.json'), encoding='utf-8'))
    t = [base64.b64decode(c['data']).decode() for c in d['content'] if c['contentType'] == 'text/cql'][0]
    for u in CS_RE.findall(t):
        decl[u].add(lib)

# --- per-system binding features ---
STRONG = {'required', 'extensible', 'preferred'}
feat = collections.defaultdict(lambda: {'cc_strong_paths': set(), 'code_only': True, 'datatype_only': True,
                                        'usqc_ms_paths': set(), 'profiles': set(), 'strengths': set(),
                                        'all_paths': set()})
for b in bindings:
    for s in vs_sys.get(b['vs'].split('|')[0], ()):
        f = feat[s]
        types = set((b.get('types') or '').split('|'))
        f['profiles'].add(b['root'].split('/')[-1])
        f['strengths'].add(b['strength'])
        f['all_paths'].add(b['path'])
        if b['level'] != 'FHIR-datatype':
            f['datatype_only'] = False
        if types & {'CodeableConcept', 'Coding', 'Quantity'}:
            f['code_only'] = False
            if b['strength'] in STRONG and b['level'] != 'FHIR-datatype':
                f['cc_strong_paths'].add(b['path'])
        if b['mustSupport'] and b['level'] in ('USQC', 'USCore'):
            f['usqc_ms_paths'].add(b['path'])

all_systems = set(cs_rows) | {s for s in vsac} | set(decl)
json.dump({s: {'vsac_n': vsac[s]['n'] if s in vsac else 0,
               'vsac_versions': sorted(x for x in (vsac[s]['versions'] if s in vsac else ()) if x),
               'decl': sorted(decl.get(s, ())),
               'bound': s in cs_rows,
               'code_only': feat[s]['code_only'] if s in feat else None,
               'datatype_only': feat[s]['datatype_only'] if s in feat else None,
               'cc_strong_paths': sorted(feat[s]['cc_strong_paths'])[:6] if s in feat else [],
               'ms_paths': sorted(feat[s]['usqc_ms_paths'])[:6] if s in feat else [],
               'strengths': sorted(x or '' for x in feat[s]['strengths']) if s in feat else [],
               'n_profiles': len(feat[s]['profiles']) if s in feat else 0,
               'title': cs_rows.get(s, {}).get('title', ''),
               'cs_version': cs_rows.get(s, {}).get('cs_version', ''),
               'cs_pkg': cs_rows.get(s, {}).get('cs_pkg', ''),
               'vs_versions': cs_rows.get(s, {}).get('vs_versions', ''),
               'sample_paths': sorted(feat[s]['all_paths'])[:5] if s in feat else []}
           for s in sorted(all_systems)}, open(os.path.join(BUILD, 'evidence.json'), 'w', encoding='utf-8'), indent=1)
print(len(all_systems))
