/*
Example logic for the MADiE Measure and CMS Publishable Measure examples
(input/examples). Illustrative only: the shared libraries the guide documents are developed in
https://github.com/cqframework/dqm-content-cms-2026. The IG loads this file into the
Library through the path-binary parameter.
*/
library ExampleProportionMeasure

using CMSQMD version '0.8.0-cibuild'
using USQualityCore version '0.5.0'
using USCore version '6.1.0-derived'
using FHIR version '4.0.1'

include hl7.fhir.uv.cql.FHIRHelpers version '4.0.1'
include CMSQMDCommon version '0.8.0-cibuild'

parameter "Measurement Period" Interval<DateTime>

context Patient

define "Initial Population":
  AgeInYearsAt(date from end of "Measurement Period") >= 18

define "Denominator":
  "Initial Population"

define "Numerator":
  exists [USQualityCore.Encounter] E
    where E.status = 'finished'
      and E.period during "Measurement Period"

/*
@description: Supplemental data element: whether the patient's status as a Veteran, as defined in
Title 38 of the United States Code, is confirmed, from the CMS Title 38 Veteran Status extension
*/
define "SDE Title 38 Veteran Status":
  Patient.cmsTitle38VeteranStatus().indicator
