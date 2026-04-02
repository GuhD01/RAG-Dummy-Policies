# Procedures

## AI Procedures

### AI Use Disclosure & Intake Procedure

**Description:**
This procedure outlines the steps required to disclose and document the use of Artificial Intelligence (AI) in university research. It establishes a standardized system to ensure transparency, accountability, and proper governance before AI is used in research.

**Procedure Text:**
- The Researcher checks if AI will be used in the research lifecycle. '- The Researcher provides the necessary details, including the purpose of AI, involvement of human participants, participant type, data type, and sensitivity, AI system or model, and involvement of external parties with the agent/chatbot to be analyzed. '- The Researcher confirms the submission’s accuracy and completeness. '- The system generates and assigns the ticket to the Ticket Analyst.

**Control:**
A governance intake requires researchers to disclose the purpose of AI, involvement of human participants, participant type, data type, and sensitivity, AI system or model, and involvement of external parties with the agent/chatbot before a research project proceeds to governance review.

**Risk:** Non disclosure

**Risk Description:**
Content might not be clearly disclosed as AI generated

**Additional Note:**
information is not complete -> false true if processed -> regulation breach

### Confidential information in data

**Risk:** Confidential information in data

**Risk Description:**
Confidential information might be included as part of the data that is used to train or tune the model

### Data privacy rights alignment

**Risk:** Data privacy rights alignment

**Risk Description:**
Existing laws could include providing data subject rights such as opt-out, right to access, and right to be forgotten.

### Exposing personal information

**Risk:** Exposing personal information

**Risk Description:**
When personal identifiable information (PII) or sensitive personal infromation (SPI) are used in training data, fine tuning data, or as part of the prompt, models might reveal that data in the generated ouput. Revealing personal information is a type of data leakage

### Lack of data transparency

**Risk:** Lack of data transparency

**Risk Description:**
Lack of data transparency is due to insufficient documentation of training or tuning dataset

### Personal information in prompt

**Risk:** Personal information in prompt

**Risk Description:**
Personal information or sensitive personal information that is included as a part of a prompt that is sent to the model

### Ethics Risk Validation & Governance Routing Procedure (AI-Enabled Research)

**Description:**
This procedure outlines how to validate ethics risk classifications for research involving Artificial Intelligence (AI) and to route submissions to the correct governance pathway. It ensures that AI's role in the research lifecycle is considered in assessing ethical risk.

**Procedure Text:**
- When research involves human participants, a governance ticket is created and assigned to the Ticket Analyst. '- The Ticket Analyst checks that all necessary elements are collected, including confirmation of participant involvement, participant type, description of research activities, and disclosure of AI use. '- The Ticket Analyst ensures that the ethics risk classification accurately reflects participant involvement and type, data sensitivity, and AI use influencing ethics risk. '- Any risk assessments or recommendations from automated tools are for guidance only and do not imply approval or rejection. '- If there are discrepancies or ambiguities, the Ticket Analyst requests clarification from the Researcher before proceeding. '- Based on the reviewed submission and ethics risk indicators, the Ticket Analyst determines if escalation is needed and whether to refer the submission to the Research Office or the Human Research Ethics Committee (HREC). '- The Ticket Analyst records the validation outcome and escalation decision in the governance system.

**Control:**
A ticket analyst review each governance ticket involving human participants to validate completeness, ethics risk consideration, and escalation requirements

**Risk:** Over or under reliance on AI agents

**Risk Description:**
Reliance, that is the willingness to accept an AI agent behavior, depends on how much a user trusts that agent and what they are using it for. Over-reliance occurs when a user puts too much trust in an AI agent, accepting an AI agent’s behavior even when it is likely undesired. Under-reliance is the opposite, where the user doesn’t trust the AI agent but should. Increasing autonomy (to take action, select, and consult resources/tools) of AI agents and the possibility of opaqueness and open-endedness increase the variability and visibility of agent behavior leading to difficulty in calibrating trust and possibly contributing to both over- and under-reliance.

### Data Governance & Privacy Assessment Procedure

**Description:**
This procedure outlines how to assess data governance, sensitivity, and storage for AI-enabled research. It ensures that data classification, storage, retention, and protection comply with University policy, while maintaining human oversight and avoiding automated decisions on research activities.

**Procedure Text:**
- When AI-driven research involves data, submissions are evaluated for data governance and privacy through a specified management process. This process assesses data type and sensitivity, proposed storage location, and collaboration or access arrangements, if needed. '- The assessment generates outcomes that may include data classification. compliance status, and the need for manual review or approval. '- If high sensitivity is identified, the submission is flagged for manual review, with no automated outcome given. '- Researchers are informed not to use the selected storage location until formal approval is granted. '- If data is classified as public or confidential and meets storage criteria, guidance on storage and retention is provided. '- The Privacy Officer reviews outcomes to validate data classification, confirm the suitability of storage locations, and identify any residency or transfer risks. '- If governance or privacy concerns cannot be addressed, the matter is escalated per University policy. '- All assessment results, guidance, and escalations are documented for audit and compliance.

**Control:**
Data used in AI enabled research is assessed and classified according to university data governance requirements prior to storage or processing

**Risk:** Data transfer restrictions

**Risk Description:**
Laws and other restrictions can limit or prohibit transferring data

### Data usage restrictions

**Risk:** Data usage restrictions

**Risk Description:**
Laws and other restrictions can limit or prohibit the use of some data for specific AI use cases

### Data usage rights restrictions

**Risk:** Data usage rights restrictions

**Risk Description:**
Terms of service, license compliance, or other IP issues may restrict the ability to use certain data for building models

### Personal information in data

**Risk:** Personal information in data

**Risk Description:**
Inclusion or presence of personal identifiable information (PII) and sensitive personal information (SPI) in the data used for training or fine tuning the model might result in unwanted disclosure of that information

### Uncertain data provenance

**Risk:** Uncertain data provenance

**Risk Description:**
Data provenance refers to tracing history of data, which includes its ownership, origin, and transformations. Without standardized and established methods for verifying where the data came from, there are no guarantees that the data is the same as the original source and has the correct usage terms.

### Data transfer restrictions

**Control:**
Data storage locations for AI enabled research involving sensitive data must be approved through the data governance workflow before use

**Risk:** Data transfer restrictions

**Risk Description:**
Laws and other restrictions can limit or prohibit transferring data

### Data usage restrictions

**Risk:** Data usage restrictions

**Risk Description:**
Laws and other restrictions can limit or prohibit the use of some data for specific AI use cases

### Data usage rights restrictions

**Risk:** Data usage rights restrictions

**Risk Description:**
Terms of service, license compliance, or other IP issues may restrict the ability to use certain data for building models

### Ethical Review & Approval Procedure (AI in Research)

**Description:**
This procedure outlines the ethical review and approval process for research involving human participants that uses Artificial Intelligence (AI). It ensures that AI is considered within human research ethics frameworks, with ethical decisions relying on human judgment and institutional oversight.

**Procedure Text:**
- When research involves human participants and requires escalation, the submission is sent for ethical review in line with the University's research ethics procedures. '- The Research Office or HREC assesses ethical factors such as participant involvement and type, data sensitivity, the extent of AI use, and impacts on participant rights and welfare. '- AI use is evaluated for ethical risk, considering transparency to participants, human oversight, potential biases, and harm from AI processes. '- Preliminary assessments from automated tools are supplementary and do not constitute ethical approval. '- The Research Office or HREC determines whether the research may proceed, additional conditions are necessary, or more information is needed. '- Ethical approval decisions are made by authorized University bodies and communicated to the Researcher. '- If approval is granted with conditions, the Researcher must maintain the required safeguards. '- Ethical approval outcomes are documented for audit and compliance.

**Control:**
Research projects involving human participants and AI use must undergo ethics review by the Research Office or HREC prior to commencement

**Risk:** AI enabled research ethically unapproved

**Risk Description:**
Research that uses AI and involves human participants does not obtain ethics approval, can harm individuals and does not comply with regulatory standards.

### Monitoring, Review & Incident Management Procedure

**Description:**
This procedure outlines the process for ongoing oversight and incident management of research involving Artificial Intelligence (AI). It ensures that approved research adheres to ethical, data governance, and policy standards throughout its lifecycle and promptly addresses any incidents or deviations.

**Procedure Text:**
- AI research activities are continuously monitored to ensure compliance with ethical standards, data governance, and University policies. Researchers are responsible for overseeing AI use and identifying significant changes in AI applications, alterations in data type or sensitivity, shifts in participant involvement, or unforeseen impacts from AI processes. '- Upon identifying a significant change, researchers must notify the University through the appropriate governance mechanism. '- AI-related incidents or non-compliance are identified through researcher self-reporting, monitoring, or review of governance records. '- Examples of incidents include unauthorized use of AI tools, misuse of sensitive data, errors or biases in AI outputs, and exceeding the scope of approved AI use. '- Incidents are recorded and assessed for responses, with necessary escalations following University procedures. '- Corrective actions are implemented and monitored for effectiveness. '- Outcomes of monitoring and incident assessments are documented for audit and improvement. '- Periodic reviews ensure the effectiveness of AI governance controls and identify the need for updates.

**Control:**
AI related incidents or non compliance events are reported and managed through the governance system

**Risk:** Unidentified AI incidents

**Risk Description:**
Unidentified incidents involving AI that lead to prolonged damage

### Non compliance of post ethic approval in AI enabled research

**Control:**
Approved AI enabled research projects are monitored to ensure continued compliance with ethics conditions and data governance requirements

**Risk:** Non compliance of post ethic approval in AI enabled research

**Risk Description:**
AI-driven research violates ethical standards or data governance rules post-approval, causing participant harm, privacy violations, or institutional non-compliance.

## Cybersecurity Procedures

### Secure Configuration Proceduere

**Description:**
This procedure establishes requirements for securely configuring research systems, AI tools, governance platforms, and supporting infrastructure to protect against unauthorized access, vulnerabilities, and misconfiguration risks

**Procedure Text:**
All research-related systems, AI tools, and governance platforms must be configured in accordance with University baseline security standards prior to deployment. Default credentials, unnecessary accounts, and unused services must be disabled or removed before systems are placed into operation. Security patches and updates must be applied in accordance with the University patch management schedule. Configuration changes must follow established change management processes and be documented appropriately. Security configurations must be reviewed after significant system updates, integration changes, or architectural modifications. Any deviations from secure configuration standards must be formally approved and documented.

**Control:**
Secure Baseline Configuration: All research systems and AI platforms must be configured in accordance with approved University security baseline standards prior to deployment.

**Risk:** Insecure System Configuration

**Risk Description:**
Systems are deployed with insecure default or misconfigured settings

### Unpatched Vulnerabilities

**Control:**
Patch and Update Management: Security patches and updates for research systems must be applied within defined timelines.

**Risk:** Unpatched Vulnerabilities

**Risk Description:**
Failure to apply security patches exposes systems to exploitation

### Insecure System Configuration

**Control:**
Configuration Change Review: Significant configuration changes to research systems must be documented and reviewed under change management processes.

**Risk:** Insecure System Configuration

**Risk Description:**
Systems are deployed with insecure default or misconfigured settings

### Cloud Service Misconfiguration

**Risk:** Cloud Service Misconfiguration

**Risk Description:**
Cloud storage or services misconfigured leading to data exposure

### Access Control and Identity Management Procedure

**Description:**
This procedure ensures that access to research systems, AI services, and governance platforms is restricted to authorized individuals based on role, responsibility, and least-privilege principles.

**Procedure Text:**
Access to research systems and AI tools requires formal approval from the system owner. Access rights should follow the principle of least privilege. Multi-factor authentication must be enabled when technically possible and required. Privileged access must be controlled and reviewed regularly. User access should be reviewed periodically and revoked after role changes, project completion, or departure. Shared accounts are not permitted unless formally approved and documented.

**Control:**
Formal Access Authorization: Access to research systems and AI tools must require documented approval by the designated system owner.

**Risk:** Unauthorized access

**Risk Description:**
Unauthorized individuals gain access to research systems or AI platforms

### Privilege Escalation

**Risk:** Privilege Escalation

**Risk Description:**
Users obtain higher access rights than authorized

### Legal and Regulatory Non Compliance

**Risk:** Legal and Regulatory Non Compliance

**Risk Description:**
Failure to comply with privacy, data protection, or cybersecurity laws may result in legal penalties or institutional liability.

### Information Security Policy Non Compliance

**Risk:** Information Security Policy Non Compliance

**Risk Description:**
Failure to comply with established information security policies may result in regulatory penalties, reputational damage, or security incidents.

### Inadequate User Access Review

**Control:**
Periodic Access Review: User access rights to research systems must be reviewed at defined intervals.

**Risk:** Inadequate User Access Review

**Risk Description:**
Excessive or outdated access rights are not removed

### Unauthorized access

**Control:**
Privileged Access Restriction: Administrative or privileged access must be restricted and separately monitored.

**Risk:** Unauthorized access

**Risk Description:**
Unauthorized individuals gain access to research systems or AI platforms

### Privilege Escalation

**Risk:** Privilege Escalation

**Risk Description:**
Users obtain higher access rights than authorized

### Information Security Policy Non Compliance

**Risk:** Information Security Policy Non Compliance

**Risk Description:**
Failure to comply with established information security policies may result in regulatory penalties, reputational damage, or security incidents.

### Legal and Regulatory Non Compliance

**Risk:** Legal and Regulatory Non Compliance

**Risk Description:**
Failure to comply with privacy, data protection, or cybersecurity laws may result in legal penalties or institutional liability.

### Data Storage and Handling Procedure

**Description:**
This procedure defines requirements for the secure storage, processing, and transfer of research data, including data used in AI-enabled research activities.

**Procedure Text:**
Research data must be classified by University sensitivity standards before storage or processing. Sensitive data should only be stored in approved environments. Using external cloud or AI platforms for processing requires a security and privacy assessment. Cross-border data transfers must comply with legal requirements. Data retention and deletion must follow University schedules. Uploading sensitive data to unapproved AI systems is prohibited.

**Control:**
Data Classification Requirement: Research data must be classified according to University data sensitivity standards before storage or processing.

**Risk:** Improper Data Storage

**Risk Description:**
Research data stored in unapproved environments

### Improper Data Storage

**Control:**
Approved Storage Enforcement: Sensitive research data must be stored only within approved storage environments.

**Risk:** Improper Data Storage

**Risk Description:**
Research data stored in unapproved environments

### Exposure of Sensitive Data

**Risk:** Exposure of Sensitive Data

**Risk Description:**
Confidential or personal data is disclosed due to inadequate security controls

### Information Security Policy Non Compliance

**Risk:** Information Security Policy Non Compliance

**Risk Description:**
Failure to comply with established information security policies may result in regulatory penalties, reputational damage, or security incidents.

### Legal and Regulatory Non Compliance

**Risk:** Legal and Regulatory Non Compliance

**Risk Description:**
Failure to comply with privacy, data protection, or cybersecurity laws may result in legal penalties or institutional liability.

### Cross Border Data Transfer Violation

**Control:**
External Platform Assessment: Use of third-party AI or cloud platforms for research data processing must undergo security and privacy assessment prior to use.

**Risk:** Cross Border Data Transfer Violation

**Risk Description:**
Data transferred in violation of jurisdictional requirements

### Improper Data Storage

**Risk:** Improper Data Storage

**Risk Description:**
Research data stored in unapproved environments

### Exposure of Sensitive Data

**Risk:** Exposure of Sensitive Data

**Risk Description:**
Confidential or personal data is disclosed due to inadequate security controls

### Logging and Monitoring Procedure

**Description:**
This procedure establishes requirements for logging, monitoring, and detection of unauthorized activity or security anomalies affecting research systems and AI platforms.

**Procedure Text:**
Research systems and AI platforms must log access events, configuration changes, and security activities. Logs should be protected from unauthorized changes or deletions. Monitoring systems must detect anomalies and suspicious activities. Periodic reviews of logs should follow defined schedules. Significant anomalies or security incidents must be promptly reported to IT Security. Logging settings should be periodically assessed for completeness and effectiveness.

**Control:**
Logging Enabled: Research systems and AI platforms must maintain logging of access and security-relevant events.

**Risk:** Inadequate Logging

**Risk Description:**
Failure to log security-relevant events prevents detection of incidents

### Failure to Detect Security Events

**Control:**
Log Protection: Logs must be protected from unauthorized modification or deletion.

**Risk:** Failure to Detect Security Events

**Risk Description:**
Security events occur but are not detected due to weak monitoring

### Ineffective Incident Response

**Control:**
Monitoring and Escalation: Detected anomalies or suspicious activities must be escalated to IT Security in accordance with defined protocols.

**Risk:** Ineffective Incident Response

**Risk Description:**
Inadequate containment or remediation increases damage

### Security Incident Management Procedure

**Description:**
This procedure defines the process for identifying, reporting, assessing, and responding to cybersecurity incidents affecting research systems, AI services, or research data.

**Procedure Text:**
Any suspected or confirmed security incident involving research systems or data must be reported immediately. IT Security will assess the severity and impact of the incident. Containment measures should be implemented as needed. A root cause analysis is required for significant incidents. Affected stakeholders must be notified as per legal requirements. Lessons learned should be documented to improve security controls.

**Control:**
Mandatory: All suspected security incidents affecting research systems or AI tools must be reported through established channels.

**Risk:** Ineffective Incident Response

**Risk Description:**
Inadequate containment or remediation increases damage

### Delayed Incident Reporting

**Risk:** Delayed Incident Reporting

**Risk Description:**
Security incidents are not reported promptly, increasing impact

### Ineffective Incident Response

**Control:**
Incident Response Process: Reported security incidents must undergo formal assessment and response procedures.

**Risk:** Ineffective Incident Response

**Risk Description:**
Inadequate containment or remediation increases damage

### Legal and Regulatory Non Compliance

**Risk:** Legal and Regulatory Non Compliance

**Risk Description:**
Failure to comply with privacy, data protection, or cybersecurity laws may result in legal penalties or institutional liability.

### Ineffective Incident Response

**Control:**
Post Incident Review: Significant incidents must include documented root cause analysis and corrective action tracking.

**Risk:** Ineffective Incident Response

**Risk Description:**
Inadequate containment or remediation increases damage

### Third Party Security Assessment Procedure

**Description:**
This procedure establishes requirements for assessing and managing cybersecurity risks associated with third-party vendors, cloud providers, and external AI service providers used in research activities.

**Procedure Text:**
A security due diligence evaluation is essential before engaging with any third-party or cloud-based AI service provider. Contracts must cover data protection, confidentiality, and security obligations. Data residency, transfer, and compliance issues should be assessed before integration. Third-party access to University systems should be minimized. Vendor security posture should be periodically reassessed. Document and address third-party security risks before continued use.

**Control:**
Vendor Due Diligence: External AI or cloud service providers must complete a security assessment before collaborating.

**Risk:** Cloud Service Misconfiguration

**Risk Description:**
Cloud storage or services misconfigured leading to data exposure

### Governance Knowledge Drift

**Risk:** Governance Knowledge Drift

**Risk Description:**
Cloud-stored governance content becomes outdated relative to OpenPages source

### Third Party Security Weakness

**Control:**
Contractual Security Requirements: Security and data protection obligations must be included in contracts with external providers.

**Risk:** Third Party Security Weakness

**Risk Description:**
Vendors fail to implement adequate security controls

### Third Party Security Weakness

**Control:**
Ongoing Vendor Review: Security posture of critical third-party providers must be periodically reassessed.

**Risk:** Third Party Security Weakness

**Risk Description:**
Vendors fail to implement adequate security controls
