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

| Code system | URL | Version | In VSAC | Measure value sets | Declared in | Notes |
|----|----|----|----|----|----|----|
| CDC Race and Ethnicity | `urn:oid:2.16.840.1.113883.6.238` | 1.2 | Yes (CDCREC 1.4) | 2 | USCoreCommon | Bound on `Patient.extension[USCoreEthnicityExtension].extension.value[x]`, `Patient.extension[USCoreRaceExtension].extension.value[x]`. |
| CDC/NHSN Healthcare Service Location (HSLOC) | `https://www.cdc.gov/nhsn/cdaportal/terminology/codesystem/hsloc.html` | 2022 | Yes (HSLOC 2022) | 7 | CQMConcepts | CDC/NHSN location codes; used by measure value sets and CQMConcepts, but not bound in any profile (Location.type binds v3-RoleCode). |
| CDT | `http://www.ada.org/cdt` | 2023 | Yes (CDT 2025) | 7 |  | Bound on `Procedure.code`, `ServiceRequest.code`. |
| CMS Present on Admission Indicators | `https://www.cms.gov/Medicare/Medicare-Fee-for-Service-Payment/HospitalAcqCond/Coding` | 2021 | Yes (PresentOnAdmission 07/14/2020) | 4 | ClaimCommon | Bound on `Claim.diagnosis.onAdmission`, `Encounter.diagnosis.extension[USQualityCoreDiagnosisPresentOnAdmission].value[x]`, `Extension.value[x]`. |
| CPT | `http://www.ama-assn.org/go/cpt` | 2025 | Yes (CPT 2026) | 179 |  | Bound on `Encounter.type`, `Procedure.code`, `ServiceRequest.code`. |
| HCPCS Level II (http) | `http://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets` | 2025, 2026 | Yes (HCPCS 2026) | 69 |  | Not bound in any profile. |
| HCPCS Level II (https) | `https://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets` |  | As `http://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets` only |  |  | HCPCS Level II as bound by US Core 6.1.0 (https). VSAC and THO 7.x use http://; see URL note. |
| ICD-10-PCS | `http://www.cms.gov/Medicare/Coding/ICD10` | 2025 | Yes (ICD10PCS 2027) | 95 |  | Bound on `Procedure.code`, `ServiceRequest.code`. |
| International Classification of Diseases, 10th Revision, Clinical Modification (ICD-10-CM) | `http://hl7.org/fhir/sid/icd-10-cm` | 2025, 2026 | Yes (ICD10CM 2027) | 466 | FHIRCommon | Bound on `Condition.code`, `MedicationRequest.reasonCode`, `ServiceRequest.reasonCode`. |
| Logical Observation Identifiers, Names and Codes (LOINC) | `http://loinc.org` | 2.80, 2.82 | Yes (LOINC 2.83) | 109 | CQMConcepts, FHIRCommon, USCoreElements | Bound on elements including `DiagnosticReport.category`, `DiagnosticReport.code`, `Goal.description`. |
| RxNorm | `http://www.nlm.nih.gov/research/umls/rxnorm` | 01062025, 08042025 | Yes (RXNORM 11022026) | 154 |  | Bound on elements including `AllergyIntolerance.code`, `Medication.code`, `MedicationAdministration.medication[x]`. |
| SNOMED CT (US Edition) | `http://snomed.info/sct` | 20250301, 20260301 | Yes (SNOMEDCT 20260901) | 737 | CQMCumulativeMedicationDuration, FHIRCommon, SupplementalDataElements, USCoreCommon | Bound on elements including `AdverseEvent.event`, `AllergyIntolerance.code`, `AllergyIntolerance.reaction.manifestation`. |
| Source of Payment Typology (SOPT) | `https://nahdo.org/sopt` | 9.2 | Yes (SOPT 9.2) | 3 |  | Bound on `Coverage.type`. |
| Vaccine Administered Code Set (CVX) | `http://hl7.org/fhir/sid/cvx` | 20241216 | Yes (CVX 20260910) | 24 | USCoreCommon | Bound on `Immunization.vaccineCode`, `ImmunizationRecommendation.recommendation.vaccineCode`. |
{: .grid}

### Value sets: possible

Code systems bound to elements that some measures may need to filter on with a value set, but that no measure value set in this guide uses yet.

| Code system | URL | Version | In VSAC | Measure value sets | Declared in | Notes |
|----|----|----|----|----|----|----|
| ActReason | `http://terminology.hl7.org/CodeSystem/v3-ActReason` | 4.0.0 | Yes (ActReason 3.0.0) |  |  | Immunization.statusReason (must-support). Negation reasons are normally SNOMED value sets, but some systems send ActReason codes (e.g. IMMUNE, MEDPREC). |
| Admit source | `http://terminology.hl7.org/CodeSystem/admit-source` | 1.0.1 | **No** |  |  | Encounter.hospitalization.admitSource; transfer-in exclusions. US systems tend to use NUBC point-of-origin codes, which are not bound. |
| DICOM Controlled Terminology Definitions | `http://dicom.nema.org/resources/ontology/DCM` |  | **No** |  |  | ImagingStudy modality; only for imaging measures. |
| NUBC Patient Discharge Status | `http://www.nubc.org/patient-discharge` |  | **No** |  |  | Discharge disposition as US systems record it (US Core preferred, must-support). Needed if discharge status logic moves off SNOMED value sets; NUBC codes are licensed (AHA), so VSAC availability needs confirming. |
| NUCC Health Care Provider Taxonomy | `http://nucc.org/provider-taxonomy` | 22.1 | Yes (HealthCareProviderTaxonomy 26.0) |  |  | PractitionerRole.specialty (US Core extensible, must-support); needed for provider-type attribution or eligibility. |
{: .grid}

### Logic only

Code systems used for direct-reference codes, mostly for status, category, and type elements typed as `CodeableConcept`. Measure logic needs them declared in a library, as the shared libraries listed do, but does not need them available for value set authoring. Some of these systems are declared for codes compared with code-typed elements (for example, the medication status and intent code systems); those comparisons work on the code alone.

| Code system | URL | Version | In VSAC | Measure value sets | Declared in | Notes |
|----|----|----|----|----|----|----|
| ActCode | `http://terminology.hl7.org/CodeSystem/v3-ActCode` | 10.0.0 | Yes (ActCode 9.0.0) |  | CQMConcepts, CQMUSQualityCoreCommon, USCoreCommon | Encounter.class (IMP, AMB, EMER, ...) and other ActCode codes, declared in USCoreCommon, CQMUSQualityCoreCommon and CQMConcepts. |
| AllergyIntolerance Clinical Status Codes | `http://terminology.hl7.org/CodeSystem/allergyintolerance-clinical` | 1.0.1 | Yes (AllergyIntoleranceClinicalStatusCodes 1.0.0) |  | FHIRCommon | Bound on `AllergyIntolerance.clinicalStatus`. |
| AllergyIntolerance Verification Status | `http://terminology.hl7.org/CodeSystem/allergyintolerance-verification` | 1.0.1 | Yes (AllergyIntoleranceVerificationStatus 1.0.0) |  | FHIRCommon | Bound on `AllergyIntolerance.verificationStatus`. |
| C4BB Institutional Claim SubType | `http://hl7.org/fhir/us/carin-bb/CodeSystem/C4BBInstitutionalClaimSubType` |  | **No** |  | ClaimCommon | Not bound in any profile. |
| C4BB Supporting Info Type | `http://hl7.org/fhir/us/carin-bb/CodeSystem/C4BBSupportingInfoType` |  | **No** |  | ClaimCommon | Not bound in any profile. |
| Claim Type Codes | `http://terminology.hl7.org/CodeSystem/claim-type` | 1.0.1 | **No** |  | ClaimCommon | Bound on `Claim.type`, `ClaimResponse.type`. |
| CommunicationCategory | `http://terminology.hl7.org/CodeSystem/communication-category` | 1.0.1 | **No** |  | USCoreCommon | Bound on `CommunicationRequest.category`. |
| Condition Category Codes | `http://terminology.hl7.org/CodeSystem/condition-category` | 2.0.0 | **No** |  | FHIRCommon | Bound on `Condition.category`. |
| Condition Clinical Status Codes | `http://terminology.hl7.org/CodeSystem/condition-clinical` | 3.0.0 | Yes (ConditionClinicalStatusCodes 3.0.0) |  | FHIRCommon, USCoreElements | Bound on `Condition.clinicalStatus`. |
| ConditionVerificationStatus | `http://terminology.hl7.org/CodeSystem/condition-ver-status` | 2.0.1 | Yes (ConditionVerificationStatus 2.0.0) |  | FHIRCommon, USCoreElements | Bound on `Condition.verificationStatus`. |
| DataAbsentReason | `http://terminology.hl7.org/CodeSystem/data-absent-reason` | 0.1.0 | Yes (DataAbsentReason 0.1.0) |  | USCoreCommon | Bound on `Observation.component.dataAbsentReason`, `Observation.dataAbsentReason`. |
| Diagnosis Role | `http://terminology.hl7.org/CodeSystem/diagnosis-role` | 1.1.1 | Yes (DiagnosisRole 1.1.0) |  | ClaimCommon, FHIRCommon | Bound on `Encounter.diagnosis.use`. |
| diagnosticServiceSectionId | `http://terminology.hl7.org/CodeSystem/v2-0074` | 3.0.0 | **No** |  |  | DiagnosticReport.category (LAB, RAD, ...). |
| EventTiming | `http://hl7.org/fhir/event-timing` | 4.0.1 | Yes (EventTiming 5.0.0) |  | CQMCumulativeMedicationDuration | Bound on elements including `CarePlan.activity.detail.scheduled[x].repeat.when`, `DeviceRequest.occurrence[x].repeat.when`, `DeviceUseStatement.timing[x].repeat.when`. The bound elements are code-typed, so logic compares strings. |
| Example Diagnosis Type Codes | `http://terminology.hl7.org/CodeSystem/ex-diagnosistype` | 1.0.1 | Yes (ExampleDiagnosisTypeCodes 1.0.0) |  | ClaimCommon | Bound on `Claim.diagnosis.type`. |
| Example Procedure Type Codes | `http://terminology.hl7.org/CodeSystem/ex-procedure-type` | 1.0.1 | Yes (ExampleProcedureTypeCodes 1.0.0) |  | ClaimCommon | Bound on `Claim.procedure.type`. |
| ExplanationOfBenefitStatus | `http://hl7.org/fhir/explanationofbenefit-status` |  | **No** |  | ClaimCommon | Not bound in any profile. |
| Financial Resource Status Codes | `http://hl7.org/fhir/fm-status` | 4.0.1 | No (not needed: code-typed) |  | ClaimCommon | Bound on `Claim.status`, `ClaimResponse.status`, `Coverage.status`. The bound elements are code-typed, so logic compares strings. |
| GTSAbbreviation | `http://terminology.hl7.org/CodeSystem/v3-GTSAbbreviation` | 4.0.0 | **No** |  | CQMCumulativeMedicationDuration | Bound on `MedicationRequest.dosageInstruction.timing.code`. |
| identifierType | `http://terminology.hl7.org/CodeSystem/v2-0203` | 5.0.0 | Yes (IdentifierType 5.0.0) |  | USCoreCommon, USCoreElements | Bound on elements including `Coverage.identifier.type`, `Encounter.identifier.type`, `Organization.identifier.type`. |
| Medication administration  category  codes | `http://terminology.hl7.org/CodeSystem/medication-admin-category` | 4.0.1 | **No** |  | MedicationCommon | Bound on `MedicationAdministration.category`. |
| Medication administration  status  codes | `http://terminology.hl7.org/CodeSystem/medication-admin-status` | 4.0.1 | No (not needed: code-typed) |  | MedicationCommon | Bound on `ImmunizationEvaluation.status`, `MedicationAdministration.status`. The bound elements are code-typed, so logic compares strings. |
| Medication dispense  status  codes | `http://terminology.hl7.org/CodeSystem/medicationdispense-status` | 4.0.1 | No (not needed: code-typed) |  | MedicationCommon | Bound on `MedicationDispense.status`. The bound elements are code-typed, so logic compares strings. |
| Medication request  intent | `http://hl7.org/fhir/CodeSystem/medicationrequest-intent` | 4.0.1 | No (not needed: code-typed) |  | MedicationCommon | Bound on `MedicationRequest.intent`. The bound elements are code-typed, so logic compares strings. |
| Medicationrequest  status | `http://hl7.org/fhir/CodeSystem/medicationrequest-status` | 4.0.1 | No (not needed: code-typed) |  | MedicationCommon | Bound on `MedicationRequest.status`. The bound elements are code-typed, so logic compares strings. |
| MedicationRequest Category Codes | `http://terminology.hl7.org/CodeSystem/medicationrequest-category` | 2.0.0 | Yes (MedicationRequestCategoryCodes 1.0.0) |  | FHIRCommon, MedicationCommon | Bound on `MedicationRequest.category`. |
| NullFlavor | `http://terminology.hl7.org/CodeSystem/v3-NullFlavor` | 2023-02-01 | Yes (NullFlavor 2023-02-01) |  |  | UNK, ASKU and similar in race, ethnicity and other extensions. |
| Observation Category Codes | `http://terminology.hl7.org/CodeSystem/observation-category` | 2.0.0 | Yes (ObservationCategoryCodes 1.0.0) |  | FHIRCommon | Bound on `Observation.category`. |
| ObservationInterpretation | `http://terminology.hl7.org/CodeSystem/v3-ObservationInterpretation` | 4.0.0 | Yes (ObservationInterpretation 2023-02-01) |  | USCoreCommon | Bound on `Observation.component.interpretation`, `Observation.interpretation`. |
| ObservationStatus | `http://hl7.org/fhir/observation-status` | 4.0.1 | No (not needed: code-typed) |  | FHIRCommon | Bound on `Observation.status`. The bound elements are code-typed, so logic compares strings. |
| Participant type | `http://terminology.hl7.org/CodeSystem/participant-type` | 1.0.1 | **No** |  |  | Encounter.participant.type; attribution logic. |
| ParticipationType | `http://terminology.hl7.org/CodeSystem/v3-ParticipationType` | 6.0.0 | Yes (ParticipationType 2023-02-01) |  |  | Encounter.participant.type (attender, primary performer); attribution logic. |
| RequestIntent | `http://hl7.org/fhir/request-intent` | 4.0.1 | No (not needed: code-typed) |  | FHIRCommon | Bound on elements including `CarePlan.intent`, `DeviceRequest.intent`, `NutritionOrder.intent`. The bound elements are code-typed, so logic compares strings. |
| RoleCode | `http://terminology.hl7.org/CodeSystem/v3-RoleCode` | 4.0.0 | Yes (RoleCode 2023-02-01) |  | CQMConcepts, FHIRCommon | Location.type and relationship codes; declared in FHIRCommon and CQMConcepts. |
| Task Codes | `http://hl7.org/fhir/CodeSystem/task-code` | 3.6.0 | Yes (TaskCode 4.0.1) |  | CQMUSQualityCoreCommon, FHIRCommon | Bound on `Task.code`. |
| TimingEvent | `http://terminology.hl7.org/CodeSystem/v3-TimingEvent` | 4.0.0 | Yes (TimingEvent 3.0.0) |  | CQMCumulativeMedicationDuration | Bound on elements including `CarePlan.activity.detail.scheduled[x].repeat.when`, `DeviceRequest.occurrence[x].repeat.when`, `DeviceUseStatement.timing[x].repeat.when`. The bound elements are code-typed, so logic compares strings. |
| US Core Category | `http://hl7.org/fhir/us/core/CodeSystem/us-core-category` | 6.1.0 | **No** |  |  | US Core category (sdoh, functional-status, disability-status, cognitive-status) on Observation, Condition and ServiceRequest. |
| US Core Condition Category Extension Codes | `http://hl7.org/fhir/us/core/CodeSystem/condition-category` | 6.1.0 | Yes (USCoreConditionCategoryExtensionCodes 6.1.0) |  | USCoreCommon | Bound on `Condition.category`. |
| Use | `http://hl7.org/fhir/claim-use` | 4.0.1 | No (not needed: code-typed) |  | ClaimCommon | Bound on `Claim.use`, `ClaimResponse.use`. The bound elements are code-typed, so logic compares strings. |
{: .grid}

UCUM is also needed, but by the CQL engine rather than by measure authors: `Quantity` values are compared and converted using UCUM units.

| Code system | URL | Version | In VSAC | Measure value sets | Declared in | Notes |
|----|----|----|----|----|----|----|
| Unified Code for Units of Measure (UCUM) | `http://unitsofmeasure.org` |  | Yes (UCUM 1.5) |  |  | Units on Quantity values; needed by the engine for unit conversion and comparison, not for value sets. |
{: .grid}

### Not needed: code-typed elements

Code systems bound only to elements of type `code` (statuses, uses, intents, and similar). Logic compares these as strings with the equal operator, so they need no terminology support.

| Code system | URL | Version | Bound on (examples) |
|----|----|----|----|
| AbstractType | `http://hl7.org/fhir/abstract-types` | 4.0.1 | `Extension.value[x].data.type`, `Extension.value[x].type`, `Task.input.value[x].data.type` |
| AddressType | `http://hl7.org/fhir/address-type` | 4.0.1 | `Claim.accident.location[x].type`, `Claim.item.location[x].type`, `ClaimResponse.addItem.location[x].type` |
| AddressUse | `http://hl7.org/fhir/address-use` | 4.0.1 | `Claim.accident.location[x].use`, `Claim.item.location[x].use`, `ClaimResponse.addItem.location[x].use` |
| AdministrativeGender | `http://terminology.hl7.org/CodeSystem/v3-AdministrativeGender` | 2023-02-01 | `Patient.extension[USCoreBirthSexExtension].value[x]` |
| AdverseEventActuality | `http://hl7.org/fhir/adverse-event-actuality` | 4.0.1 | `AdverseEvent.actuality` |
| AllergyIntoleranceCategory | `http://hl7.org/fhir/allergy-intolerance-category` | 4.0.1 | `AllergyIntolerance.category` |
| AllergyIntoleranceCriticality | `http://hl7.org/fhir/allergy-intolerance-criticality` | 4.0.1 | `AllergyIntolerance.criticality` |
| AllergyIntoleranceSeverity | `http://hl7.org/fhir/reaction-event-severity` | 4.0.1 | `AllergyIntolerance.reaction.severity` |
| AllergyIntoleranceType | `http://hl7.org/fhir/allergy-intolerance-type` | 4.0.1 | `AllergyIntolerance.type` |
| Appropriateness Score | `http://terminology.hl7.org/CodeSystem/appropriateness-score` | 2.0.0 | `Extension.value[x]` |
| CarePlanActivityStatus | `http://hl7.org/fhir/care-plan-activity-status` | 4.0.1 | `CarePlan.activity.detail.status` |
| CareTeamStatus | `http://hl7.org/fhir/care-team-status` | 4.0.1 | `CareTeam.status` |
| Claim Processing Codes | `http://hl7.org/fhir/remittance-outcome` | 4.0.1 | `ClaimResponse.outcome` |
| ContactPointSystem | `http://hl7.org/fhir/contact-point-system` | 4.0.1 | `CareTeam.telecom.system`, `Device.contact.system`, `Extension.value[x].contact.telecom.system` |
| ContactPointUse | `http://hl7.org/fhir/contact-point-use` | 4.0.1 | `CareTeam.telecom.use`, `Device.contact.use`, `Extension.value[x].contact.telecom.use` |
| ContributorType | `http://hl7.org/fhir/contributor-type` | 4.0.1 | `Extension.value[x].type`, `Task.input.value[x].type`, `Task.output.value[x].type` |
| DataType | `http://hl7.org/fhir/data-types` | 4.0.1 | `Extension.value[x].data.type`, `Extension.value[x].type`, `Task.input.value[x].data.type` |
| DaysOfWeek | `http://hl7.org/fhir/days-of-week` | 4.0.1 | `CarePlan.activity.detail.scheduled[x].repeat.dayOfWeek`, `DeviceRequest.occurrence[x].repeat.dayOfWeek`, `DeviceUseStatement.timing[x].repeat.dayOfWeek` |
| DeviceNameType | `http://hl7.org/fhir/device-nametype` | 4.0.1 | `Device.deviceName.type` |
| DeviceUseStatementStatus | `http://hl7.org/fhir/device-statement-status` | 4.0.1 | `DeviceUseStatement.status` |
| DiagnosticReportStatus | `http://hl7.org/fhir/diagnostic-report-status` | 4.0.1 | `DiagnosticReport.status` |
| EncounterLocationStatus | `http://hl7.org/fhir/encounter-location-status` | 4.0.1 | `Encounter.location.status` |
| EncounterStatus | `http://hl7.org/fhir/encounter-status` | 4.0.1 | `Encounter.status`, `Encounter.statusHistory.status` |
| EventStatus | `http://hl7.org/fhir/event-status` | 4.0.1 | `Communication.status`, `Immunization.status`, `Procedure.status` |
| ExpressionLanguage | `http://hl7.org/fhir/expression-language` | 4.0.1 | `Extension.value[x].condition.language`, `Extension.value[x].language`, `Task.input.value[x].condition.language` |
| FamilyHistoryStatus | `http://hl7.org/fhir/history-status` | 4.0.1 | `FamilyMemberHistory.status` |
| FHIRDeviceStatus | `http://hl7.org/fhir/device-status` | 4.0.1 | `Device.status` |
| FHIRSubstanceStatus | `http://hl7.org/fhir/substance-status` | 4.0.1 | `Substance.status` |
| FlagStatus | `http://hl7.org/fhir/flag-status` | 4.0.1 | `Flag.status` |
| GoalLifecycleStatus | `http://hl7.org/fhir/goal-status` | 4.0.1 | `Goal.lifecycleStatus` |
| IdentifierUse | `http://hl7.org/fhir/identifier-use` | 4.0.1 | `AdverseEvent.identifier.use`, `AllergyIntolerance.identifier.use`, `BodyStructure.identifier.use` |
| ImagingStudyStatus | `http://hl7.org/fhir/imagingstudy-status` | 4.0.1 | `ImagingStudy.status` |
| ISO 4217 currency codes | `urn:iso:std:iso:4217` |  | `Claim.item.detail.net.currency`, `Claim.item.detail.subDetail.net.currency`, `Claim.item.detail.subDetail.unitPrice.currency` |
| LinkType | `http://hl7.org/fhir/link-type` | 4.0.1 | `Patient.link.type` |
| LocationMode | `http://hl7.org/fhir/location-mode` | 4.0.1 | `Location.mode` |
| LocationStatus | `http://hl7.org/fhir/location-status` | 4.0.1 | `Location.status` |
| Medication  status  codes | `http://hl7.org/fhir/CodeSystem/medication-statement-status` | 4.0.1 | `MedicationStatement.status` |
| Medication  status  codes | `http://hl7.org/fhir/CodeSystem/medication-status` | 4.0.1 | `Medication.status` |
| MIME types (BCP 13) | `urn:ietf:bcp:13` |  | `BodyStructure.image.contentType`, `Claim.supportingInfo.value[x].contentType`, `ClaimResponse.form.contentType` |
| NameUse | `http://hl7.org/fhir/name-use` | 4.0.1 | `Extension.value[x].use`, `Organization.contact.name.use`, `Patient.contact.name.use` |
| NarrativeStatus | `http://hl7.org/fhir/narrative-status` | 4.0.1 | `CarePlan.text.status` |
| NoteType | `http://hl7.org/fhir/note-type` | 4.0.1 | `ClaimResponse.processNote.type` |
| OperationParameterUse | `http://hl7.org/fhir/operation-parameter-use` | 4.0.1 | `Extension.value[x].use`, `Task.input.value[x].use`, `Task.output.value[x].use` |
| QuantityComparator | `http://hl7.org/fhir/quantity-comparator` | 4.0.1 | `AllergyIntolerance.extension[AIResolutionAge].value[x].comparator`, `AllergyIntolerance.onset[x].comparator`, `AllergyIntolerance.onset[x].high.comparator` |
| QuestionnaireResponseStatus | `http://hl7.org/fhir/questionnaire-answers-status` | 4.0.1 | `QuestionnaireResponse.status` |
| RelatedArtifactType | `http://hl7.org/fhir/related-artifact-type` | 4.0.1 | `Extension.value[x].type`, `Task.input.value[x].type`, `Task.output.value[x].type` |
| RequestPriority | `http://hl7.org/fhir/request-priority` | 4.0.1 | `Communication.priority`, `CommunicationRequest.priority`, `DeviceRequest.priority` |
| RequestStatus | `http://hl7.org/fhir/request-status` | 4.0.1 | `CarePlan.status`, `CommunicationRequest.status`, `DeviceRequest.status` |
| SortDirection | `http://hl7.org/fhir/sort-direction` | 4.0.1 | `Extension.value[x].data.sort.direction`, `Extension.value[x].sort.direction`, `Task.input.value[x].data.sort.direction` |
| TaskIntent | `http://hl7.org/fhir/task-intent` | 4.0.1 | `Task.intent` |
| TaskStatus | `http://hl7.org/fhir/task-status` | 4.0.1 | `Task.status` |
| TriggerType | `http://hl7.org/fhir/trigger-type` | 4.0.1 | `Extension.value[x].type`, `Task.input.value[x].type`, `Task.output.value[x].type` |
| UDIEntryType | `http://hl7.org/fhir/udi-entry-type` | 4.0.1 | `Device.udiCarrier.entryType` |
| USPS state codes | `https://www.usps.com/` |  | `Location.address.state`, `Organization.address.state`, `Patient.address.state` |
{: .grid}

### Not needed

Code systems bound only with example bindings, bound only to datatype infrastructure (addresses, contact points, timing, languages, currencies), or bound to elements measures are unlikely to test, and legacy code systems (ICD-9-CM).

| Code system | URL | Version | Bound on (examples) |
|----|----|----|----|
| ActPriority | `http://terminology.hl7.org/CodeSystem/v3-ActPriority` | 4.0.0 | `Encounter.priority` |
| ActSite | `http://terminology.hl7.org/CodeSystem/v3-ActSite` | 4.0.0 | `Immunization.site` |
| Adjudication Error Codes | `http://terminology.hl7.org/CodeSystem/adjudication-error` | 1.0.1 | `ClaimResponse.error.code` |
| Adjudication Reason Codes | `http://terminology.hl7.org/CodeSystem/adjudication-reason` | 1.0.1 | `ClaimResponse.item.adjudication.reason` |
| Adjudication Value Codes | `http://terminology.hl7.org/CodeSystem/adjudication` | 1.0.1 | `ClaimResponse.item.adjudication.category`, `ClaimResponse.total.category` |
| AdministrativeGender | `http://hl7.org/fhir/administrative-gender` | 4.0.1 | `FamilyMemberHistory.sex` |
| AdverseEventCategory | `http://terminology.hl7.org/CodeSystem/adverse-event-category` | 2.0.0 | `AdverseEvent.category` |
| AdverseEventCausalityAssessment | `http://terminology.hl7.org/CodeSystem/adverse-event-causality-assess` | 1.0.1 | `AdverseEvent.suspectEntity.causality.assessment` |
| AdverseEventCausalityMethod | `http://terminology.hl7.org/CodeSystem/adverse-event-causality-method` | 2.0.0 | `AdverseEvent.suspectEntity.causality.method` |
| AdverseEventOutcome | `http://terminology.hl7.org/CodeSystem/adverse-event-outcome` | 4.0.1 | `AdverseEvent.outcome` |
| AdverseEventSeriousness | `http://terminology.hl7.org/CodeSystem/adverse-event-seriousness` | 1.0.1 | `AdverseEvent.seriousness` |
| AdverseEventSeverity | `http://terminology.hl7.org/CodeSystem/adverse-event-severity` | 2.0.0 | `AdverseEvent.severity` |
| Australian Medicines Terminology (example) | `urn:oid:1.2.36.1.2001.1005.17` |  | `Immunization.vaccineCode`, `ImmunizationRecommendation.recommendation.contraindicatedVaccineCode`, `ImmunizationRecommendation.recommendation.vaccineCode` |
| bedStatus | `http://terminology.hl7.org/CodeSystem/v2-0116` | 3.0.0 | `Location.operationalStatus` |
| Benefit Category Codes | `http://terminology.hl7.org/CodeSystem/ex-benefitcategory` | 1.0.1 | `Claim.item.category`, `Claim.item.detail.category`, `Claim.item.detail.subDetail.category` |
| Claim Care Team Role Codes | `http://terminology.hl7.org/CodeSystem/claimcareteamrole` | 1.0.1 | `Claim.careTeam.role` |
| Claim Information Category Codes | `http://terminology.hl7.org/CodeSystem/claiminformationcategory` | 1.0.1 | `Claim.supportingInfo.category` |
| CommunicationNotDoneReason | `http://terminology.hl7.org/CodeSystem/communication-not-done-reason` | 1.0.1 | `Communication.statusReason` |
| CommunicationTopic | `http://terminology.hl7.org/CodeSystem/communication-topic` | 1.0.1 | `Communication.topic` |
| Contact entity type | `http://terminology.hl7.org/CodeSystem/contactentity-type` | 2.0.0 | `Organization.contact.purpose` |
| contactRole2 | `http://terminology.hl7.org/CodeSystem/v2-0131` | 3.0.0 | `Patient.contact.relationship`, `RelatedPerson.relationship` |
| Coverage Class Codes | `http://terminology.hl7.org/CodeSystem/coverage-class` | 1.0.1 | `Coverage.class.type` |
| Coverage Copay Type Codes | `http://terminology.hl7.org/CodeSystem/coverage-copay-type` | 1.0.1 | `Coverage.costToBeneficiary.type` |
| Coverage SelfPay Codes | `http://terminology.hl7.org/CodeSystem/coverage-selfpay` | 1.0.1 | `Coverage.type` |
| Diet | `http://terminology.hl7.org/CodeSystem/diet` | 1.0.1 | `Encounter.hospitalization.dietPreference`, `NutritionOrder.foodPreferenceModifier` |
| Discharge disposition | `http://terminology.hl7.org/CodeSystem/discharge-disposition` | 1.0.1 | `Encounter.hospitalization.dischargeDisposition` |
| DoseAndRateType | `http://terminology.hl7.org/CodeSystem/dose-rate-type` | 2.0.0 | `Extension.value[x].doseAndRate.type`, `MedicationDispense.dosageInstruction.doseAndRate.type`, `MedicationRequest.dosageInstruction.doseAndRate.type` |
| Encounter type | `http://terminology.hl7.org/CodeSystem/encounter-type` | 1.0.1 | `Encounter.type` |
| EncounterSpecialCourtesy | `http://terminology.hl7.org/CodeSystem/v3-EncounterSpecialCourtesy` | 4.0.0 | `Encounter.hospitalization.specialCourtesy` |
| Enteral Formula Additive Type Code | `http://terminology.hl7.org/CodeSystem/entformula-additive` | 1.0.1 | `NutritionOrder.enteralFormula.additiveType` |
| Example Claim SubType Codes | `http://terminology.hl7.org/CodeSystem/ex-claimsubtype` | 1.0.1 | `Claim.subType`, `ClaimResponse.subType` |
| Example Coverage Financial Exception Codes | `http://terminology.hl7.org/CodeSystem/ex-coverage-financial-exception` | 1.0.1 | `Coverage.costToBeneficiary.exception.type` |
| Example Diagnosis on Admission Codes | `http://terminology.hl7.org/CodeSystem/ex-diagnosis-on-admission` | 1.0.1 | `Claim.diagnosis.onAdmission` |
| Example Diagnosis Related Group Codes | `http://terminology.hl7.org/CodeSystem/ex-diagnosisrelatedgroup` | 1.0.1 | `Claim.diagnosis.packageCode` |
| Example Payment Type Codes | `http://terminology.hl7.org/CodeSystem/ex-paymenttype` | 1.0.1 | `ClaimResponse.payment.type` |
| Example Program Reason Codes | `http://terminology.hl7.org/CodeSystem/ex-programcode` | 1.0.1 | `Claim.item.detail.programCode`, `Claim.item.detail.subDetail.programCode`, `Claim.item.programCode` |
| Example Provider Qualification Codes | `http://terminology.hl7.org/CodeSystem/ex-providerqualification` | 1.0.1 | `Claim.careTeam.qualification` |
| Example Related Claim Relationship Codes | `http://terminology.hl7.org/CodeSystem/ex-relatedclaimrelationship` | 1.0.1 | `Claim.related.relationship` |
| Example Revenue Center Codes | `http://terminology.hl7.org/CodeSystem/ex-revenue-center` | 1.0.1 | `Claim.item.detail.revenue`, `Claim.item.detail.subDetail.revenue`, `Claim.item.revenue` |
| Example Service Place Codes | `http://terminology.hl7.org/CodeSystem/ex-serviceplace` | 1.0.1 | `Claim.item.location[x]`, `ClaimResponse.addItem.location[x]` |
| Exception Codes | `http://terminology.hl7.org/CodeSystem/claim-exception` | 1.0.1 | `Claim.supportingInfo.code` |
| FamilyHistoryAbsentReason | `http://terminology.hl7.org/CodeSystem/history-absent-reason` | 1.0.1 | `FamilyMemberHistory.dataAbsentReason` |
| FHIRDeviceStatusReason | `http://terminology.hl7.org/CodeSystem/device-status-reason` | 2.0.0 | `Device.statusReason` |
| Flag Category | `http://terminology.hl7.org/CodeSystem/flag-category` | 1.0.1 | `Flag.category` |
| Form Codes | `http://terminology.hl7.org/CodeSystem/forms-codes` | 1.0.1 | `ClaimResponse.formCode` |
| Funds Reservation Codes | `http://terminology.hl7.org/CodeSystem/fundsreserve` | 1.0.1 | `Claim.fundsReserve`, `ClaimResponse.fundsReserve` |
| Goal achievement status | `http://terminology.hl7.org/CodeSystem/goal-achievement` | 1.0.1 | `Goal.achievementStatus` |
| Goal category | `http://terminology.hl7.org/CodeSystem/goal-category` | 2.0.0 | `Goal.category` |
| Goal priority | `http://terminology.hl7.org/CodeSystem/goal-priority` | 1.0.1 | `Goal.priority` |
| ICD-10 | `http://hl7.org/fhir/sid/icd-10` |  | `Claim.diagnosis.diagnosis[x]` |
| ICD-10 Procedure Codes | `http://hl7.org/fhir/sid/ex-icd-10-procedures` | 4.0.1 | `Claim.procedure.procedure[x]` |
| ICD-9-CM | `http://hl7.org/fhir/sid/icd-9-cm` |  | `Condition.code`, `MedicationRequest.reasonCode`, `ServiceRequest.reasonCode` |
| Immunization Evaluation Dose Status codes | `http://terminology.hl7.org/CodeSystem/immunization-evaluation-dose-status` | 1.0.1 | `ImmunizationEvaluation.doseStatus`, `ImmunizationEvaluation.doseStatusReason` |
| Immunization Evaluation Dose Status Reason codes | `http://terminology.hl7.org/CodeSystem/immunization-evaluation-dose-status-reason` | 1.0.1 | `ImmunizationEvaluation.doseStatusReason` |
| Immunization Funding Source | `http://terminology.hl7.org/CodeSystem/immunization-funding-source` | 1.0.1 | `Immunization.fundingSource` |
| Immunization Origin Codes | `http://terminology.hl7.org/CodeSystem/immunization-origin` | 1.0.1 | `Immunization.reportOrigin` |
| Immunization Program Eligibility | `http://terminology.hl7.org/CodeSystem/immunization-program-eligibility` | 1.0.1 | `Immunization.programEligibility` |
| Immunization Recommendation Status Codes | `http://terminology.hl7.org/CodeSystem/immunization-recommendation-status` | 2.0.0 | `ImmunizationRecommendation.recommendation.forecastStatus` |
| Immunization Subpotent Reason | `http://terminology.hl7.org/CodeSystem/immunization-subpotent-reason` | 1.0.1 | `Immunization.subpotentReason` |
| ISO 3166-1 Codes for the representation of names of countries and their subdivisions — Part 1: Country code | `urn:iso:std:iso:3166` |  | `Extension.value[x].value[x]`, `Task.input.value[x].value[x]`, `Task.output.value[x].value[x]` |
| Location type | `http://terminology.hl7.org/CodeSystem/location-physical-type` | 2.0.1 | `Encounter.location.physicalType`, `Location.physicalType` |
| MaritalStatus | `http://terminology.hl7.org/CodeSystem/v3-MaritalStatus` | 4.0.0 | `Patient.maritalStatus` |
| Medication dispense  category  codes | `http://terminology.hl7.org/fhir/CodeSystem/medicationdispense-category` | 4.0.1 | `MedicationDispense.category` |
| Medication dispense  status  reason  codes | `http://terminology.hl7.org/fhir/CodeSystem/medicationdispense-status-reason` | 4.0.1 | `MedicationDispense.statusReason[x]` |
| Medication usage category codes | `http://terminology.hl7.org/CodeSystem/medication-statement-category` | 4.0.1 | `MedicationStatement.category` |
| MedicationAdministration Performer Function Codes | `http://terminology.hl7.org/CodeSystem/med-admin-perform-function` | 1.0.1 | `MedicationAdministration.performer.function` |
| MedicationDispense Performer Function Codes | `http://terminology.hl7.org/CodeSystem/medicationdispense-performer-function` | 1.0.1 | `MedicationDispense.performer.function` |
| MedicationRequest Course of Therapy Codes | `http://terminology.hl7.org/CodeSystem/medicationrequest-course-of-therapy` | 1.0.1 | `MedicationRequest.courseOfTherapyType` |
| MedicationRequest Status Reason Codes | `http://terminology.hl7.org/CodeSystem/medicationrequest-status-reason` | 1.0.1 | `MedicationRequest.statusReason` |
| Missing Tooth Reason Codes | `http://terminology.hl7.org/CodeSystem/missingtoothreason` | 1.0.1 | `Claim.supportingInfo.reason` |
| Modifier type Codes | `http://terminology.hl7.org/CodeSystem/modifiers` | 1.0.1 | `Claim.item.detail.modifier`, `Claim.item.detail.subDetail.modifier`, `Claim.item.modifier` |
| Observation Reference Range Meaning Codes | `http://terminology.hl7.org/CodeSystem/referencerange-meaning` | 1.0.1 | `Observation.referenceRange.type` |
| Oral Site Codes | `http://terminology.hl7.org/CodeSystem/ex-tooth` | 1.0.0 | `Claim.item.bodySite`, `ClaimResponse.addItem.bodySite` |
| Organization type | `http://terminology.hl7.org/CodeSystem/organization-type` | 2.0.1 | `Organization.type` |
| ParticipationFunction | `http://terminology.hl7.org/CodeSystem/v3-ParticipationFunction` | 2023-02-01 | `CareTeam.participant.role`, `PractitionerRole.code` |
| ParticipationMode | `http://terminology.hl7.org/CodeSystem/v3-ParticipationMode` | 5.0.0 | `QuestionnaireResponse.extension[QRCompletionMode].value[x]` |
| Payee Type Codes | `http://terminology.hl7.org/CodeSystem/payeetype` | 1.0.1 | `Claim.payee.type`, `ClaimResponse.payeeType` |
| Payment Adjustment Reason Codes | `http://terminology.hl7.org/CodeSystem/payment-adjustment-reason` | 1.0.1 | `ClaimResponse.payment.adjustmentReason` |
| PMIX Transmission Form Rx Origin | `http://terminology.hl7.org/CodeSystem/PMIXTransmissionFormRxOriginCodeType` |  |  |
| Practitioner role | `http://terminology.hl7.org/CodeSystem/practitioner-role` | 1.0.1 | `PractitionerRole.code` |
| Practitioner specialty | `http://hl7.org/fhir/practitioner-specialty` | 4.0.1 | `Extension.value[x].value[x]`, `Task.input.value[x].value[x]`, `Task.output.value[x].value[x]` |
| Process Priority Codes | `http://terminology.hl7.org/CodeSystem/processpriority` | 1.0.1 | `Claim.priority` |
| providerRole | `http://terminology.hl7.org/CodeSystem/v2-0443` | 3.0.0 | `Immunization.performer.function` |
| Race | `http://terminology.hl7.org/CodeSystem/v3-Race` | 5.0.0 | `Observation.referenceRange.appliesTo` |
| re-admissionIndicator | `http://terminology.hl7.org/CodeSystem/v2-0092` | 3.0.0 | `Encounter.hospitalization.reAdmission` |
| Reason Medication Given Codes | `http://terminology.hl7.org/CodeSystem/reason-medication-given` | 1.0.1 | `MedicationAdministration.reasonCode` |
| ResourceType | `http://hl7.org/fhir/resource-types` | 4.0.1 | `CarePlan.activity.detail.kind`, `Extension.value[x].data.subject[x]`, `Extension.value[x].data.type` |
| RouteOfAdministration | `http://terminology.hl7.org/CodeSystem/v3-RouteOfAdministration` | 4.0.0 | `NutritionOrder.enteralFormula.routeofAdministration` |
| Service type | `http://terminology.hl7.org/CodeSystem/service-type` | 1.1.1 | `Encounter.serviceType` |
| Signature Type Codes | `urn:iso-astm:E1762-95:2013` | 4.0.1 | `Extension.value[x].type`, `QuestionnaireResponse.extension[QRSignature].value[x].type`, `QuestionnaireResponse.item.extension[QRSignature].value[x].type` |
| Special arrangements | `http://terminology.hl7.org/CodeSystem/encounter-special-arrangements` | 1.0.1 | `Encounter.hospitalization.specialArrangement` |
| SubscriberPolicyholder Relationship Codes | `http://terminology.hl7.org/CodeSystem/subscriber-relationship` | 1.0.1 | `Coverage.relationship` |
| Substance Admin Substitution | `http://terminology.hl7.org/CodeSystem/v3-substanceAdminSubstitution` | 4.0.0 | `MedicationDispense.substitution.type`, `MedicationRequest.substitution.allowed[x]` |
| Substance Category Codes | `http://terminology.hl7.org/CodeSystem/substance-category` | 1.0.1 | `Substance.category` |
| Surface Codes | `http://terminology.hl7.org/CodeSystem/FDI-surface` | 1.0.0 | `Claim.item.subSite`, `ClaimResponse.addItem.subSite` |
| Tags for the Identification of Languages | `urn:ietf:bcp:47` |  | `ClaimResponse.processNote.language`, `Patient.communication.language`, `Practitioner.communication` |
| TribalEntityUS | `http://terminology.hl7.org/CodeSystem/v3-TribalEntityUS` | 5.0.0 | `Patient.extension[USCoreTribalAffiliationExtension].extension.value[x]` |
| UN M49 regions | `http://unstats.un.org/unsd/methods/m49/m49.htm` |  | `Extension.value[x].value[x]`, `Task.input.value[x].value[x]`, `Task.output.value[x].value[x]` |
| UsageContextType | `http://terminology.hl7.org/CodeSystem/usage-context-type` | 2.0.1 | `Extension.value[x].code`, `Task.input.value[x].code`, `Task.output.value[x].code` |
| USCLS Codes | `http://terminology.hl7.org/CodeSystem/ex-USCLS` | 1.0.0 | `Claim.item.detail.productOrService`, `Claim.item.detail.subDetail.productOrService`, `Claim.item.productOrService` |
| v2 table 0360, Version 2.7 | `http://terminology.hl7.org/CodeSystem/v2-0360|2.7` | 0360 | `Practitioner.qualification.code` |
{: .grid}
