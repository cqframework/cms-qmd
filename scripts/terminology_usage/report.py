"""Assign a category and rationale to every code system and write the final CSV."""
import json, csv, os

BUILD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build')
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.makedirs(BUILD, exist_ok=True)
e = json.load(open(os.path.join(BUILD, 'evidence.json'), encoding='utf-8'))

VS = '1. Value sets: required'
VSP = '2. Value sets: possible'
LOGIC = '3. Logic only (direct-reference codes)'
UNITS = '3. Logic only (units)'
NO_CODE = '4. Not needed: code-typed (compare as strings)'
NO = '5. Not needed'

# judgement for systems without direct evidence of use, or where evidence needs qualifying
OVERRIDE = {
    'https://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets': (VS, 'HCPCS Level II as bound by US Core 6.1.0 (https). VSAC and THO 7.x use http://; see URL note.'),
    'http://unitsofmeasure.org': (UNITS, 'Units on Quantity values; needed by the engine for unit conversion and comparison, not for value sets.'),
    'http://www.nubc.org/patient-discharge': (VSP, 'Discharge disposition as US systems record it (US Core preferred, must-support). Needed if discharge status logic moves off SNOMED value sets; NUBC codes are licensed (AHA), so VSAC availability needs confirming.'),
    'http://nucc.org/provider-taxonomy': (VSP, 'PractitionerRole.specialty (US Core extensible, must-support); needed for provider-type attribution or eligibility.'),
    'http://terminology.hl7.org/CodeSystem/admit-source': (VSP, 'Encounter.hospitalization.admitSource; transfer-in exclusions. US systems tend to use NUBC point-of-origin codes, which are not bound.'),
    'http://hl7.org/fhir/sid/icd-9-cm': (NO, 'Legacy; US Core allows it on Condition.code for historical data, but CMS eCQM value sets no longer carry ICD-9-CM codes.'),
    'http://hl7.org/fhir/us/core/CodeSystem/us-core-category': (LOGIC, 'US Core category (sdoh, functional-status, disability-status, cognitive-status) on Observation, Condition and ServiceRequest.'),
    'http://terminology.hl7.org/CodeSystem/v2-0074': (LOGIC, 'DiagnosticReport.category (LAB, RAD, ...).'),
    'http://terminology.hl7.org/CodeSystem/v3-ParticipationType': (LOGIC, 'Encounter.participant.type (attender, primary performer); attribution logic.'),
    'http://terminology.hl7.org/CodeSystem/participant-type': (LOGIC, 'Encounter.participant.type; attribution logic.'),
    'http://terminology.hl7.org/CodeSystem/v3-ActReason': (VSP, 'Immunization.statusReason (must-support). Negation reasons are normally SNOMED value sets, but some systems send ActReason codes (e.g. IMMUNE, MEDPREC).'),
    'http://terminology.hl7.org/CodeSystem/v3-NullFlavor': (LOGIC, 'UNK, ASKU and similar in race, ethnicity and other extensions.'),
    'http://dicom.nema.org/resources/ontology/DCM': (VSP, 'ImagingStudy modality; only for imaging measures.'),
    'http://terminology.hl7.org/CodeSystem/subscriber-relationship': (NO, 'Coverage.relationship; unlikely in measure logic.'),
    'http://terminology.hl7.org/CodeSystem/discharge-disposition': (NO, 'THO example codes; US systems use NUBC (see that row).'),
    'https://www.cdc.gov/nhsn/cdaportal/terminology/codesystem/hsloc.html': (VS, 'CDC/NHSN location codes; used by measure value sets and CQMConcepts, but not bound in any profile (Location.type binds v3-RoleCode).'),
    'http://terminology.hl7.org/CodeSystem/v3-ActCode': (LOGIC, 'Encounter.class (IMP, AMB, EMER, ...) and other ActCode codes, declared in USCoreCommon, CQMUSQualityCoreCommon and CQMConcepts.'),
    'http://terminology.hl7.org/CodeSystem/v3-RoleCode': (LOGIC, 'Location.type and relationship codes; declared in FHIRCommon and CQMConcepts.'),
    'http://hl7.org/fhir/us/carin-bb/CodeSystem/C4BBInstitutionalClaimSubType': (LOGIC, 'Declared in ClaimCommon; not bound in any USQC profile (the USQC Claim profile is not CARIN BB).'),
    'http://hl7.org/fhir/us/carin-bb/CodeSystem/C4BBSupportingInfoType': (LOGIC, 'Declared in ClaimCommon; not bound in any USQC profile.'),
    'http://terminology.hl7.org/CodeSystem/PMIXTransmissionFormRxOriginCodeType': (NO, 'Declared in USCoreCommon for the PDMP extension; not bound in USQC.'),
}


def classify(s, v):
    if s in OVERRIDE:
        return OVERRIDE[s]
    if v['vsac_n']:
        return VS, f"Used by {v['vsac_n']} measure value sets in this guide."
    if v['decl']:
        if v['code_only']:
            return LOGIC, f"Declared in {', '.join(v['decl'])}; the bound elements are code-typed, so logic compares strings."
        return LOGIC, f"Declared in {', '.join(v['decl'])}."
    if not v['bound']:
        return NO, ''
    if v['code_only']:
        return NO_CODE, 'Bound only on code-typed elements (status, use, intent, ...).'
    if not v['cc_strong_paths']:
        return NO, 'Example bindings or datatype infrastructure only.'
    return NO, 'Bound, but not on elements measures are likely to filter on.'


# VSAC production TerminologyCapabilities: the code systems VSAC supports, and their default versions
VSAC_CAPS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data',
                         'VSAC-production-terminology-capabilities.json')
vsac_caps = {}
for c in json.load(open(VSAC_CAPS, encoding='utf-8')).get('codeSystem', []):
    nm = [x['valueString'] for x in c.get('extension', []) if x['url'].endswith('code-system-name')]
    vsac_caps[c['uri']] = (nm[0] if nm else '', ', '.join(v['code'] for v in c.get('version', []) if v.get('isDefault')))


def in_vsac(system):
    """'yes', 'scheme' (only with the other of http/https), or 'no', with the VSAC name and default version."""
    if system in vsac_caps:
        return ('yes',) + vsac_caps[system]
    for other in (system.replace('https://', 'http://', 1), system.replace('http://', 'https://', 1)):
        if other != system and other in vsac_caps:
            return ('scheme',) + vsac_caps[other] + (other,)
    return ('no', '', '')


rows = []
for s, v in e.items():
    cat, why = classify(s, v)
    version = ', '.join(v['vsac_versions'][-2:]) if v['vsac_versions'] else (v['vs_versions'] or v['cs_version'])
    src = 'VSAC (measure value sets)' if v['vsac_versions'] else v['cs_pkg']
    rows.append(dict(category=cat, system=s, title=v['title'], version=version, version_source=src,
                     strengths=';'.join(v['strengths']), n_profiles=v['n_profiles'],
                     measure_valuesets=v['vsac_n'], cql_declared_in=', '.join(v['decl']),
                     key_paths=' ; '.join(v['cc_strong_paths'] or v['sample_paths'])[:300], rationale=why,
                     code_only=bool(v['code_only']), in_vsac='|'.join(in_vsac(s.split('|')[0]))))
rows.sort(key=lambda r: (r['category'], r['system']))
with open(os.path.join(BUILD, 'codesystem-availability.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
import collections
print(collections.Counter(r['category'] for r in rows))
for r in rows:
    if r['category'][0] in '123':
        print(f"{r['category'][:2]} {r['version'][:42]:42} {r['system']}")
