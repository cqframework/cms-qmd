# CMSQMDCommonTests test cases

Patient data for [CMSQMDCommonTests](../../../cql/CMSQMDCommonTests.cql). Run the library with the CQL
extension's **Execute CQL** command.

Patient ids (and folder names) are GUIDs, as MADiE expects. Each case is identified by its **label**,
kept in the Patient's given name and in its key identifier
(`http://madie.cms.gov/fhir/NamingSystem/patient-identifiers`). Every Patient declares the CMS Patient
profile in `meta.profile`.

## Cases

| Label | Patient id | CMS Title 38 Veteran Status extension |
| --- | --- | --- |
| `01-Confirmed-Recorded` | `9c81a796-06fd-4b35-b533-2307f394b077` | `indicator` confirmed, `recorded` 2026-03-12T10:30:00-07:00 |
| `02-Not-Confirmed-Not-Recorded` | `873a788f-3ad7-4312-b584-2f3d2f1b2513` | `indicator` not-confirmed, no `recorded` |
| `03-No-Extension` | `72465f2d-8553-4d5a-86f0-d5cd93f5fd1e` | None, and no other extensions |
| `04-Other-Extension` | `8a8968b4-ab56-44c2-b23b-d4548a883ae6` | None, but a US Core birth sex extension (near-miss) |
