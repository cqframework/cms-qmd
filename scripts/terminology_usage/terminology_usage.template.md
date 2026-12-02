This topic lists the code systems referenced by the terminology bindings in the [US Quality Core](https://fhir.org/guides/onc/us-quality-core/0.5.0/en/) profiles, and suggests which of them need to be available for authoring value sets and for measure logic. It is intended to inform decisions about which code systems value set authoring environments such as the [Value Set Authority Center (VSAC)](https://vsac.nlm.nih.gov/) and measure terminology services need to support.

The analysis is informative. It does not set requirements on measure developers, terminology services, or submitting systems.

### Method

The analysis covered every profile and extension in US Quality Core 0.5.0 (65 structure definitions), and traced each one's bindings back through its parents to base FHIR R4:

* Each profile's own bindings, and those of the [US Core 6.1.0](http://hl7.org/fhir/us/core/STU6.1/) profile it derives from and the base FHIR R4 resource, including the max and min value set and additional binding extensions.
* The bindings of the extensions each profile uses, and of the complex datatypes its elements use (for example, `Dosage`, `Timing`, `Quantity`, `Identifier`, and `Address`), followed recursively.
* Each bound value set was resolved, including the value sets it includes, to the code systems it draws on. Value sets were resolved from the packages US Quality Core depends on, with [HL7 Terminology (THO)](https://terminology.hl7.org/) 7.1.0 ahead of the THO version US Core 6.1.0 depends on.

This produced 6,084 bindings, drawing on 208 code systems. Each code system was then compared with two kinds of evidence of use in this guide:

* **Measure value sets:** the code systems in the 1,533 VSAC value sets used by the measures in this guide, and the code system versions those value sets were expanded with.
* **Measure logic:** the `codesystem` declarations in the shared libraries (see the [Shared Library Reference](reference.html)).

Adding the code systems that appear only in that evidence gives 214 in all. Each was then placed in one of the categories below, following the guidance in [Use of terminologies](pattern_fhir.html#use-of-terminologies):

* Elements bound to value sets are tested with the `in` operator, so the code systems those value sets draw on need to be available where value sets are authored and expanded.
* Direct-reference codes are compared with the equivalent operator (`~`). They need the code system to be declared in the library, but not to be available as value set content. A direct-reference code cannot currently be the terminology target in the retrieve of a negation profile, so those cases use a single-code value set (see [Communication](pattern_communication.html)), which brings that code system into the first category.
* Elements of type `code` with a required binding (statuses, intents, uses) are compared with the equal operator (`=`) as strings, and need no terminology support at all.

The categories for code systems without direct evidence of use are a judgement, made from the elements they are bound to and from the patterns in this guide. The Notes column gives the reason in each case.

**Versions.** For code systems used by the measure value sets, the version is the most recent (or two most recent) versions those value sets were expanded with. For the others, it is the version pinned by the bound value set where there is one, and otherwise the version of the code system resource in the FHIR or THO package. It is left blank for external code systems that THO only describes, since the THO resource version is not the version of the code system itself.

**In VSAC.** For the code systems that may be needed, the In VSAC column shows whether VSAC supports the code system, according to the VSAC production `TerminologyCapabilities` statement of 20 November 2026, and if so gives the VSAC name and default version. Code systems were matched by URL. Where VSAC has the code system only under the other of `http` and `https`, the column says so. VSAC's default versions are generally newer than the versions the measure value sets were last expanded with.

### Summary

| Category | Code systems | Needed for |
|----|----|----|
| [Value sets: required](#value-sets-required) | 14 | Authoring and expanding measure value sets |
| [Value sets: possible](#value-sets-possible) | 5 | Value sets for particular measures or patterns |
| [Logic only](#logic-only) | 37 | Direct-reference codes in measure logic, and unit handling |
| [Not needed: code-typed elements](#not-needed-code-typed-elements) | 56 | Nothing; compared as strings |
| [Not needed](#not-needed) | 102 | Nothing in measure logic |
{: .grid}

### Findings

**Code systems that may be needed but are not in VSAC.** All of the code systems the measure value sets use are in VSAC. The following code systems that may be needed are not:

* NUBC patient discharge status. VSAC has HL7 v2 table 0112 (DischargeDisposition), which is a different code system. See the discharge disposition finding below.
* THO admit source. VSAC has HL7 v2 table 0023 (AdmitSource_HL7), which is a different code system.
* DICOM, needed only for imaging measures.
* Among the code systems used for direct-reference codes on `CodeableConcept` elements: THO condition category (`problem-list-item`, `encounter-diagnosis`; VSAC has only the US Core condition category code system, with `health-concern`), the US Core category code system, communication category, claim type, medication administration category, participant type, HL7 v2 table 0074 (diagnostic service section), and the two CARIN Blue Button code systems declared in ClaimCommon. These are only needed in VSAC where a direct-reference code cannot be used and a single-code value set is needed instead, as in the retrieve of a negation profile.

The other code systems not in VSAC are bound only to elements of type `code`, which need no terminology support.

**HCPCS is bound with two different URLs.** US Core 6.1.0 binds procedure codes (through the US Core Procedure Codes value set) to HCPCS Level II as `https://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets`, but VSAC, the measure value sets, and the THO 7.x naming system use `http://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets`. Data that uses the URL from the US Core binding will not match codes in the measure value sets unless the engine or terminology service treats the two URLs as the same code system.

**HSLOC is used by measures but not bound in any profile.** The CDC/NHSN Healthcare Service Location codes are used by measure value sets and declared in CQMConcepts, but `Location.type` is bound to the HL7 ServiceDeliveryLocationRoleType value set (v3-RoleCode), so nothing in the profiles signals that HSLOC codes are expected.

**Claims code systems are not bound.** The code systems claims-based measures rely on are not bound in the US Quality Core profiles: CMS Place of Service codes, NUBC point of origin and type of bill codes, and the CARIN Blue Button code systems declared in ClaimCommon (the US Quality Core Claim profile does not derive from CARIN Blue Button). The place of service binding is the THO example value set only. See [Claim](pattern_claim.html) and [Billing-related Elements](pattern_billingrelated.html).

**Discharge disposition.** US Core binds `Encounter.hospitalization.dischargeDisposition` (preferred, must support) to NUBC patient discharge status codes, while measure value sets for discharge disposition use SNOMED CT. NUBC codes are licensed and are not currently in VSAC, so value sets for discharge status built on NUBC codes would need them to be made available. See [Discharge disposition](pattern_claim.html#discharge-disposition).

**Three value sets could not be resolved** to a code system: the RadLex playbook (`ImagingStudy.procedureCode`), the DICOM SOP class table (`ImagingStudy.series.instance.sopClass`), and BCP 13 MIME types (attachment content types). None of these is expected to matter for measure logic.

### Value sets: required

Code systems used by the measure value sets in this guide, along with HCPCS under the URL US Core binds. These need to be available for value set authoring and expansion.

{{VS}}

### Value sets: possible

Code systems bound to elements that some measures may need to filter on with a value set, but that no measure value set in this guide uses yet.

{{VSP}}

### Logic only

Code systems used for direct-reference codes, mostly for status, category, and type elements typed as `CodeableConcept`. Measure logic needs them declared in a library, as the shared libraries listed do, but does not need them available for value set authoring. Some of these systems are declared for codes compared with code-typed elements (for example, the medication status and intent code systems); those comparisons work on the code alone.

{{LOGIC}}

UCUM is also needed, but by the CQL engine rather than by measure authors: `Quantity` values are compared and converted using UCUM units.

{{UNITS}}

### Not needed: code-typed elements

Code systems bound only to elements of type `code` (statuses, uses, intents, and similar). Logic compares these as strings with the equal operator, so they need no terminology support.

{{CODE}}

### Not needed

Code systems bound only with example bindings, bound only to datatype infrastructure (addresses, contact points, timing, languages, currencies), or bound to elements measures are unlikely to test, and legacy code systems (ICD-9-CM).

{{NO}}
