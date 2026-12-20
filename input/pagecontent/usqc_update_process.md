This topic describes a process for refactoring [FHIR-based 2025 AU draft CMS measures](http://github.com/cqframework/dqm-content-qicore-2025) expressed using QI Core version 6.0.0 to:

1. Use the [US Quality Core Implementation Guide](http://fhir.org/guides/onc/us-quality-core) as the model
2. Make use of shared artifacts in the [Using CQL With FHIR]({{site.data.fhir.ver.cql}}/) and [Common CQL Artifacts for FHIR (US-Based)]({{site.data.fhir.ver.uscql}}/index.html) implementation guides.

> NOTE: Throughout this discussion, we use the version `0.1.0-cibuild` for the US Quality Core references. This is because the content here is under freeze while we complete discrepancy testing between the QICore and USQualityCore versions of the measures. This will be updated to the 0.5.0 published version once that discrepancy testing completes.

For the purposes of this discussion, we will be focusing on the following 5 measures:

| Measure | QI Core | US Quality Core |
|----|----|----|
| CMS2: Preventive Care and Screening: Depression Screening and Followup | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/CMS2FHIRPCSDepScreenAndFollowUp.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/CMS2FHIRPCSDepScreenAndFollowUp.cql) |
| CMS122: Diabetes: Glycemic Status Assessment | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/CMS122FHIRDiabetesAssessGT9Pct.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/CMS122FHIRDiabetesAssessGT9Pct.cql) |
| CMS125: Breast Cancer Screening | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/CMS125FHIRBreastCancerScreen.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/CMS125FHIRBreastCancerScreen.cql) |
| CMS130: Colon Cancer Screening | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/CMS130FHIRColorectalCancerScrn.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/CMS130FHIRColorectalCancerScrn.cql) |
| CMS165: Controlling High Blood Pressure | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/CMS165FHIRControllingHighBP.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/CMS165FHIRControllingHighBP.cql) |
{: .grid}

Note that this list is not a complete listing of the measures, see the [input/cql](https://github.com/cqframework/dqm-content-cms-2026/tree/main/input/cql) directory for all CQL source, and see the [Measures](https://build.fhir.org/ig/cqframework/dqm-content-cms-2025/measures.html) index in the CI build for a listing of all the specifications.

For an explicit listing of the changes in each measure, refer to the following draft PR: https://github.com/cqframework/dqm-content-cms-2025/pull/5/changes?diff=split

> NOTE: This PR will not be merged, it is only to provide an explicit listing of changes between the QICore and USQualityCore versions of the measures.

The measures make use of the following shared libraries:

| Shared Library | QI Core | US Quality Core |
|----|----|----|
| AdultOutpatientEncounters | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/AdultOutpatientEncounters.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/AdultOutpatientEncounters.cql) |
| AdvancedIllnessandFrailty | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/AdvancedIllnessandFrailty.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/AdvancedIllnessandFrailty.cql) |
| AHAOverall | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/AHAOverall.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/AHAOverall.cql) |
| AlaraCommonFunctions | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/AlaraCommonFunctions.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/AlaraCommonFunctions.cql) |
| Antibiotic | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/Antibiotic.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/Antibiotic.cql) |
| CQMCommon -> CQMConcepts, CQMElements, CQMInferences (CQMCommon is deprecated) | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/CQMCommon.cql) | [CQMConcepts](https://github.com/cqframework/dqm-content-cms-2026/blob/main/input/cql/CQMConcepts.cql), [CQMElements](https://github.com/cqframework/dqm-content-cms-2026/blob/main/input/cql/CQMElements.cql), [CQMInferences](https://github.com/cqframework/dqm-content-cms-2026/blob/main/input/cql/CQMInferences.cql) |
| CumulativeMedicationDuration -> CQMCumulativeMedicationDuration | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/CumulativeMedicationDuration.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2026/blob/main/input/cql/CQMCumulativeMedicationDuration.cql) |
| Hospice | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/Hospice.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/Hospice.cql) |
| NHSNHelpers | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/NHSNHelpers.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/NHSNHelpers.cql) |
| PalliativeCare | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/PalliativeCare.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/PalliativeCare.cql) |
| PCMaternal | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/PCMaternal.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/PCMaternal.cql) |
| QICoreCommon -> CQMUSQualityCoreCommon | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/QICoreCommon.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2026/blob/main/input/cql/CQMUSQualityCoreCommon.cql) |
| Status | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/Status.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/Status.cql) |
| SupplementalDataElements | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/SupplementalDataElements.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2026/blob/main/input/cql/SupplementalDataElements.cql) |
| TJCOverall | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/TJCOverall.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/TJCOverall.cql) |
| VTE | [QICore](https://github.com/cqframework/dqm-content-qicore-2025/blob/master/input/cql/VTE.cql) | [USQualityCore](https://github.com/cqframework/dqm-content-cms-2025/blob/main/input/cql/VTE.cql) |
{: .grid}

> NOTE: The shared libraries maintained for CMS measures (CQMConcepts, CQMElements, CQMInferences, CQMUSQualityCoreCommon, CQMCumulativeMedicationDuration, SupplementalDataElements, and the others) are released in MADiE and developed in the dqm-content-cms-2026 repository; see the [Shared Library Index](reference.html#shared-library-index) for their current versions. The USQualityCoreCommon library published in US Quality Core 0.5.0 and the CumulativeMedicationDuration library published in US CQL 2.0.0 have known issues; use CQMUSQualityCoreCommon and CQMCumulativeMedicationDuration instead.

This topic will use CMS125: Breast Cancer Screening as a running example

### Step 1: Update Models

To facilitate reuse across models, the `USQualityCore 0.5.0` and `USCore 6.1.0-derived` models provide model information for CQL that provides a "derived" view of FHIR profiles.

For example, in QI Core 6.0.0, a QI Core Encounter is effectively a _base_ class. However, in US Quality Core, a US Quality Core Encounter is a _derived_ class, derived from a US Core Encounter, which is in turn derived from a FHIR Encounter:

QI Core:

```
Encounter
```

US Quality Core:

```
FHIR.Encounter
    |- USCore.Encounter
        |- USQualityCore.Encounter
```

For almost all the measure logic, this change is transparent and the only thing that needs to happen is to change the version of the model being used:

QI Core:

```cql
using QICore version '6.0.0'
```

US Quality Core:

```cql
using USQualityCore version '0.5.0'
using USCore version '6.1.0-derived'
using FHIR version '4.0.1'
```

Note carefully that the order of using declarations is important here because there are multiple models that define a patient context. To resolve the ambiguity, the reference implementation uses the first using declaration. To make this explicit:

```cql
using FHIR
using USQualityCore

context Patient // This resolves as FHIR.Patient
```

as opposed to

```cql
using USQualityCore
using FHIR

context Patient // This resolves as USQualityCore.Patient
```

### Step 2: Update Libraries

Once the models have been updated, we need to update the shared library references. See the [Library Index](refactored_index.html#library-index) for an index of all shared libraries and what the latest versions are.

As an example, the following snippet is the includes section of the CMS125 QI Core 6.0.0 Breast Cancer Screening measure:

```cql
include FHIRHelpers version '4.4.000' called FHIRHelpers
include SupplementalDataElements version '5.1.000' called SDE
include QICoreCommon version '4.0.000' called QICoreCommon
include AdultOutpatientEncounters version '4.19.000' called AdultOutpatientEncounters
include Hospice version '6.18.000' called Hospice
include Status version '1.15.000' called Status
include PalliativeCare version '1.18.000' called PalliativeCare
include AdvancedIllnessandFrailty version '1.27.000' called AIFrailLTCF
```

And the equivalent section for the CMS125 US Quality Core Breast Cancer Screening measure:

```cql
include hl7.fhir.uv.cql.FHIRHelpers version '4.0.1' called FHIRHelpers
include hl7.fhir.uv.cql.FHIRCommon version '2.0.0' called FHIRCommon
include hl7.fhir.us.cql.USCoreCommon version '2.0.0' called USCoreCommon
include hl7.fhir.us.cql.USCoreElements version '2.0.0' called USCoreElements
include CQMUSQualityCoreCommon version '0.1.000' called CQMUSQualityCoreCommon

include SupplementalDataElements version '6.2.000' called SDE
include Status version '2.2.000' called Status
include AdultOutpatientEncounters version '5.2.000' called AdultOutpatientEncounters
include AdvancedIllnessandFrailty version '2.2.000' called AIFrailLTCF
include Hospice version '7.2.000' called Hospice
include PalliativeCare version '2.2.000' called PalliativeCare
```

> NOTE: The above example is provided for illustration purposes only, see the [Library Index](refactored_index.html#library-index) for the most current versions of shared libraries.

### Step 3: Update Types

When a CQL library includes multiple models, there is a possibility of having classes with the same name in each model. This will result in an "ambiguous type" error, where the translator cannot determine which model should be used.

QI Core (flat):

```cql
define "Bilateral Mastectomy Procedure":
  ( ( [Procedure: "Bilateral Mastectomy"] ).isProcedurePerformed ( ) ) BilateralMastectomyPerformed
    where BilateralMastectomyPerformed.performed.toInterval ( ) ends on or before end of "Measurement Period"
```

US Quality Core (derived):

```cql
define "Bilateral Mastectomy Procedure":
  ( ( [USQualityCore.Procedure: "Bilateral Mastectomy"] ).isProcedurePerformed ( ) ) BilateralMastectomyPerformed
    where BilateralMastectomyPerformed.performed.toInterval ( ) ends on or before end of "Measurement Period"
```

To avoid potential confusion, type names SHALL be qualified with the model name (see [Model qualifiers](pattern_fhir.html#model-qualifiers)).

> NOTE: A CQL feature request has been submitted ([FHIR-58706](https://jira.hl7.org/browse/FHIR-58706)) to propose the ability to define an "alias" for a type name within a library, so that authors can say "In this library, the identifier "Encounter" always means the USQualityCore Encounter.

In addition, the possibility of derived profiles means that some logic can be simplified. For example, in QICore 6.0.0, ConditionEncounterDiagnosis and ConditionProblemHealthConcerns are separate types, whereas in USQualityCore, they both ultimately derive from Condition, allowing logic that needs to deal with both to be written at the FHIR.Condition level, rather than the USQualityCore EncounterDiagnosis and ProblemHealthConcern level:

QI Core (flat):

```cql
define "Bilateral Mastectomy Diagnosis":
  ( ( [ConditionEncounterDiagnosis: "History of bilateral mastectomy"]
      union [ConditionProblemsHealthConcerns: "History of bilateral mastectomy"]
  ).verified ( ) ) BilateralMastectomyHistory
    where BilateralMastectomyHistory.prevalenceInterval ( ) starts on or before end of "Measurement Period"
```

US Quality Core (derived):

```cql
define "Bilateral Mastectomy Diagnosis":
  ( ( [FHIR.Condition: "History of bilateral mastectomy"] ).verified ( ) ) BilateralMastectomyHistory
    where BilateralMastectomyHistory.prevalenceInterval ( ) starts on or before end of "Measurement Period"
```

Although Condition is the most impacted area for this change, anywhere that more than one profile is derived from the same underlying resource (or profile) could pontentially benefit from this type of refactor. If the QICore-based logic required a `union` to bring together multiple profiles of the same underlying resource, consider refactoring the logic to make use of that underlying resource directly, rather than using the `union`.

### Step 4: Replace extension elements:

In the derived models, extensions and slices are no longer created as first-class elements, rather they are represented as fluent functions:

QI Core:

```cql
    and Patient.sex = '248152002'
```

US Quality Core:

```cql
    and Patient.sex() = '248152002'
```

See the [Extension Index](refactored_index.html#extension-index) topic in the Refactored Index for a complete description of extension-based elements in QICore that are now accessed with fluent functions in USQualityCore.

### Step 5: Consider Functions

QI Core:

```cql
define "Initial Population":
  AgeInYearsAt(date from end of "Measurement Period") in Interval[42, 74]
```

US Quality Core:

```cql
define "Initial Population":
  Patient.ageInYearsAt(date from end of "Measurement Period") in Interval[42, 74]
```

See the [Function Index](refactored_index.html#function-index) topic in the Refactored Index for a complete index of where refactored functions are now located.

### Step 6: Consider Elements and Patterns

And finally, consider whether the patterns documented in the CQL US Common IG can be applied to the measure logic. For example, the [Mammography](https://build.fhir.org/ig/HL7/us-cql-ig/en/patterns-service.html#mammography) pattern proposes that in addition to Observation resources, Mammographies may be represented in FHIR data as DiagnosticReport resources:

QI Core:

```cql
define "Numerator":
  exists ( ( [ObservationClinicalResult: "Mammography"] ).isDiagnosticStudyPerformed ( ) ) Mammogram
    where Mammogram.effective.toInterval ( ) ends during day of Interval["October 1 Two Years Prior to the Measurement Period", end of "Measurement Period"]
```

US Quality Core:

```cql
define "Numerator":
  exists ( 
    ( ( [USQualityCore.ObservationClinicalResult: "Mammography"] ).isDiagnosticStudyPerformed ( ) ) Mammogram
      where Mammogram.effective.toInterval ( ) ends during day of Interval["October 1 Two Years Prior to the Measurement Period", end of "Measurement Period"]
  ) or exists (
    ( ( [USQualityCore.DiagnosticReportNote: "Mammography"] ).complete ( ) ) Mammogram
      where Mammogram.effective.toInterval ( ) ends during day of Interval["October 1 Two Years Prior to the Measurement Period", end of "Measurement Period"]
  )
```

See the [Pattern Index](pattern_index.html) topic in the Refactored Index for a complete index of where data element patterns are documented.

#### Example: Updated Billing Access

In QI Core:

```cql
define "Encounter With Asthma Present On Admission":
  [QICore.Encounter] E
    where E.isDiagnosisPresentOnAdmission("Asthma", "Present On Admission Positive Indicators")
```

Challenges:
1. Hides the logic
2. Doesn't cache (functions don't cache/expressions do)
3. Relies on direct encounter reference

In US Quality Core:

```cql
define "Encounter With Asthma Present On Admission":
  [USQualityCore.Encounter] E
    with "Claim Item Diagnosis" D
      such that (
        D.encounter.references(E)
          or D.serviced during E.period
          or D.claim.billablePeriod includes E.period
      )
        and D.claim.isActive()
        and D.claim.isClaim()
        and D.diagnosis in "Asthma"
        and D.onAdmission in "Present On Admission Positive Indicators"
```
