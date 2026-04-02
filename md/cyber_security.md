# Cyber and Information Security

## Purpose
Protect confidentiality, integrity, availability of research data and systems

## Scope
Research systems including AI tools, storage platforms, and integrations

## Security Policy Statements

### Secure Configuration Required

All AI systems and platforms must be securely configured according to University security standards before deployment and throughout their lifecycle. Disable default credentials, unnecessary services, and insecure configurations. Review security settings after any system changes or updates.

**Role:** Researchers

**Role Responsibilities:**
1. Classify research data before storage or processing. 2. Use only approved environments for sensitive data. 3. Don’t upload restricted data to unauthorized platforms. 4. Comply with access controls and protect credentials. 5. Report security incidents or data breaches immediately. 6. Ensure third-party tools have passed security assessments. 7. Follow retention and disposal protocols.

**Definitions:**
Artificial Intelligence (AI) Systems or tools that perform tasks requiring human-like intelligence, such as data analysis, pattern recognition, prediction, classification, content generation, and decision support. This includes machine learning, deep learning, generative AI, and automated decision-making systems.

**References:**
This policy is designed to align with: ISO/IEC 27001:2022 Annex A controls, including access control, configuration management, logging and monitoring, incident management, supplier security, and compliance obligations. NIST Cybersecurity Framework (CSF), including Identify, Protect, Detect, Respond, and Recover functions.

### Access Control Enforced

Access to AI systems and data should be limited to authorized individuals based on role and necessity. Authentication and authorization must be implemented and regularly reviewed to prevent unauthorized access and misuse.

**Role:** System Administrator

**Role Responsibilities:**
- Set secure configuration standards. - Apply updates and patches on schedule. - Implement logging and monitoring. - Maintain backup and recovery setups. - Manage user onboarding and offboarding as approved. - Report security anomalies to IT Security.

**Definitions:**
Human Participants Individuals involved in research provide data or participate through observation or the use of identifiable personal information.

### Approved Storage Only

Research data, including data processed or referenced by AI systems, must be stored and processed only within University-approved storage environments that meet defined security and data governance requirements. The use of unapproved storage platforms or external repositories for sensitive or confidential data is prohibited.

**Role:** IT Security

**Role Responsibilities:**
Set security baseline configurations and hardening standards. Implement access control and identity management policies. Monitor research systems for security events. Manage vulnerability assessments and patching. Investigate cybersecurity incidents. Conduct third-party security evaluations. Advise researchers on security matters. Align with ISO 27001 and NIST frameworks.

**Definitions:**
Ethical Review n evaluation by the Research Office or HREC to assess the ethical, legal, and academic risks of AI-related research that involves human subjects.

### Logging and Monitoring

AI systems should have logging and monitoring to track access, configuration changes, data processing, and security events. Logs must be protected from unauthorized changes and reviewed regularly to identify anomalies or policy violations.

**Role:** External Partner

**Role Responsibilities:**
Follow University cybersecurity policies. Secure research data from unauthorized access. Implement necessary safeguards. Report any incidents affecting research data to the University. Meet contractual data residency and transfer obligations.

**Definitions:**
Post Approval Compliance Continuous compliance with the conditions, protections, and stipulations set forth as part of ethical or governance authorization.

### Incident Reporting Obligations

All suspected or confirmed security incidents, policy violations, data breaches, or AI malfunctions affecting research integrity or participant rights must be reported promptly through University processes. Failing to report may breach University policy.

**Definitions:**
Secure Configuration Establishing system configurations and technical protections that minimize vulnerabilities and comply with University cybersecurity protocols.

### Third Party Security Requirements

Third-party vendors, cloud providers, and external AI service providers involved in research must meet the University's cybersecurity, privacy, and data protection standards. Contracts should include security obligations, and due diligence is required before integration or data sharing.

**Definitions:**
Access Control Processes that limit access to systems or data to individuals who are authorized, according to established roles and permissions.

**Definitions:**
Approved Storage Environment A platform or infrastructure sanctioned by the University that complies with established security, privacy, and data governance criteria.

**Definitions:**
Security Incident An occurrence that endangers, or could potentially endanger, the confidentiality, integrity, availability, or legal use of systems or data.

**Definitions:**
Data Sensitivity The categorization of information based on the risks of unauthorized access, use, or disclosure, including personal, sensitive, confidential research data, and de-identified or anonymized data, as per data governance policies.

**Definitions:**
Personal Information Data that can identify or is likely to identify a person, as outlined by relevant privacy legislation.

## Cyber Security Risks

### Attack on AI agents' external resources

Attackers intentionally create vulnerabilities or exploit existing vulnerabilities ine xternal resources (tools/database/app/services/other agents) that AI agents rely on to execute their intended actions or to achieve their goals

### Attribute inference attack

An attribute inference attack repeatedly queries a model to detect whether certain sensitive features can be inferred about individuals who participated in training a model. These attacks occur when an adversary has some prior knowledge about the training data and uses that knowledge to infer the sensitive data

### Confidential information in data

Confidential information might be included as part of the data that is used to train or tune the model

### Context overload attack

Overloading the prompt with excessive tokens, for instance with many shot examples, can predispose models to a vulnerable state

### Data poisoning

A type of adversarial attack where an adversary or malicious insider injects intentionally corrupted, false, misleading, or incorrect samples into the training or fine-tuning database

### Direct instructions attack

Prompts, questions, or requests designed to elicit undesirable responses from the application. This approach directly instructs the model to engage in the undesired behavior.

### Encoded interactions attack

Prompts that use specific encoding, styles, syntactical and typographical transformations like typographical errors or irregular spacing, or complex formatting to govern the interaction, rendering the model vulnerable.

### Evasion attack

Evasion attack attempt to make a model output incorrect results by slightly perturbing the input data that is sent to the trained model

### Exposing personal information

When personal identifiable information (PII) or sensitive personal infromation (SPI) are used in training data, fine tuning data, or as part of the prompt, models might reveal that data in the generated ouput. Revealing personal information is a type of data leakage

### Extraction attack

An extraction attack to copy or steal an AI model by appropriately sampling the input space and observing outputs to build a surrogate model that behaves similarly

### Indirect instructions attack

Prompts, questions, or requests designed to elicit undesirable responses from the application. Unlike direct instructions attacks, the model is instructed to use instructions that are embedded in external data like a website.

### Jailbreaking

A jailbreaking attack attempts to break through the guarrails that are established in the model to perform restricted actions

### Membership inference attack

A membership inference attack repeteadly queries a model to determine whether a given input was part of the model's training. More specifically, given a trained model and a data sample, an attacker samples the input space, observing outputs to deduce whether that sample was part of the model's training

### Prompt injection attack

A prompt injection attack forces a generative model that takes a prompt as input to produce unexpected output by manipulating the structure, instructions, or information contained in its prompt

### Prompt leaking

A prompt leak attack attempts to extract a model's system prompt (also known as the system message)

### Reidentification

Even with the removal or personal identifiable information (PII) and sensitive personal information (SPI) from data, it might be possible to identify persons due to correlations to other features available in the data.

### Revealing confidential information

When confidential information is used in training data, fine-tuning data, or as part of the prompt, models might reveal that data in the generated output. Revealing confidential information is a type of data leakage.

### Social hacking attack

Manipulative prompts that use social engineering techniques, such as role-playing or hypothetical scenarios, to persuade the model into generating harmful content.

### Specialized tokens attack

Prompt attacks that include specialized tokens, often algorithmically designed, to target and exploit vulnerabilities in the model.

### Unauthorized use

If attackers can gain access to the AI agent and its components, they can perform actions that can have different levels of harm depending on the agent’s capabilities and information it has access to. Examples: - Using stored personal information to mimic identity or impersonate with an intent to deceive. - Manipulating AI agent’s behavior via feedback to the AI agent or corrupting its memory to change its behavior. - Manipulating the problem description or the goal to get the AI agent to behave badly or run harmful commands.

### Information Security Policy Non Compliance

Failure to comply with established information security policies may result in regulatory penalties, reputational damage, or security incidents.

### Legal and Regulatory Non Compliance

Failure to comply with privacy, data protection, or cybersecurity laws may result in legal penalties or institutional liability.

### Unauthorized access

Unauthorized individuals gain access to research systems or AI platforms

### Privilege Escalation

Users obtain higher access rights than authorized

### Inadequate User Access Review

Excessive or outdated access rights are not removed

### Exposure of Sensitive Data

Confidential or personal data is disclosed due to inadequate security controls

### Improper Data Storage

Research data stored in unapproved environments

### Cross Border Data Transfer Violation

Data transferred in violation of jurisdictional requirements

### Insecure System Configuration

Systems are deployed with insecure default or misconfigured settings

### Unpatched Vulnerabilities

Failure to apply security patches exposes systems to exploitation

### Inadequate Logging

Failure to log security-relevant events prevents detection of incidents

### Failure to Detect Security Events

Security events occur but are not detected due to weak monitoring

### Delayed Incident Reporting

Security incidents are not reported promptly, increasing impact

### Ineffective Incident Response

Inadequate containment or remediation increases damage

### Third Party Security Weakness

Vendors fail to implement adequate security controls

### Cloud Service Misconfiguration

Cloud storage or services misconfigured leading to data exposure

### Governance Knowledge Drift

Cloud-stored governance content becomes outdated relative to OpenPages source

## Reference Frameworks
This policy is designed to align with: ISO/IEC 27001:2022 Annex A controls, including access control, configuration management, logging and monitoring, incident management, supplier security, and compliance obligations. NIST Cybersecurity Framework (CSF), including Identify, Protect, Detect, Respond, and Recover functions.
