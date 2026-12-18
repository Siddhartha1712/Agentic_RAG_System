# Nexora Technologies Pvt. Ltd. - IT Handbook

## 1. Document Information

- Document ID: NXT-IT-HB-001
- Version: 1.0
- Effective Date: December 1, 2026
- Department: Information Technology
- Document Owner: Head of IT
- Classification: Internal Use Only
- Review Cycle: Annually
- Applicability: All employees, interns, and contractors.

> This handbook belongs to a fictional company and is intended for educational and RAG application testing purposes.

## 2. Company Overview

Nexora Technologies Pvt. Ltd. is a technology company specializing in Artificial Intelligence, Machine Learning, Cloud Computing, Data Analytics, and Enterprise Software Development.

- Headquarters: Bengaluru, Karnataka, India.
- Established: 2016.
- Total Employees: 1,250.
- Branch Offices: Hyderabad, Pune, Chennai, and Kochi.
- Working Days: Monday to Friday.
- Working Hours: 9:00 AM to 6:00 PM IST.

## 3. Employee IT Onboarding

Policy ID: NXT-IT-101

All new employees receive corporate accounts within two working days before their joining date.

- Corporate email and Microsoft 365 accounts.
- VPN and internal portal access.
- Department-specific software access.
- Company-issued laptop and accessories.
- Corporate email format: firstname.lastname@nexora.example.

Employees must complete mandatory cybersecurity training within seven calendar days of joining. Additional application access requires reporting manager approval.

## 4. Hardware and Equipment Policy

Policy ID: NXT-IT-102

### 4.1 Standard Hardware Allocation

| Employee Role | RAM | Storage |
|---|---|---|
| General Employee | 16 GB | 512 GB SSD |
| Software Engineer | 32 GB | 1 TB SSD |
| AI/ML Engineer | 64 GB | 1 TB SSD |
| Data Scientist | 32 GB | 1 TB SSD |
| Intern | 16 GB | 256 GB SSD |

### 4.2 Equipment Rules

- Company laptops are replaced after 36 months.
- Desktop computers are replaced after 48 months.
- Lost or stolen equipment must be reported within one hour.
- Equipment requests above INR 10,000 require IT department approval.
- Equipment requests above INR 50,000 additionally require Finance approval.
- All company equipment must be returned during offboarding.

## 5. Password and Authentication Policy

Policy ID: NXT-SEC-201

- Passwords must contain at least 14 characters.
- Passwords must not contain employee names or identification numbers.
- Employees cannot reuse their previous 10 passwords.
- Accounts are locked after five unsuccessful login attempts.
- Account lockout duration is 30 minutes.
- Multi-factor authentication is mandatory for email, VPN, cloud, and production systems.
- Passwords must be stored using the approved corporate password manager.
- Sharing corporate credentials is strictly prohibited.

## 6. VPN and Remote Access Policy

Policy ID: NXT-IT-103

Employees working remotely must use the company-approved VPN to access internal applications.

- VPN sessions expire after eight hours.
- Inactive VPN sessions disconnect after 30 minutes.
- Personal devices require IT approval before accessing internal systems.
- Public Wi-Fi must not be used to access confidential data without a VPN.
- International remote access requires approval five working days before travel.
- Employees must maintain active antivirus and endpoint protection software.

## 7. Software Installation Policy

Policy ID: NXT-IT-104

Approved software includes Microsoft 365, Microsoft Teams, Visual Studio Code, Python, Git, Docker Desktop, Postman, and Google Chrome.

- Employees do not receive administrator privileges by default.
- Additional software requires an IT Service Desk request.
- Standard software requests are processed within two working days.
- Paid software requests may take up to five working days.
- Pirated software and unauthorized remote-access tools are prohibited.
- Software processing confidential information requires security approval.

## 8. IT Support and Service Level Agreement

Policy ID: NXT-IT-105

The IT Service Desk operates Monday to Friday from 8:00 AM to 8:00 PM IST. Critical incident support is available 24/7.

- Support Email: it-support@nexora.example
- Helpdesk Portal: https://helpdesk.nexora.example
- Internal Extension: 4000

| Priority | Description | Response Time | Target Resolution |
|---|---|---|---|
| P1 | Critical production outage | 15 minutes | 4 hours |
| P2 | Multiple users affected | 30 minutes | 8 hours |
| P3 | Individual technical issue | 2 working hours | 24 working hours |
| P4 | General service request | 4 working hours | 3 working days |

Unresolved tickets may be escalated to the IT Operations Manager.

## 9. Data Security and Classification

Policy ID: NXT-SEC-202

| Classification | Description |
|---|---|
| Public | Information approved for public distribution |
| Internal | Company policies and internal documentation |
| Confidential | Customer information and financial records |
| Restricted | Credentials, encryption keys, and sensitive personal records |

Confidential and restricted information must be encrypted during storage and transmission.

External sharing of confidential information requires approval from the data owner and Cybersecurity Team. Employees must not transfer company data to personal email or cloud storage accounts.

## 10. Data Backup and Disaster Recovery

Policy ID: NXT-IT-106

| System | Backup Frequency | Retention Period |
|---|---|---|
| Production Database | Every 4 hours | 90 days |
| Development Database | Daily | 30 days |
| File Servers | Daily | 180 days |
| Source Code Repository | Daily | 365 days |

- Critical system Recovery Time Objective (RTO): 4 hours.
- Critical system Recovery Point Objective (RPO): 4 hours.
- Backup restoration tests are conducted quarterly.
- Disaster recovery simulations are conducted twice annually.

## 11. Cloud Computing Policy

Policy ID: NXT-CLOUD-301

Approved cloud providers are AWS, Microsoft Azure, and Google Cloud Platform.

| Monthly Cloud Expenditure | Required Approval |
|---|---|
| Up to INR 10,000 | Reporting Manager |
| INR 10,001 to INR 50,000 | Department Head |
| INR 50,001 to INR 2,00,000 | IT Director |
| Above INR 2,00,000 | CTO and Finance Department |

Personal cloud accounts must not be used for company projects. Unused development resources must be reviewed after 14 consecutive days of inactivity.

## 12. Software Development and Deployment

Policy ID: NXT-DEV-401

- All source code must be stored in approved enterprise Git repositories.
- Direct commits to the main branch are prohibited.
- Pull requests require approval from at least two reviewers.
- Minimum unit test coverage is 80 percent.
- API keys and passwords must not be committed to repositories.
- Applications must pass development, testing, and staging before production.
- Production deployments occur on Tuesdays and Thursdays between 7:00 PM and 10:00 PM IST.
- Emergency deployments require approval from the Incident Manager and application owner.
- Deployments with error rates above 5 percent require immediate rollback evaluation.

## 13. Artificial Intelligence Usage Policy

Policy ID: NXT-AI-501

Employees may use approved AI tools for coding, documentation, summarization, data analysis, and research.

- Confidential customer data must not be uploaded to unauthorized AI platforms.
- AI-generated code requires human review before deployment.
- AI applications must implement guardrails, audit logging, and access controls.
- RAG applications must provide citations and avoid unsupported answers.
- AI agents must not execute unauthorized production changes.
- Model training using customer data requires formal authorization.
- Minimum RAG faithfulness score: 90 percent.
- Minimum citation accuracy: 90 percent.
- Minimum guardrail effectiveness: 95 percent.

## 14. Security Incident Reporting

Policy ID: NXT-SEC-203

| Incident | Reporting Deadline |
|---|---|
| Lost or stolen laptop | 1 hour |
| Phishing email | 30 minutes |
| Data breach | 15 minutes |
| Credential exposure | 15 minutes |
| Malware infection | 30 minutes |

Security incidents must be reported to security@nexora.example or internal extension 4999. Employees must preserve relevant evidence and cooperate with security investigations.

## 15. IT Offboarding and Policy Exceptions

Policy ID: NXT-IT-107

All employee accounts must be disabled at the end of the employee's final working day. Company equipment, access cards, and authorized business documents must be returned.

Temporary system access is valid for a maximum of 30 calendar days. Standard access permissions are reviewed quarterly, while privileged permissions are reviewed monthly.

Any exception to this handbook requires written approval from the Head of IT and the relevant policy owner. Security-related exceptions additionally require Cybersecurity Team approval.

---

**End of Document**