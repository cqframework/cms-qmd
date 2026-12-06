{:toc}

## Summary
The Centers for Medicare & Medicaid Services (CMS) Fast Healthcare Interoperability Resources (FHIR) Quality Measure Development Implementation Guide (CMS QMD IG) is designed to support the standardization of CMS quality measure development.
  
This guide provides a comprehensive framework for representing CMS digital quality measures (dQMs) using FHIR-based standards. It is informed by and builds upon foundational work of Health Level 7 (HL7) such as the FHIR Clinical Reasoning Module and Quality Measure Implementation Guide. Best practices, patterns, and conventions developed through the CMS dQM community are defined here to enable efficient and consistent measure development to meet CMS-specific requirements.   

This IG serves as the authoritative source of guidance and conformance requirements for the development of CMS dQMs.

## Dependencies

This guide depends on the following packages.

{% include dependency-table.xhtml %}

## Expansion Parameters

US Quality Core 0.5.0 brings in US Core 7.0.0 alongside 6.1.0, through its dependency on the US CQL 2.0.0 ballot. The [manifest](Parameters-manifest.html) resolves the US Core references that the CMS Patient profile inherits without a version to US Core 6.1.0.

{% include expansion-params.xhtml %}

## Cross Version Analysis

{% include cross-version-analysis.xhtml %}

## Global Profiles

{% include globals-table.xhtml %}

## Intellectual Property Considerations

{% include ip-statements.xhtml %}
