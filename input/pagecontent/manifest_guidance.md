{:toc}

{: #CMS-Manifest-Guidance}

CMS dQMs use manifest capabilities to define terminology packages for the measure specifications developed during each annual update. CMS follows guidance in the manifest section of the [QM IG](https://hl7.org/fhir/uv/cqm/measure-conformance.html#manifest). Manifests used for CMS development SHALL conform to the [CRMI Manifest Library](https://hl7.org/fhir/uv/crmi/STU1/StructureDefinition-crmi-manifestlibrary.html) profile. 

### CMS Manifest Creation

A manifest is a Library with type `asset-collection` that lists a set of measures and pins the version of every
artifact they depend on. To test or evaluate the measures, a system uses expansions of their value sets with the code system
and value set versions the manifest pins. During testing, the manifest is the "final draft" manifest described in
the [testing](https://hl7.org/fhir/uv/cqm/en/measure-conformance.html#testing) section of the QM IG. The
[testing manifests](https://build.fhir.org/ig/cqframework/dqm-content-cms-2027/terminology.html#manifest) of the
2027 dQM content IG follow this guidance.

A manifest has these parts:

* **The measures.** Each measure is a `relatedArtifact` of type `composed-of`, with the measure's canonical and
  version (`url|version`).
* **The dependencies.** Every library, value set and code system the measures depend on is a `relatedArtifact`
  of type `depends-on`, with its canonical and the pinned version. Take a measure's dependencies from its effective
  data requirements: the Library its
  [crmi-effectiveDataRequirements](https://hl7.org/fhir/uv/crmi/StructureDefinition-crmi-effectiveDataRequirements.html)
  extension names. They list what the expressions the measure evaluates use. A list built from the libraries'
  declarations also includes value sets and libraries that no evaluated expression uses. Add to them:
  * the measure's primary library, which the effective data requirements don't list;
  * each value set that a grouping value set includes or excludes (from the grouping value set's
    `compose.include.valueSet` and `compose.exclude.valueSet`), followed recursively;
  * each code system that a value set's definition includes or excludes.
* **The sources of each dependency.** A
  [crmi-referenceSource](https://hl7.org/fhir/uv/crmi/StructureDefinition-crmi-referenceSource.html) extension on
  each dependency names an artifact that references it:
  * For a dependency of a measure, the `artifact` is the measure's `url|version` and the `path` is `library`,
    because a measure reaches its dependencies through its primary library.
  * For a value set that a grouping value set includes, the `artifact` is the grouping value set's `url|version`
    and the `path` is `compose.include.valueSet` (`compose.exclude.valueSet` for an exclude).

  These value set entries record what each grouping value set is made of. An expansion needs that to pin the
  members' versions (see [NLM Manifest Guidance](#nlm-manifest-guidance)).
* **The expansion parameters.** A contained Parameters resource, which the
  [cqf-expansionParameters](https://hl7.org/fhir/extensions/StructureDefinition-cqf-expansionParameters.html)
  extension references, gives the versions to expand with:
  * a `system-version` for each code system the value sets use, as `url|version`;
  * a `default-valueset-version` for each value set, as `url|version`.

  A value set that VSAC doesn't have can't be pinned, so its `depends-on` entry has no version.

### NLM Manifest Guidance

The Value Set Authority Center (VSAC) expands value sets through its FHIR API, at `https://cts.nlm.nih.gov/fhir`.
The API requires a UMLS license and a VSAC API key, sent as HTTP basic authentication with the user name `apikey`
and the key as the password. How to request an expansion depends on whether VSAC has the manifest.

#### When VSAC has the manifest

VSAC's `$expand` takes a `manifest` parameter, which works only for a manifest VSAC has. Pass the manifest's URL,
and VSAC expands the value set with the code system and value set versions the manifest pins:

```
GET https://cts.nlm.nih.gov/fhir/ValueSet/[oid]/$expand
    ?manifest=[manifest url]
    &count=1000&offset=[offset]
```

Page through the results with `count` and `offset` as described below.

#### When VSAC doesn't have the manifest

VSAC can't take a manifest it doesn't have as a parameter. Instead, expand each value set the manifest pins, passing
the manifest's versions as parameters:

```
GET https://cts.nlm.nih.gov/fhir/ValueSet/[oid]/$expand
    ?valueSetVersion=[version]
    &system-version=[code system url]|[version]
    &canonicalVersion=[member value set url]|[version]
    &count=1000&offset=[offset]
```

* **`valueSetVersion`:** the version the manifest's `default-valueset-version` parameter gives for the value set.
  A version VSAC doesn't have returns 404.
* **`system-version`:** one for each of the manifest's `system-version` parameters. Code systems not pinned
  expand at VSAC's default version.
* **`canonicalVersion`:** for a grouping value set, one for each value set it is made of, at the version the
  manifest's `default-valueset-version` gives. The members are the value set dependencies whose
  `crmi-referenceSource` names the grouping value set; follow them recursively if a member is itself a grouping
  value set. VSAC returns HTTP 400 for `default-valueset-version`, so the versions go in `canonicalVersion`.
  Without them, VSAC expands the members at their latest versions, whatever the manifest pins. Passing only the
  members' versions, not every value set version in the manifest, keeps the request short.
* **`count` and `offset`:** VSAC returns at most 1000 codes per request. Request pages from offset 0 until the
  codes received reach the expansion's `total`, and combine them. A single page holds only the first 1000 codes.
  Tests run against an expansion cut off this way can fail for data that is correct.

VSAC content is licensed, so complete expansions can't be published in an implementation guide or a public
repository. Retrieve them with your own API key where they are used.

