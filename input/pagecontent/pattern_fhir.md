Whether logic should make use of a particular element of a profile depends wholly on the intent of the measure or rule. Nonetheless, some general guidelines should be followed to ensure correct expression and evaluation of CQL. The considerations most often encountered in these patterns are summarized here; see [Element Considerations](https://hl7.org/fhir/uv/cql/3.0.0-202609-ballot/en/patterns.html#element-considerations) in the 3.0.0 ballot of the Using CQL With FHIR IG for the complete treatment (this topic is new in 3.0.0 and is not part of the published 2.0.0 version this guide depends on). The guidance in that IG is informative. Where a requirement is normative for quality measures, it is stated in the [Using CQL](https://build.fhir.org/ig/HL7/fhir-cqm/en/using-cql.html) topic of the Quality Measure IG, which carries the conformance requirements; those are called out below where they apply.

### Element cardinality

Every element in a FHIR resource or profile has a cardinality that determines whether and how many values may appear in that element. Cardinality is expressed as a range, typically from 0 or 1 to 1 or `*`. A cardinality of `0..1` means the element is optional, `1..1` means the element is required, `0..*` means it may appear any number of times, and `1..*` means it must appear at least once, but may appear multiple times. Although other cardinalities are possible, those described above are the most common.

> NOTE: Cardinality determines whether and how many values may appear for a given element, but the fact that an element is required (e.g. `1..1`) does not mean that expressions using that profile must reference that element.

### Must support elements

Elements in FHIR profiles may be marked *must support*, meaning that implementations are required to provide a value for the element if one is present in the system. Expressions should only make use of elements that are marked must support, or that otherwise have a reasonable expectation of being present. The specific meaning of must support is established by each implementation guide &mdash; see the [MustSupport Flag](https://hl7.org/fhir/us/core/STU6.1/must-support.html) topic in US Core and [Must Support](https://fhir.org/guides/onc/us-quality-core/0.5.0/en/must-support.html) in US Quality Core.

### Modifier elements

Some elements in FHIR profiles are designated as modifier elements, meaning that the value of the element may change the overall meaning of the resource. For example, the `clinicalStatus` element of a Condition is a modifier element because its value determines whether the Condition represents the presence or absence of a condition. As a result, authors must carefully consider, for each modifier element, whether its possible values could affect the intended meaning of the expression.

The `status` element of an event or request is the modifier element most often encountered in these patterns. Where a profile does not constrain `status`, the expression must account for every value it may take. US Quality Core provides value sets for this purpose, such as [Non-Negative Event Status](https://fhir.org/guides/onc/us-quality-core/0.5.0/en/ValueSet-us-quality-core-non-negative-event-status.html) and its per-resource counterparts, which exclude the statuses used by the negation profiles.

Extensions may likewise be modifier extensions, and a resource carrying a modifier extension that is not understood cannot be processed. The `implicitRules` element is a modifier element that applies to every FHIR resource. These checks may be handled by the evaluation environment, or performed in CQL using the `checkModifiers()` function defined in FHIRHelpers.

To summarize,

* **Cardinality** determines whether data will be present at all.
* **Must support** determines whether the element can reasonably be expected to be present.
* **Modifier elements** must always be evaluated for how their possible values might influence the meaning or outcome of an expression.

### Authoring against the US Quality Core model

US Quality Core publishes [derived ModelInfo](https://fhir.org/guides/onc/us-quality-core/0.5.0/en/modelinfo.html), so profiles are presented as types derived from their US Core and FHIR base definitions:

```cql
using USQualityCore version '0.5.0'
```

The version is not optional. For quality measures, all CQL SHALL use FHIR-based data models, and the model declaration SHALL include a version &mdash; see [CQL Data Model](https://build.fhir.org/ig/HL7/fhir-cqm/en/using-cql.html#data-model) in the Quality Measure IG.

This differs from the [profile-informed authoring]({{site.data.fhir.ver.cql}}/patterns.html#profile-informed-authoring) approach used by QI-Core, which flattened profiles so that slices and extensions appeared as ordinary elements. Under derived ModelInfo, extension-backed data is reached through fluent functions rather than named elements &mdash; `Patient.race()` (from USCoreCommon) rather than `Patient.race`. For the full list of affected elements and the function to use for each, see the Extension Index in the [Refactored Index](refactored_index.html).

> NOTE: The Patterns page published in US Quality Core 0.5.0 describes primitives, extensions, and choice types in terms of profile-informed authoring, which does not match the derived ModelInfo that guide ships. It should not be referenced; use the guidance referred to here instead. That page has been removed for the next ballot publication of US Quality Core, and no further publication of the 0.5.0 branch is expected.

### Accessing data

Data is accessed with the CQL [Retrieve](https://cql.hl7.org/02-authorsguide.html#retrieve) expression, naming the type to be retrieved and, optionally, a terminology filter:

```cql
define "All Allergies and Intolerances":
  [USQualityCore.AllergyIntolerance]

define "Antithrombotics Administered":
  [USQualityCore.MedicationAdministration: "Antithrombotic Therapy"]
```

Under derived ModelInfo, the retrievable type name is the computable name of the profile with the model prefix removed, so the `USQualityCoreMedicationAdministration` profile is retrieved as `USQualityCore.MedicationAdministration`. Type names SHALL be qualified with the model name; see [Model qualifiers](#model-qualifiers).

As described under [Modifier elements](#modifier-elements), status elements must be considered whenever data is accessed. The various common libraries provide fluent functions for the common cases, in both a singleton predicate form (e.g. `Allergy.isActive()`, from FHIRCommon) and a list-filtering form (e.g. `Allergies.active()`, from FHIRCommon):

```cql
define "Active Confirmed Allergies and Intolerances":
  "All Allergies and Intolerances".active().confirmed()
```

See [Accessing Data](https://hl7.org/fhir/uv/cql/3.0.0-202609-ballot/en/patterns.html#accessing-data) in the 3.0.0 ballot of the Using CQL With FHIR IG for further discussion (this topic is new in 3.0.0 and is not part of the published 2.0.0 version).

### Model qualifiers

Measure libraries include three models &mdash; USQualityCore, USCore, and FHIR &mdash; and the same type name can appear in more than one of them. Type names SHALL be qualified with the model name (e.g. `USQualityCore.Encounter` or `FHIR.Encounter`, not `Encounter`). An unqualified type name is resolved against all the included models, and with the current model info files it resolves to the FHIR base type rather than the US Quality Core profile, with no diagnostic; see [Seemingly Ambiguous Type References Are Allowed](knownissues.html#seemingly-ambiguous-type-references-are-allowed).

For example, the deprecated CQMCommon library declares `hospitalization()` against an unqualified `Encounter`, so its parameter is a `FHIR.Encounter`, while CQMElements declares `hospitalization()` against `USQualityCore.Encounter`. In a measure that includes both, an unqualified `[Encounter]` retrieve returns `FHIR.Encounter` values, which only the CQMCommon function accepts, so the call silently uses CQMCommon rather than CQMElements. This is one reason CQMCommon is deprecated; measures should not include it.

#### Retrieve by profile

Consider the following expression:

```cql
define "Has Heart Transplant":
  exists (
    [USQualityCore.Procedure: "Heart Transplant"] HeartTransplant
      with "Heart Failure Outpatient Encounter with History of Moderate or Severe LVSD" ModerateOrSevereLVSDHFOutpatientEncounter
        such that HeartTransplant.performed.toInterval() starts before end of ModerateOrSevereLVSDHFOutpatientEncounter.period
      where HeartTransplant.status = 'completed'
  )
```

The same logic could be expressed with a `[FHIR.Procedure: "Heart Transplant"]` retrieve, and would compile and give the same results on the same data: `code`, `status`, and `performed` are all base R4 elements, and nothing in the expression uses a US Cor or US Quality Core extension, slice, or constraint. The case for the profile is not that the logic needs it, but what the retrieve tells implementers, and how the measure fits with the shared libraries:

* **The retrieve is the data contract.** The type in a retrieve becomes the measure's data requirements: the profile, the code filter, and the elements used. "This measure needs Procedures conforming to US Quality Core, coded from Heart Transplant" is something an implementer can map and test against; `[FHIR.Procedure]` says only "some Procedure", with no must-support, binding, or cardinality behind it.
* **It ties the measure to USCDI+ Quality.** The US Quality Core profiles are the agreed set of quality data elements that systems are expected to produce. Expressing the logic in terms of them shows that the measure only uses data inside that set, which is the basis for the feasibility of the measure.
* **Types carry profile semantics.** Where a profile adds something, it is typed in the model: extensions and slices are accessible through fluent functions, and narrowed choice types and bindings are known to the translator. Logic written against the profile can use these directly and is checked at compile time; logic written against base FHIR has to reach into `extension` by URL, and mistakes only surface at run time. For example, `CQMUSQualityCoreCommon.presentOnAdmission()` is declared against `USQualityCore.Encounter.Diagnosis`, because the extension it reads is defined in the US Quality Core Encounter profile, so it cannot be called on the diagnosis of a `FHIR.Encounter`.
* **Logic does not have to test constraints the profile expresses.** For example, the US Quality Core ProcedureNotDone profile fixes `status` to `not-done`, so a `[USQualityCore.ProcedureNotDone]` retrieve does not need to test the status.
* **It is consistent with the shared libraries.** CQMConcepts, CQMElements, and CQMInferences are typed against US Quality Core, as in `"Hospitalization Encounters"(List<USQualityCore.Encounter>)` and `hospitalization(USQualityCore.Encounter)`. A profile type is a subtype of its FHIR base type, so profiled data can be passed to FHIR-typed functions, but base FHIR data cannot be passed to profile-typed functions. Measures that use profile retrieves can call both kinds of function; measures that use base FHIR retrieves can only call the FHIR-typed ones.

As a result:

* Retrieves in measure logic SHOULD use the US Quality Core profile, because the retrieve is where the data contract is stated. Where US Quality Core does not profile the data, retrieve the US Core profile (e.g. `[USCore.SmokingStatusProfile]`).
* Reusable functions SHOULD be written against the most general type they need, usually the FHIR base type, as FHIRCommon does with `FHIR.Observation` and similar parameters. This keeps the functions portable, and still callable with profiled data. Use a profile type in a function signature only when the function relies on something the profile adds.

Note that:

* **A profile retrieve returns conforming data.** It is an expectation of CQL that a retrieve of a profile type returns only instances that conform to that profile. How an evaluation environment meets that expectation is an implementation detail, but from a conformance perspective, this is what allows logic to be written against the profile type, relying on the elements, constraints, and extensions the profile defines.
* **Base FHIR is more portable.** Logic that only uses base elements runs unchanged on non-US data, or under other implementation guides. Where that portability matters for a particular artifact, base FHIR is a defensible choice.

### References

See [References in FHIR](http://hl7.org/fhir/R4/references.html#Reference)

Many elements of FHIR resources are _references_ to other resources. A reference
is always represented in one direction, from a _source_ to a _target_.

References target a resource based on its _identity_, and there are several
types of resource [identities](http://hl7.org/fhir/R4/resource.html#id) in FHIR.

The FHIRHelpers and FHIRCommon libraries include several functions for dealing with references in FHIR:

* `reference(String): Reference` - Returns a `FHIR.Reference` with the given value as the reference target
* `reference(Resource): Reference` - Returns a `FHIR.Reference` with the logical id of the given Resource as the reference target
* `references(Resource): Boolean` - Returns true if the reference is to the given Resource
* `references(String): Boolean` - Returns true if the reference is to the given id

For example, to determine whether an Observation is referencing an Encounter:

```cql
define "Encounter With Blood Pressure Observation":
  [USQualityCore.Encounter] E
    with [USCore.BloodPressureProfile] BP
      such that BP.encounter.references(E)
```

These reference functions are used throughout the patterns in this guide to establish relationships. 
Note however that references are not always populated in the source data, and establishing a temporal
relationship can often be more robust:

```cql
define "Encounter With Blood Pressure Observation":
  [USQualityCore.Encounter] E
    with [USCore.BloodPressureProfile] BP
      such that BP.effective.toInterval() during E.period
```

> NOTE: Although FHIR does provide a mechansim for business identifiers to be used for both the
source and target of a reference, this is not a common practice and should typically be avoided.
US Core in particular specifies that when [referencing](http://hl7.org/fhir/us/core/general-guidance.html#referencing-us-core-profiles) data in US Core profiles, references should include a logical id
and not a business identifier.

> NOTE: Although FHIRHelpers provides a `resolve()` function that can be used to retrieve
the resource targeted by a reference, this approach is not recommended in CQL, because CQL already has
a retrieve mechanism. Using resolve() means that implementing systems need to support multiple 
ways of accomplishing the same underlying task; as well, CQL data access layers use the retrieve syntax
in CQL as a primary optimization strategy, and the resolve() function is not likely to be understood or
used by those optimization strategies.

> NOTE: This topic is proposed for inclusion in the FHIR Patterns page of the Using CQL With FHIR implementation guide: https://jira.hl7.org/browse/FHIR-58895

### Use of terminologies

FHIR terminology-valued elements are compared in CQL using the equal (`=`), equivalent (`~`), and `in` operators. As a general rule,

* Use the equivalent operator (`~`) when comparing to a direct-reference code.
* Use the `in` operator when comparing to a value set.
* Use the equal operator (`=`) only with code-valued elements that have a required binding.

Note that `contains` has no terminological overload in the current version of CQL and should not be used with terminology-valued elements; use `includesCode()` from [FHIRCommon]({{site.data.fhir.ver.cql}}/Library-FHIRCommon.html) instead.

For quality measures, the first two rules above are backed by conformance requirements rather than style preferences:

* Value set membership testing SHOULD use the CQL terminology membership operator (`in`), rather than computing over the list of codes a value set expands to &mdash; see [Value Set Expansion](https://build.fhir.org/ig/HL7/fhir-cqm/en/using-cql.html#value-set-expansion).
* String-based membership testing SHOULD NOT be used &mdash; see [String-based Membership Testing](https://build.fhir.org/ig/HL7/fhir-cqm/en/using-cql.html#string-based-membership-testing). Given a value set named "Administrative Gender", the expression `'female' in "Administrative Gender"` is not conformant, because no code system is associated with the string `'female'`.

Direct-reference codes are declared with the code's logical identifier from the code system. That identifier SHALL NOT be a URI, and SHOULD be a code drawn from the code system &mdash; see [Codes](https://build.fhir.org/ig/HL7/fhir-cqm/en/using-cql.html#codes):

```cql
code "Venous foot pump, device (physical object)": '442023007' from "SNOMED CT"
```
### Terminology Functions

FHIRCommon includes several functions to facilitate the use of terminology-valued elements in FHIR:

* `.includesCode(code)` - Returns true if a list of CodeableConcepts contains the given code. This is the CQL 1.5 equivalent of the CQL 2.0 `~contains` operator.
* `.codeOptions()` - Returns the codeOptions value set for a CodeableConcept, if present, null otherwise. See [Negation Patterns](pattern_negation.html) for more information.

CQMConcepts adds the following functions for the negated activity extent (see [Negation Patterns](pattern_negation.html)):

* `CQMConcepts.toValueSet()` - Returns the CQL ValueSet representation for a canonical reference
* `CQMConcepts.notDoneValueSet()` - Returns the value set in the `notDoneValueSet` extension of a CodeableConcept, if present, null otherwise
* `CQMConcepts.toActivityExtent()` - Returns the _extent_ of an activity, either a CodeableConcept, or a ValueSet

> NOTE: These functions were published in USQualityCoreCommon in US Quality Core 0.5.0. Use the CQMConcepts versions; the published USQualityCoreCommon is replaced by CQMUSQualityCoreCommon, which no longer defines them. See the [Shared Library Reference](reference.html#changes-from-the-round-1-review).

> NOTE: This section has been proposed for inclusion in the 3.0.0 ballot version of the Using CQL With FHIR IG: https://jira.hl7.org/browse/FHIR-59072

### Interval Calculations

See [Interval Values](https://cql.hl7.org/02-authorsguide.html#interval-values) in the Clinical Quality Language Author's Guide for a discussion of intervals and the available operations in CQL generally.

Within FHIR specifically, interval-valued elements are common, and the following helper functions are defined in FHIRCommon to facilitate access to time-valued elements as intervals and interval components, simplifying the use of FHIR resource elements in CQL timing phrases:

* `.toInterval()` - Converts a choice of FHIR timing types to an `Interval<DateTime>`
* `.earliest()` - Converts a choice of FHIR timing types to the earliest `DateTime`
* `.latest()` - Converts a choice of FHIR timing types to the latest `DateTime`
* `.hasStart()` - Determines whether an interval has a starting boundary
* `.hasEnd()` - Determines whether an interval has an ending boundary

> KNOWN ISSUE: CQMConcepts corrects an issue with the FHIRCommon 2.0.0 `hasStart()` and `hasEnd()` functions; use `CQMConcepts.hasKnownStart()` and `CQMConcepts.hasKnownEnd()` instead. They test the boundary itself (`period.low` and `period.high`) rather than `start of` and `end of`, and return false when the boundary is null or is the minimum (or maximum) DateTime. CQMConcepts also defines `knownStart()`, which returns null for any null starting boundary, where `start of` returns the minimum DateTime for a closed null start. The correction is expected in Using CQL With FHIR 3.0.0.

> NOTE: This section has been proposed for inclusion in the 3.0.0 ballot version of the Using CQL With FHIR IG: https://jira.hl7.org/browse/FHIR-59071

### Further considerations

The following topics in the Using CQL With FHIR IG (version 2.0.0, except where marked) apply throughout these patterns and are not repeated here:

| Topic | Applies to |
|----|----|
| [Primitives]({{site.data.fhir.ver.cql}}/patterns.html#primitives) | Whether a `.value` accessor is required; under derived ModelInfo elements carry FHIR types (`Patient.birthDate` is `FHIR.date`), with FHIRHelpers supplying the conversions |
| [Choices]({{site.data.fhir.ver.cql}}/patterns.html#choices) | Elements that may take several types, such as `Condition.onset`; the `toInterval()`, `abatementInterval()`, `prevalenceInterval()`, `earliest()`, and `latest()` helpers in FHIRCommon |
| [Slices]({{site.data.fhir.ver.cql}}/patterns.html#slices) | Accessing sliced elements, such as blood pressure components via the `systolic()` and `diastolic()` fluent functions in USCoreCommon |
| [Extensions]({{site.data.fhir.ver.cql}}/patterns.html#extensions) | Reading extension values where no fluent accessor is defined; see also the Extension Index in the [Refactored Index](refactored_index.html) |
| [Missing Information]({{site.data.fhir.ver.cql}}/patterns.html#missing-information) | Null propagation, the `is true`/`is not true` predicates, and the treatment of `unknown` status codes |
| [Date, Time, and DateTime Values](https://hl7.org/fhir/uv/cql/3.0.0-202609-ballot/en/patterns.html#date-time-and-datetime-values) _(Using CQL With FHIR 3.0.0 ballot; not in 2.0.0)_ | Being explicit about comparison precision, typically `day of` |
| [Timezone and Timezone Offset Handling](https://hl7.org/fhir/uv/cql/3.0.0-202609-ballot/en/patterns.html#timezone-and-timezone-offset-handling) _(Using CQL With FHIR 3.0.0 ballot; not in 2.0.0)_ | Day-boundary calculations such as "on hospital day 2" |
| [Time-Valued Quantities]({{site.data.fhir.ver.cql}}/patterns.html#time-valued-quantities) | Calendar durations (`year`, `month`) versus UCUM definite durations (`'a'`, `'mo'`) |
| [Use of Terminologies]({{site.data.fhir.ver.cql}}/patterns.html#use-of-terminologies) | Comparing `code`, `Coding`, and `CodeableConcept` elements, including multi-cardinality and direct-reference code cases |
{: .grid}
