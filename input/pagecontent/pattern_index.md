{:toc}

{: #Pattern-Index}

This page indexes the data elements and authoring patterns available to CMS dQM developers, across both this guide and the [US CQL]({{site.data.fhir.ver.uscql}}/patterns.html) implementation guide. It is intended as the single starting point for locating guidance on a given data element.

Each pattern is listed once. Where this guide documents a pattern, the link goes here, and that page links on to the underlying US CQL guidance where it exists. Where a pattern is documented only in the US CQL guide, the link goes there directly.

> NOTE: The patterns in this guide are authored against [US Quality Core 0.5.0](https://fhir.org/guides/onc/us-quality-core/0.5.0/en/), while the US CQL patterns are authored against US Core directly. Retrieves therefore differ in the model qualifier &mdash; `[USQualityCore.AllergyIntolerance]` here, `[USCore.AllergyIntolerance]` there &mdash; but the element-level guidance applies to both. See [Authoring against the US Quality Core model](pattern_fhir.html#authoring-against-the-us-quality-core-model).

Each pattern page opens with a link to the modifier elements, search parameters, and cross-version considerations for its resource in the US CQL guide, where those apply.

### Overall

Guidance that applies across all resources, from [FHIR Patterns](pattern_fhir.html) and [Negation Patterns](pattern_negation.html) in this guide, and from the Using CQL With FHIR implementation guide.

| Pattern | Description |
|----|----|
| [Element cardinality](pattern_fhir.html#element-cardinality) | What cardinality does and does not tell an author about whether an element will be present. |
| [Must support elements](pattern_fhir.html#must-support-elements) | Restricting logic to elements an implementation is required to provide when it has them. |
| [Modifier elements](pattern_fhir.html#modifier-elements) | Elements whose value changes the meaning of the resource, including modifier extensions and `implicitRules`. |
| [Authoring against the US Quality Core model](pattern_fhir.html#authoring-against-the-us-quality-core-model) | Derived ModelInfo, the required version on the `using` declaration, and why extensions are reached through fluent functions. |
| [Accessing data](pattern_fhir.html#accessing-data) | The retrieve expression, and the status functions to apply when accessing a resource. |
| [Model qualifiers](pattern_fhir.html#model-qualifiers) | Qualifying type names with their model, retrieving by profile, and typing reusable functions against the most general type they need. |
| [References](pattern_fhir.html#references) | Best-practice for dealing with references in FHIR resources. |
| [Use of terminologies](pattern_fhir.html#use-of-terminologies) | When to use `=`, `~`, and `in`, the prohibition on string-based membership testing, and direct-reference code requirements. |
| [Terminology Functions](pattern_fhir.html#terminology-functions) | Helper functions for dealing with terminology-valued elements in FHIR: `includesCode()`, `codeOptions()`, `CQMConcepts.toValueSet()`, and `CQMConcepts.toActivityExtent()` |
| [Primitives]({{site.data.fhir.ver.cql}}/patterns.html#primitives) | Whether a `.value` accessor is required; under derived ModelInfo elements carry FHIR types, with FHIRHelpers supplying the conversions. |
| [Choices]({{site.data.fhir.ver.cql}}/patterns.html#choices) | Elements that may take several types, such as `Condition.onset`, and the FHIRCommon interval helpers over them. |
| [Slices]({{site.data.fhir.ver.cql}}/patterns.html#slices) | Accessing sliced elements, such as blood pressure components through `USCoreCommon.systolic()` and `USCoreCommon.diastolic()`. |
| [Extensions]({{site.data.fhir.ver.cql}}/patterns.html#extensions) | Reading extension values where no fluent accessor is defined; see also the Extension Index in the [Refactored Index](refactored_index.html). |
| [Missing Information]({{site.data.fhir.ver.cql}}/patterns.html#missing-information) | Null propagation, the `is true` and `is not true` predicates, and the treatment of `unknown` status codes. |
| [Date, Time, and DateTime Values](https://hl7.org/fhir/uv/cql/3.0.0-202609-ballot/en/patterns.html#date-time-and-datetime-values) _(Using CQL With FHIR 3.0.0 ballot; not in 2.0.0)_ | Being explicit about comparison precision, typically `day of`. |
| [Timezone and Timezone Offset Handling](https://hl7.org/fhir/uv/cql/3.0.0-202609-ballot/en/patterns.html#timezone-and-timezone-offset-handling) _(Using CQL With FHIR 3.0.0 ballot; not in 2.0.0)_ | Day-boundary calculations such as "on hospital day 2". |
| [Time-Valued Quantities]({{site.data.fhir.ver.cql}}/patterns.html#time-valued-quantities) | Calendar durations (`year`, `month`) versus UCUM definite durations (`'a'`, `'mo'`). |
| [Interval Calculation](pattern_fhir.html#interval-calculations) | Helper functions for dealing with interval-valued elements in FHIR, including `toInterval()`, `earliest()`, `latest()`, and `CQMConcepts.hasKnownStart()` and `CQMConcepts.hasKnownEnd()` in place of `hasStart()` and `hasEnd()` |
| [Organizing Logic Using Layers](pattern_layers.html) | Guidance for organizing logic into layers: Concepts &lt;- Elements &lt;- Inferences &lt;- Criteria |
| [Fluent Function Guidance](pattern_layers.html#fluent-function-guidance) | When and how to define fluent functions |
| [Naming Best-Practices]({{site.data.fhir.ver.uscql}}/patterns-overall.html#naming-best-practices) | Conventions and best-practices for naming declarations |
| [Choosing a negation pattern](pattern_negation.html#choosing-a-negation-pattern) | Absence of evidence versus negation rationale, and when a negation profile is not the right choice. |
| [Use cases for negation rationale](pattern_negation.html#use-cases-for-negation-rationale) | The three use cases and the ten US Quality Core negation profiles that realize them. |
| [Extent of negation](pattern_negation.html#extent-of-negation) | Negating a specific activity versus an entire value set, through the `notDoneValueSet` extension. |
| [Working with doNotPerform](pattern_negation.html#working-with-donotperform) | Why `is not true` rather than an equality comparison, given the profiles that fix the element. |
| [Positive requests and rejected proposals](pattern_negation.html#positive-requests-and-rejected-proposals) | Excluding requests that carry a rejecting Task when looking for a positive request. |
{: .grid}

### Patient

| Pattern | Description |
|----|----|
| [Patient age](pattern_patient.html#patient-age) | Age calculated as of a specific date, usually the start of the measurement period, and the precision pitfalls of the DateTime overloads. |
| [Patient race and ethnicity](pattern_patient.html#patient-race-and-ethnicity) | Reading the US Core race and ethnicity extensions through the `USCoreCommon.race()` and `USCoreCommon.ethnicity()` fluent functions, and the tuple each returns. |
| [Patient name]({{site.data.fhir.ver.uscql}}/patterns-patient.html#patient-name) | Accessing a patient's name. |
| [Patient birth date]({{site.data.fhir.ver.uscql}}/patterns-patient.html#patient-birthdate) | Accessing the birth date directly rather than through an age calculation. |
| [Patient gender]({{site.data.fhir.ver.uscql}}/patterns-patient.html#patient-gender) | The administrative gender element and its required binding. |
| [Patient sex]({{site.data.fhir.ver.uscql}}/patterns-patient.html#patient-sex) | `USCoreCommon.birthSex()`, the deprecated `USCoreCommon.sex()`, and the forward-compatible `USCoreCommon.individualSex()`. |
| [Patient deceased]({{site.data.fhir.ver.uscql}}/patterns-patient.html#patient-deceased) | The deceased choice element, as either a boolean or a date and time. |
{: .grid}

### Allergies and intolerances

| Pattern | Description |
|----|----|
| [Current allergies](pattern_allergies.html#current-allergies) | Retrieving allergies to a substance, and why `isActive()` is unsafe for the retrospective evaluation a measure performs. |
| [No known allergies](pattern_allergies.html#no-known-allergies) | The confirmed and not-asked forms of a no-known-allergy assertion, and which one a measure should use. |
| [Clinical and verification status](pattern_allergies.html#verified-allergies) | The FHIRCommon verification-status functions, in place of re-declaring them locally. |
| [Onset, abatement, and prevalence period](pattern_allergies.html#onset-abatement-and-prevalence-period) | Computing a prevalence period from onset, abatement, and resolution age &mdash; the reliable way to establish that an allergy was active during a period; why `lastOccurrence` is not the end of that period ([known issue](knownissues.html#allergy-lastoccurrence-incorrectly-mapped)). |
| [Allergy date and relevant period](pattern_allergies.html#allergy-date-and-relevant-period) | `CQMConcepts.relevantDate()` (onset, falling back to asserted or recorded date) and `CQMConcepts.relevantPeriod()` functions. |
| [Allergy examples]({{site.data.fhir.ver.uscql}}/patterns-allergy.html#examples) | Worked examples for contrast dye, egg, and nut allergies. |
{: .grid}

### Conditions

| Pattern | Description |
|----|----|
| [Active conditions](pattern_conditions.html#active-conditions) | Retrieving active conditions, the category functions that distinguish problem list items from encounter diagnoses, and the retrospective caveat on `isActive()`. |
| [Verified conditions](pattern_conditions.html#verified-conditions) | Excluding refuted and entered-in-error conditions using the FHIRCommon verification-status functions. |
| [History of a condition](pattern_conditions.html#history-of-a-condition) | Unioning the two condition profiles, since US Quality Core profiles problem list items and encounter diagnoses separately. |
| [Onset, abatement, and prevalence period](pattern_conditions.html#onset-abatement-and-prevalence-period) | `prevalenceInterval()` and `abatementInterval()`, and why they are preferred over `clinicalStatus` for a question about a period; `CQMConcepts.prevalencePeriod()` as the workaround for the [prevalence interval known issue](knownissues.html#prevalence-interval-issue). |
| [Diagnosis date and relevant period](pattern_conditions.html#diagnosis-date-and-relevant-period) | `CQMConcepts.relevantDate()` (i.e. diagnosis date) and `CQMConcepts.relevantPeriod()` functions. |
| [Diagnosis during an encounter](pattern_conditions.html#encounters-with-a-condition) | Establishing that a diagnosis was active during an encounter across `reasonCode`, `reasonReference`, and claim diagnoses. |
| [Condition category]({{site.data.fhir.ver.uscql}}/patterns-condition.html#category) | Distinguishing problem list items, health concerns, and encounter diagnoses. |
| [Relevant condition]({{site.data.fhir.ver.uscql}}/patterns-condition.html#relevant-condition) | Taking the condition from workflow context rather than searching for it. |
{: .grid}

### Encounters

| Pattern | Description |
|----|----|
| [Office visit encounters](pattern_encounters.html#office-visit-encounters) | Characterizing encounters by `type` with a value set. |
| [Encounters by direct-reference code](pattern_encounters.html#accessing-encounters-with-a-direct-reference-code) | Why a direct-reference code cannot filter the multi-cardinality `type` element in a retrieve, and the two workarounds. |
| [Encounters by class](pattern_encounters.html#encounters-by-class) | Filtering by `class`, which is required in US Core and single-cardinality, and why it is the preferred first filter. |
| [Completed encounters in a period](pattern_encounters.html#completed-encounters-in-a-period) | Filtering on `status` and `period` together. |
| [Encounters of a certain length](pattern_encounters.html#encounters-with-a-certain-length) | `CQMConcepts.lengthInDays()` and direct duration calculations, and what an absent period end implies. |
| [Evidence of diagnosis during an encounter](pattern_encounters.html#evidence-of-diagnosis-during-an-encounter) | Establishing that a diagnosis was active during an encounter across `reasonCode`, `reasonReference` |
| [Hospitalization](pattern_encounters.html#hospitalization) | The CQMElements and CQMInferences expressions and functions that treat an inpatient stay and any immediately prior emergency department, observation, or outpatient surgery encounters as a single hospitalization event. |
| [Hospital days](pattern_encounters.html#hospital-days) | Hospital day numbers, windows of hospital days, and counting calendar hospital days, with the functions drafted in HOB; how hospital days differ from length of stay. |
| [Present on admission](pattern_encounters.html#present-on-admission) | The clinical representation, using the `presentOnAdmission` extension on `Encounter.diagnosis`. |
| [Principal diagnosis](pattern_encounters.html#principal-diagnosis) | The clinical representation, using `Encounter.diagnosis` with a `use` of billing and a `rank` of 1. |
| [Primary procedure](pattern_encounters.html#primary-procedure) | The clinical representation, where `Encounter.diagnosis.condition` references a Procedure rather than a Condition. |
| [Discharge disposition](pattern_encounters.html#discharge-disposition) | The clinical representation, using `Encounter.hospitalization.dischargeDisposition`. |
| [Admission source](pattern_encounters.html#admission-source) | The clinical representation, using `Encounter.hospitalization.admitSource`. |
| [Encounter priority and elective encounters](pattern_encounters.html#encounter-priority-and-elective-encounters) | Determining whether a given encounter is elective |
{: .grid}

### Observations

| Pattern | Description |
|----|----|
| [Vital signs](pattern_observations.html#vital-signs) | Retrieving each US Core vital sign profile, and reading blood pressure components through `USCoreCommon.systolic()` and `USCoreCommon.diastolic()`. |
| [Laboratory results](pattern_observations.html#laboratory-result) | The laboratory result profile, characterized by `code` with `category` fixed to laboratory. |
| [Clinical results](pattern_observations.html#clinical-result) | Non-laboratory clinical test results, including measurements obtained from imaging. |
| [Screening and assessment](pattern_observations.html#surveys-and-assessments) | Survey observations, including panels and multi-select answers. |
| [Simple observations](pattern_observations.html#simple-observations) | Observations not covered by a more specific profile, and why the status test matters more here. |
| [Pregnancy status](pattern_observations.html#pregnancy-status) | Establishing pregnancy across an observation, a laboratory result, an encounter diagnosis, and a problem list item. |
| [Pregnancy intent](pattern_observations.html#pregnancy-intent) | Intent to become pregnant within the next year. |
| [Smoking status](pattern_observations.html#smoking-status) | The US Core smoking status profile. |
| [Non-patient observations](pattern_observations.html#observations-non-patient) | Observations about resource use and availability rather than a patient. |
| [Observations not done](pattern_observations.html#observations-not-done) | Representing an observation that was not performed, as a rejected proposal. |
| [Observation status]({{site.data.fhir.ver.uscql}}/patterns-observation.html#status) | `FHIRCommon.isResulted()` and the individual status predicates, in place of inline status lists. |
| [Observation category]({{site.data.fhir.ver.uscql}}/patterns-observation.html#category) | The category functions, including `FHIRCommon.isLaboratory()`, `FHIRCommon.isVitalSign()`, and `FHIRCommon.isSurvey()`. |
| [Interpretation]({{site.data.fhir.ver.uscql}}/patterns-observation.html#interpretation) | The `USCoreCommon.positive()` and `USCoreCommon.negative()` filters, and why the element cannot be relied on. |
| [Timings]({{site.data.fhir.ver.uscql}}/patterns-observation.html#timings) | Filtering and ordering observations by effective time, including specimen collection time. |
| [Observation elements]({{site.data.fhir.ver.uscql}}/patterns-observation.html#observation-elements) | The elements common across the observation profiles. |
| [Other observations]({{site.data.fhir.ver.uscql}}/patterns-observation.html#other-observations) | Observations outside the profiled categories. |
{: .grid}

### Services and procedures

| Pattern | Description |
|----|----|
| [Procedure performed](pattern_procedures.html#procedure-performed) | Retrieving a completed procedure, and accounting for the unconstrained `status`. |
| [Procedure ordered](pattern_procedures.html#procedure-ordered) | Retrieving a service request, excluding rejected proposals, and choosing ServiceRequest over DeviceRequest. |
| [Procedure not done](pattern_procedures.html#procedure-not-done) | Documenting the reason a procedure was not performed. |
| [Procedure not ordered](pattern_procedures.html#procedure-not-ordered) | Distinguishing a prohibition from the rejection of a proposal. |
| [Imaging procedures](pattern_procedures.html#imaging-procedures) | How far to look for evidence of an imaging procedure across order, procedure, report, and study. |
| [Mammography]({{site.data.fhir.ver.uscql}}/patterns-service.html#mammography) | A worked example spanning the resources that may record a mammogram. |
| [Nutrition orders](pattern_procedures.html#nutrition-orders) | Documentation of nutrition orders for a patient. |
| [Procedure or order priority](pattern_procedures.html#procedure-priority) | The priority of an order or procedure (e.g. routine, urgent, emergent, etc.) |
{: .grid}

### Medications

| Pattern | Description |
|----|----|
| [Accessing medications with terminology](pattern_medications.html#accessing-medications-with-terminology) | Filtering on the `medication` element in the retrieve, and what that expects of a reference to a Medication resource. |
| [Medication status, intent, and category](pattern_medications.html#medication-status-intent-and-category) | The status, intent, and category functions in MedicationCommon, in place of inline code lists. |
| [Medication ordered](pattern_medications.html#medication-ordered) | Retrieving a medication order, including the guard against a rejected proposal. |
| [Medication administered](pattern_medications.html#medication-administered) | Retrieving a completed administration. |
| [Medication dispensed](pattern_medications.html#medication-dispensed) | Retrieving any positive dispensing event. |
| [Medication in use](pattern_medications.html#medication-in-use) | Medications a patient is taking outside the hospital setting. |
| [Self-administered OTCs](pattern_medications.html#self-administered-otcs) | Over-the-counter medications, distinguished by category rather than code. |
| [Medication not ordered](pattern_medications.html#medication-not-ordered) | A documented prohibition, and how it differs from a rejected proposal. |
| [Medication not administered](pattern_medications.html#medication-not-administered) | Documenting the reason an administration did not occur. |
| [Medication not dispensed](pattern_medications.html#medication-not-dispensed) | Documenting the reason a dispense did not occur. |
| [Electronically transmitted prescriptions]({{site.data.fhir.ver.uscql}}/patterns-medication.html#electronically-transmitted-prescriptions) | Identifying the transmission method of a prescription through the PDMP extension. |
{: .grid}

### Devices

| Pattern | Description |
|----|----|
| [Device ordered](pattern_devices.html#device-ordered) | Ordering a patient-use device, and when ServiceRequest is the right profile instead. |
| [Device in use](pattern_devices.html#device-in-use) | Establishing that a device is actually in use rather than ordered. |
| [Device not ordered](pattern_devices.html#device-not-ordered) | A documented prohibition, and the rejected-proposal alternative. |
{: .grid}

### Immunizations

| Pattern | Description |
|----|----|
| [Immunization performed](pattern_immunizations.html#immunization-performed) | Retrieving an administered immunization by `vaccineCode`. |
| [Immunization not performed](pattern_immunizations.html#immunization-not-performed) | Documenting the reason an immunization was not administered. |
| [Immunization recommendations](pattern_immunizations.html#immunization-recommendations) | Recommended immunizations for a patient. |
{: .grid}

### Communication

| Pattern | Description |
|----|----|
| [Communication](pattern_communication.html#communication) | Information transmitted about or with the patient, and when Procedure is the better choice. |
| [Communication not done](pattern_communication.html#communication-not-done) | Documenting the reason a communication did not occur. |
{: .grid}

### Claims and coverage

| Pattern | Description |
|----|----|
| [Claim elements used by measures](pattern_claim.html#claim-elements-used-by-measures) | The ClaimElements definitions that unfold a claim into flat elements keyed to the encounter, and the ClaimCommon predicates that go with them. |
| [Present on admission](pattern_claim.html#present-on-admission) | The claim representation, using `Claim.diagnosis.onAdmission` with the CMS indicator codes. |
| [Principal diagnosis](pattern_claim.html#principal-diagnosis) | The claim representation, identified by `Claim.diagnosis.type`. |
| [Primary procedure](pattern_claim.html#primary-procedure) | The claim representation, identified by `Claim.procedure.type`. |
| [Discharge disposition](pattern_claim.html#discharge-disposition) | The claim representation, reached with `dischargeStatus()` over `Claim.supportingInfo`. |
| [Admission source](pattern_claim.html#admission-source) | The claim representation, reached with `pointOfOrigin()` over `Claim.supportingInfo`. |
| [Claim status, use, and type](pattern_claim.html#claim-elements-used-by-measures) | The ClaimCommon predicates that select active professional or institutional claims and explanations of benefit. |
| [Claim items]({{site.data.fhir.ver.uscql}}/patterns-claim.html#claim-items) | Selecting the items of a claim; superseded by the ClaimElements definitions above. |
| [Explanation of Benefit items]({{site.data.fhir.ver.uscql}}/patterns-claim.html#eob-items) | Selecting the items of an adjudicated response; superseded by the ClaimElements definitions above. |
| [Mammography claim]({{site.data.fhir.ver.uscql}}/patterns-claim.html#mammography-claim) | A worked example over claim and EoB items, built on the superseded item definitions. |
| [Coverage status](pattern_coverage.html#coverage-status) | Restricting to active coverage, the only modifier element on the resource. |
| [Member or subscriber ID](pattern_coverage.html#member-or-subscriber-id) | `USCoreElements.memberID()` and `USCoreElements.policyNumber()`, and the invariant requiring one of them. |
| [Payer](pattern_coverage.html#payer) | `SDE Payer` for supplemental data reporting, limited to coverage overlapping the measurement period. |
{: .grid}

### Billing-related elements

| Pattern | Description |
|----|----|
| [Billing-related elements](pattern_billingrelated.html) | Why these elements have several representations, and how to choose between the clinical record, the claim, and the adjudicated response. |
| [Preferring claim information](pattern_billingrelated.html#preferring-claim-information) | The shape for using claim information when it is present and falling back on the clinical record when it is not. |
| [Evidence of diagnosis during an encounter](pattern_billingrelated.html#evidence-of-diagnosis-during-an-encounter) | Establishing that a diagnosis was active during an encounter across `reasonCode`, `reasonReference` |
| [History of a condition](pattern_billingrelated.html#history-of-a-condition) | Establishing history of a condition. |
| [Present on admission](pattern_billingrelated.html#present-on-admission) | Whether a diagnosis was present at admission, on the claim and in the clinical record; both use the same CMS indicator codes. |
| [Principal diagnosis](pattern_billingrelated.html#principal-diagnosis) | The diagnosis chiefly responsible for the admission, identified by claim diagnosis type or by encounter diagnosis rank. |
| [Primary procedure](pattern_billingrelated.html#primary-procedure) | The procedure identified as primary, on the claim and in the clinical record. |
| [Discharge disposition](pattern_billingrelated.html#discharge-disposition) | Where the patient went after the encounter; the two representations use different code systems, so the fallback needs a value set for each. |
| [Admission source](pattern_billingrelated.html#admission-source) | Where the patient came from; carried as point of origin on the claim and as `admitSource` in the clinical record. |
{: .grid}
