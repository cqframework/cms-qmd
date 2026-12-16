/*
@description: Tests for the CMSQMDCommon library
@comment: Each test expression is named `Test...` and evaluates to `true` when the test passes. `_Passed`
combines them with `and`, so it is `true` only when every test is `true`.

The tests run the CMSQMDCommon functions on the patient in context, typed as the CMSQMD CMSPatient.
The patient data is in `input/tests/Library/CMSQMDCommonTests/<patient id>/`, one folder per case.
Patient ids are GUIDs, as MADiE expects, so each case is identified by its label, the patient's given
name, which is also the patient's key identifier. The tests are case tests, `true` for any case they
don't cover.

The expected indicator codes are built from the code system declared in this library, not from
CMSQMDCommon, so that a wrong system or code would make a test fail.

`cmsTitle38VeteranStatus()` uses `singleton from` over the patient's extensions, so a patient with more
than one CMS Title 38 Veteran Status extension is a run-time error. That can't be expressed as a passing
Boolean test, so it isn't covered here.
*/
library CMSQMDCommonTests

using CMSQMD version '0.8.0-cibuild'
using USQualityCore version '0.5.0'
using USCore version '6.1.0-derived'
using FHIR version '4.0.1'

include hl7.fhir.uv.cql.FHIRHelpers version '4.0.1'
include CMSQMDCommon version '0.8.0-cibuild'

codesystem "Title 38 Veteran Status": 'http://terminology.hl7.org/CodeSystem/us-title-38-veteran-status-codes'

code "Confirmed": 'confirmed' from "Title 38 Veteran Status" display 'Confirmed'
code "Not Confirmed": 'not-confirmed' from "Title 38 Veteran Status" display 'Not Confirmed'

context Patient

/*
@description: The case label, from the patient's given name
*/
define "Case":
  First(Patient.name.given).value

/*
@description: The recorded date and time in case 01-Confirmed-Recorded
*/
define "Confirmed Recorded":
  @2026-03-12T10:30:00-07:00

/*
@description: The result of the function under test for the patient in context
*/
define "Veteran Status":
  Patient.cmsTitle38VeteranStatus()

// cmsTitle38VeteranStatus()

define TestPatientCmsTitle38VeteranStatusConfirmed:
  case "Case"
    when '01-Confirmed-Recorded' then "Veteran Status".indicator ~ "Confirmed"
      and not ("Veteran Status".indicator ~ "Not Confirmed")
    else true
  end

define TestPatientCmsTitle38VeteranStatusRecorded:
  case "Case"
    when '01-Confirmed-Recorded' then "Veteran Status".recorded = "Confirmed Recorded"
    else true
  end

define TestPatientCmsTitle38VeteranStatusNotConfirmed:
  case "Case"
    when '02-Not-Confirmed-Not-Recorded' then "Veteran Status".indicator ~ "Not Confirmed"
      and not ("Veteran Status".indicator ~ "Confirmed")
    else true
  end

define TestPatientCmsTitle38VeteranStatusNotRecorded:
  case "Case"
    when '02-Not-Confirmed-Not-Recorded' then "Veteran Status" is not null
      and "Veteran Status".recorded is null
    else true
  end

define TestPatientCmsTitle38VeteranStatusNoExtension:
  case "Case"
    when '03-No-Extension' then "Veteran Status" is null
    else true
  end

define TestPatientCmsTitle38VeteranStatusOtherExtension:
  case "Case"
    when '04-Other-Extension' then "Veteran Status" is null
      and exists (Patient.extension)
    else true
  end

define _Passed:
  TestPatientCmsTitle38VeteranStatusConfirmed
    and TestPatientCmsTitle38VeteranStatusRecorded
    and TestPatientCmsTitle38VeteranStatusNotConfirmed
    and TestPatientCmsTitle38VeteranStatusNotRecorded
    and TestPatientCmsTitle38VeteranStatusNoExtension
    and TestPatientCmsTitle38VeteranStatusOtherExtension
