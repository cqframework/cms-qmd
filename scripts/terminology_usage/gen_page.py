"""Render the code system tables for terminology_usage.md from codesystem-availability.csv."""
import csv, os

BUILD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build')
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.makedirs(BUILD, exist_ok=True)
rows = list(csv.DictReader(open(os.path.join(BUILD, 'codesystem-availability.csv'), encoding='utf-8')))

NAMES = {
    'http://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets': 'HCPCS Level II (http)',
    'https://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets': 'HCPCS Level II (https)',
    'https://www.cdc.gov/nhsn/cdaportal/terminology/codesystem/hsloc.html': 'CDC/NHSN Healthcare Service Location (HSLOC)',
    'http://nucc.org/provider-taxonomy': 'NUCC Health Care Provider Taxonomy',
    'http://www.nubc.org/patient-discharge': 'NUBC Patient Discharge Status',
    'http://hl7.org/fhir/explanationofbenefit-status': 'ExplanationOfBenefitStatus',
    'http://hl7.org/fhir/us/carin-bb/CodeSystem/C4BBInstitutionalClaimSubType': 'C4BB Institutional Claim SubType',
    'http://hl7.org/fhir/us/carin-bb/CodeSystem/C4BBSupportingInfoType': 'C4BB Supporting Info Type',
    'https://www.usps.com/': 'USPS state codes',
    'urn:ietf:bcp:13': 'MIME types (BCP 13)',
    'urn:iso:std:iso:4217': 'ISO 4217 currency codes',
    'http://hl7.org/fhir/sid/icd-9-cm': 'ICD-9-CM',
    'http://terminology.hl7.org/CodeSystem/PMIXTransmissionFormRxOriginCodeType': 'PMIX Transmission Form Rx Origin',
    'http://unstats.un.org/unsd/methods/m49/m49.htm': 'UN M49 regions',
    'urn:oid:1.2.36.1.2001.1005.17': 'Australian Medicines Terminology (example)',
    'urn:oid:2.16.840.1.113883.6.238': 'CDC Race and Ethnicity',
    'http://snomed.info/sct': 'SNOMED CT (US Edition)',
    'http://www.cms.gov/Medicare/Coding/ICD10': 'ICD-10-PCS',
    'http://www.ama-assn.org/go/cpt': 'CPT',
    'http://www.ada.org/cdt': 'CDT',
    'https://nahdo.org/sopt': 'Source of Payment Typology (SOPT)',
    'https://www.cms.gov/Medicare/Medicare-Fee-for-Service-Payment/HospitalAcqCond/Coding': 'CMS Present on Admission Indicators',
}


def esc(t):
    return t.replace('|', '\\|')


def version(r):
    v = r['version']
    s = r['system']
    external = not s.startswith(('http://terminology.hl7.org', 'http://hl7.org/fhir')) or s.startswith('http://hl7.org/fhir/sid/')
    if external and r['version_source'].startswith('hl7.terminology'):
        return ''  # THO stub resource version, not the edition of the code system
    if s == 'http://dicom.nema.org/resources/ontology/DCM':
        return ''
    if r['system'] == 'http://snomed.info/sct':
        v = ', '.join(x.rsplit('/', 1)[-1] for x in v.split(', '))
    return v


def note(r):
    why = r['rationale']
    all_paths = [p.strip() for p in r['key_paths'].split(';') if p.strip()]
    paths = ', '.join(f'`{p}`' for p in all_paths[:3])
    if len(all_paths) > 3:
        paths = 'elements including ' + paths
    if why.startswith(('Used by', 'Declared in')):
        extra = ' The bound elements are code-typed, so logic compares strings.' if 'code-typed' in why else ''
        return (f'Bound on {paths}.' if paths else 'Not bound in any profile.') + extra
    return why


def vsac(r):
    status, vname, default, *other = r['in_vsac'].split('|')
    if status == 'yes':
        default = default.rsplit('/version/', 1)[-1]  # SNOMED CT edition URIs
        return f'Yes ({vname} {default})'.replace(' )', ')')
    if status == 'scheme':
        return f'As `{other[0]}` only'
    if r['code_only'] == 'True':
        return 'No (not needed: code-typed)'
    return '**No**'


def name(r):
    return NAMES.get(r['system']) or r['title'] or r['system']


def table(cat, detailed):
    out = []
    sel = [r for r in rows if r['category'] == cat]
    sel.sort(key=lambda r: name(r).lower())
    if detailed:
        out.append('| Code system | URL | Version | In VSAC | Measure value sets | Declared in | Notes |')
        out.append('|----|----|----|----|----|----|----|')
        for r in sel:
            out.append(f"| {esc(name(r))} | `{r['system']}` | {esc(version(r))} | {esc(vsac(r))} | {r['measure_valuesets'] if r['measure_valuesets'] != '0' else ''} "
                       f"| {r['cql_declared_in']} | {esc(note(r))} |")
    else:
        out.append('| Code system | URL | Version | Bound on (examples) |')
        out.append('|----|----|----|----|')
        for r in sel:
            paths = ', '.join(f'`{p.strip()}`' for p in r['key_paths'].split(';')[:3] if p.strip())
            out.append(f"| {esc(name(r))} | `{r['system']}` | {esc(version(r))} | {esc(paths)} |")
    out.append('{: .grid}')
    return '\n'.join(out), len(sel)


parts = {}
for key, cat, detailed in [
        ('VS', '1. Value sets: required', True), ('VSP', '2. Value sets: possible', True),
        ('LOGIC', '3. Logic only (direct-reference codes)', True), ('UNITS', '3. Logic only (units)', True),
        ('CODE', '4. Not needed: code-typed (compare as strings)', False), ('NO', '5. Not needed', False)]:
    parts[key] = table(cat, detailed)
for k, (t, n) in parts.items():
    open(os.path.join(BUILD, f'table_{k}.md'), 'w', encoding='utf-8').write(t + '\n')
    print(k, n)
