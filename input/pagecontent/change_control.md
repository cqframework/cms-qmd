The change control process establishes a structured approach for submitting, evaluating, approving, and implementing changes to the CMS QMD IG. This process supports consistent assessment of proposed changes, coordination with impacted stakeholders, and traceability from the initial change request through publication.



### Change Control Process
#### Initiating a change request
1. Submit a change request through the [CQL Issue Tracker (CQLIT)](https://oncprojectracking.healthit.gov/support/projects/CQLIT/summary) in ONC Jira.
* Select "Change Request" as the issue type.
2. Include sufficient information to support evaluation of the request, as applicable:
  * Description of the issue or proposed change.
  * Rationale for the requested change.
  * Impacted guidance, artifacts, or standards versions.
  * Known implementation impacts or timeline considerations.
  * References to related issues or supporting documentation.


#### Impact Assessment
1. The CMS standards development and maintenance team will perform an initial review of the change request.
2. Additional information may be requested through the Jira issue to support evaluation.
3. The assessment may include consideration of:
  * Alignment with applicable standards and CMS requirements.
  * Technical feasibility.
  * Impact on measure development, authoring tools, and downstream systems.
  * Dependencies on other standards, implementation guides, or planned updates.
  * Implementation and publication timelines.
4. The CMS standards development and maintenance team will identify impacted stakeholders and develop proposed solutions, as appropriate.


#### Community Vetting & Approval
1. The CMS standards development and maintenance team will coordinate stakeholder review and facilitate vetting of proposed changes, as appropriate.
2. Relevant discussions, identified impacts, concerns, and recommendations will be documented in the Jira issue.
3. CMS has final decision-making authority regarding proposed changes to the CMS QMD IG.
4. The disposition of the change request will be documented in the Jira issue.
   * Approved requests will identify the planned implementation timeframe or target IG version, when known.
   * Rejected or deferred requests will include the rationale for the decision.


### Applying Updates
1. Approved changes will be incorporated into the CMS QMD IG GitHub repository.
2. GitHub commits and pull requests associated with the change will reference the corresponding CQLIT issue identifier to support traceability.
3. Implemented changes will be documented in the Changes section of the IG.
4. Updates will be reviewed in an IG build prior to publication to confirm that the approved changes have been implemented as intended.


### Versioning
The CMS QMD IG uses major, minor, and patch version increments to distinguish the nature and scope of updates.

* **Major version:** Updates to foundational standards or dependencies, such as the QM IG or CRMI IG.
* **Minor version:** New or updated guidance and other non-breaking changes.
* **Patch version:** Corrections that do not substantively change requirements or guidance, such as formatting or typographical corrections.

 
### Publication
The publication process for the CMS QMD IG is under development.


### Communication
The CMS standards development and maintenance team will coordinate communication to stakeholders regarding the availability of new versions of the CMS QMD IG.


 
