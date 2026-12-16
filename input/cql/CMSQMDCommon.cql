/*
@description: Fluent functions for the extensions defined in CMSQMD 0.8.0-cibuild
@comment: Generated from the IG's StructureDefinitions. Do not edit.
*/
library CMSQMDCommon version '0.8.0-cibuild'

using FHIR version '4.0.1'

/*
@description: Returns the [CMS Title 38 Veteran Status](http://ecqi.healthit.gov/fhir/qmd/StructureDefinition/cms-title38VeteranStatus) extension
*/
define fluent function cmsTitle38VeteranStatus(patient FHIR.Patient):
  (singleton from (patient.extension E where E.url.value = 'http://ecqi.healthit.gov/fhir/qmd/StructureDefinition/cms-title38VeteranStatus')) E
    return {
      indicator: (singleton from (E.extension S where S.url.value = 'indicator')).value as FHIR.CodeableConcept,
      recorded: (singleton from (E.extension S where S.url.value = 'recorded')).value as FHIR.dateTime
    }
