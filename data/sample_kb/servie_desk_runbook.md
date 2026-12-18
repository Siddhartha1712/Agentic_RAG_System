# Nexora Technologies Pvt. Ltd. - IT Service Desk Runbook

## 1. Document Information

- Document ID: NXT-IT-RB-001
- Version: 1.0
- Effective Date: December 1, 2026
- Department: IT Operations
- Document Owner: IT Service Desk Manager
- Classification: Internal Use Only
- Review Cycle: Every 6 months

> This runbook belongs to a fictional company and is intended for educational and RAG application testing purposes.

## 2. Purpose

This runbook provides standardized troubleshooting procedures, incident management guidelines, escalation procedures, and operational instructions for the IT Service Desk at Nexora Technologies.

All service desk engineers must follow these procedures when handling employee technical issues and service requests.

## 3. Service Desk Operating Hours

- Standard Support: Monday to Friday, 8:00 AM to 8:00 PM IST.
- Critical Incident Support: 24 hours a day, 7 days a week.
- Support Email: it-support@nexora.example
- Helpdesk Portal: https://helpdesk.nexora.example
- Internal Extension: 4000
- Security Emergency Extension: 4999

## 4. Incident Priority and SLA

| Priority | Description | Response Time | Target Resolution |
|---|---|---|---|
| P1 | Critical production outage | 15 minutes | 4 hours |
| P2 | Multiple employees affected | 30 minutes | 8 hours |
| P3 | Individual employee issue | 2 working hours | 24 working hours |
| P4 | General service request | 4 working hours | 3 working days |

P1 and P2 incidents must be handled continuously until service stabilization. P3 and P4 tickets are handled during standard support hours.

## 5. Ticket Management Workflow

Every service desk ticket must follow the following lifecycle:

1. Open
2. Assigned
3. In Progress
4. Pending User or Vendor
5. Resolved
6. Closed

Each ticket must contain the employee ID, issue description, affected system, priority, troubleshooting history, assigned engineer, and resolution details.

Resolved tickets are automatically closed after three working days if the employee does not report further issues.

## 6. Password Reset Procedure

Runbook ID: RB-101

### Symptoms

- Employee cannot log in.
- Forgotten corporate password.
- Password authentication failure.

### Troubleshooting Steps

1. Verify the employee's identity using the approved identity verification process.
2. Check the account status in the identity management portal.
3. Determine whether the account is locked or disabled.
4. Initiate the approved password reset workflow.
5. Require the employee to create a new password.
6. Verify successful login and MFA authentication.

Minimum password length is 14 characters. Employees cannot reuse their previous 10 passwords.

Expected Resolution Time: 15 minutes.

Escalation Team: Identity and Access Management.

## 7. Account Lockout Procedure

Runbook ID: RB-102

Corporate accounts are locked after five consecutive unsuccessful login attempts for a duration of 30 minutes.

### Troubleshooting Steps

1. Verify the employee's identity.
2. Review recent authentication failures.
3. Check for expired credentials or suspicious login activity.
4. Unlock the account using the authorized administration portal.
5. Ask the employee to verify successful authentication.
6. Document the cause and resolution.

Repeated account lockouts occurring more than three times within 24 hours must be escalated to the Cybersecurity Team.

Expected Resolution Time: 20 minutes.

## 8. VPN Connectivity Troubleshooting

Runbook ID: RB-103

### Common Symptoms

- VPN connection timeout.
- Authentication failure.
- Unable to access internal applications.
- Frequent VPN disconnections.

### Troubleshooting Steps

1. Verify the employee's internet connectivity.
2. Confirm that the VPN client is updated.
3. Verify corporate account and MFA status.
4. Check the device's endpoint security compliance.
5. Restart the approved VPN client.
6. Check the internal VPN service status.
7. Attempt reconnection and verify application access.

VPN sessions expire after eight hours. Inactive sessions disconnect after 30 minutes.

Expected Resolution Time: 30 minutes.

Escalation Team: Network Infrastructure Team.

## 9. Corporate Email Troubleshooting

Runbook ID: RB-104

### Troubleshooting Steps

1. Verify internet connectivity.
2. Check corporate account status.
3. Verify mailbox storage availability.
4. Check the Microsoft 365 service status.
5. Verify email client configuration.
6. Restart the email application and test email delivery.

Standard mailbox capacity is 50 GB. The maximum email attachment size is 25 MB.

Employees requiring additional mailbox storage must obtain reporting manager approval.

Expected Resolution Time: 30 minutes.

Escalation Team: Messaging and Collaboration Team.

## 10. Software Installation Requests

Runbook ID: RB-105

Employees must submit software installation requests through the IT Service Desk portal.

### Procedure

1. Verify the software name, version, and business justification.
2. Check whether the software is present in the approved software catalog.
3. Verify licensing availability.
4. Obtain security approval when confidential data is involved.
5. Install the software using the authorized deployment platform.
6. Verify successful installation and update the ticket.

Standard software requests are processed within two working days. Paid software requests may take up to five working days.

Unauthorized or pirated software must not be installed.

## 11. Laptop Performance Troubleshooting

Runbook ID: RB-106

### Common Symptoms

- Slow system performance.
- Frequent application crashes.
- High CPU or memory utilization.
- Insufficient disk storage.

### Troubleshooting Steps

1. Check CPU, memory, and disk utilization.
2. Verify available disk space.
3. Review unnecessary startup applications.
4. Check operating system updates.
5. Run the approved endpoint security scan.
6. Restart the device and verify performance.

Devices with less than 15 percent available disk space require storage optimization.

Sustained CPU utilization above 90 percent for 15 minutes requires further investigation.

Escalation Team: Desktop Support Team.

## 12. Lost or Stolen Device Procedure

Runbook ID: RB-107

Lost or stolen company devices must be reported within one hour of discovery.

1. Record the employee ID and device asset number.
2. Classify the incident as P1 and immediately notify the Cybersecurity Team.
3. Initiate authorized remote locking or wiping procedures.
4. Revoke affected authentication sessions.
5. Record incident details in the asset management system.
6. Coordinate replacement equipment with IT Asset Management.

Replacement equipment is generally provided within two working days, subject to availability.

## 13. Security Incident Handling

Runbook ID: RB-108

| Incident Type | Reporting Deadline |
|---|---|
| Phishing email | 30 minutes |
| Malware infection | 30 minutes |
| Data breach | 15 minutes |
| Credential exposure | 15 minutes |
| Lost or stolen device | 1 hour |

Service desk engineers must preserve evidence, notify the Cybersecurity Team, and follow authorized containment instructions. Unauthorized investigation or deletion of evidence is prohibited.

Security Contact: security@nexora.example

## 14. Application Access Requests

Runbook ID: RB-109

Application access requests require employee ID, application name, requested permissions, business justification, reporting manager approval, and application owner approval.

- Standard access provisioning: 2 working days.
- Privileged access provisioning: 5 working days.
- Maximum temporary access duration: 30 calendar days.
- Privileged access requires Cybersecurity Team approval.

## 15. Escalation Matrix

| Support Level | Responsible Team |
|---|---|
| L1 | IT Service Desk |
| L2 | Desktop Support or Application Support |
| L3 | Infrastructure, DevOps, or Cybersecurity |
| L4 | IT Operations Manager or External Vendor |

P1 incidents must be escalated to the Incident Manager within 15 minutes. P2 incidents must be escalated if unresolved after two hours.

## 16. Ticket Closure Requirements

Before closing a ticket, engineers must document the root cause, troubleshooting steps, resolution, affected assets, and employee confirmation where available.

Recurring incidents must be referred to the Problem Management Team for root cause analysis.

---

**End of Document**