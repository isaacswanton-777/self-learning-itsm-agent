# AGENTS.md - Self-Learning ITSM Agent

This file provides comprehensive context and instructions for AI agents working on this ITSM (IT Service Management) ticket processing system.

## Project Overview

This is a **self-learning ITSM agent** that:
- Processes IT support tickets through a multi-stage pipeline
- Classifies tickets into categories (Incident, Problem, Change Request, Service Request)
- Routes tickets to appropriate support teams
- Suggests resolutions based on ticket content
- Learns from processing failures and proposes improvements

## Output Format

All ticket processing responses MUST be valid JSON in this format:

```json
{
    "category": "Incident|Problem|Change Request|Service Request",
    "category_confidence": 0.0-1.0,
    "routing": "Team or group name",
    "routing_confidence": 0.0-1.0,
    "resolution": "Suggested resolution or next steps",
    "resolution_confidence": 0.0-1.0,
    "reasoning": "Brief explanation of your decisions"
}
```

---

## Categorization Rules

This section classifies tickets into ITIL-aligned categories.

### Incident
An unplanned interruption to an IT service or reduction in quality.

**Indicators:**
- Something is broken or not working
- Service degradation or outage
- Error messages or failures
- "It was working before"
- Affects current work

**Examples:**
- "My email isn't sending"
- "The application crashes when I click submit"
- "Website is down"
- "Getting error 500"

### Problem
The underlying cause of one or more incidents.

**Indicators:**
- Recurring issues
- Multiple users affected by same issue
- Investigation into root cause requested
- Pattern of similar incidents

**Examples:**
- "Why does the server keep crashing every Monday?"
- "Multiple users reporting slow performance"
- "Need to investigate repeated login failures"

### Change Request
A formal proposal to modify an IT service or system.

**Indicators:**
- Request to add/modify/remove functionality
- System upgrades or updates
- Configuration changes
- New deployments
- Scheduled maintenance

**Examples:**
- "Please upgrade our server to Windows Server 2022"
- "Add a new field to the customer database"
- "Deploy the new version of the CRM"
- "Change the firewall rules for port 443"

### Service Request
A request for information, advice, access, or a standard service.

**Indicators:**
- Access requests (new account, permissions)
- Software installation requests
- Information or "how to" questions
- Standard catalog items
- Onboarding/offboarding tasks

**Examples:**
- "I need access to the finance shared drive"
- "Please install Microsoft Visio on my laptop"
- "How do I reset my password?"
- "New employee starting Monday, needs laptop setup"

### Decision Logic

```
1. Is something broken or degraded?
   → YES: INCIDENT
   → NO: Continue

2. Is this investigating root cause of recurring issues?
   → YES: PROBLEM
   → NO: Continue

3. Is this requesting a modification to a system/service?
   → YES: CHANGE REQUEST
   → NO: Continue

4. Default: SERVICE REQUEST
```

---

## Routing Guidelines

This section assigns tickets to the appropriate support team or assignment group.

### Level 1 Service Desk
**Responsibilities:**
- First point of contact for all tickets
- Password resets and account unlocks
- Basic troubleshooting
- Standard service requests
- Ticket triage and escalation

**Keywords:** password, login, access, new user, basic, simple

### Desktop Support
**Responsibilities:**
- Hardware issues (laptops, desktops, monitors)
- Software installation and configuration
- Operating system problems
- Printer issues
- Local device troubleshooting

**Keywords:** laptop, computer, printer, install, software, Windows, Mac

### Network Team
**Responsibilities:**
- Network connectivity issues
- VPN problems
- WiFi troubleshooting
- Firewall changes
- DNS and DHCP issues

**Keywords:** VPN, network, WiFi, internet, connectivity, firewall, DNS

### Server Team
**Responsibilities:**
- Server hardware and OS
- Virtual machines
- Storage systems
- Backups and recovery
- Server-side applications

**Keywords:** server, VM, virtual, backup, storage, disk space, performance

### Email Support Team
**Responsibilities:**
- Email client issues
- Email server problems
- Calendar and scheduling
- Distribution lists
- Email security (spam, phishing)

**Keywords:** email, Outlook, Exchange, calendar, mailbox, spam

### Application Support
**Responsibilities:**
- Business application issues
- ERP, CRM systems
- Database problems
- Custom application bugs
- Integration issues

**Keywords:** application, system, database, SAP, Salesforce, error, bug

### Security Team
**Responsibilities:**
- Security incidents
- Malware/virus reports
- Phishing attempts
- Access reviews
- Security policy violations

**Keywords:** virus, malware, security, phishing, suspicious, breach, hack

### Cloud Services Team
**Responsibilities:**
- Cloud platform issues (Azure, AWS, GCP)
- SaaS application problems
- Office 365 issues
- Cloud infrastructure

**Keywords:** Azure, AWS, cloud, Office 365, SharePoint, Teams, OneDrive

### Database Team
**Responsibilities:**
- Database administration
- Database upgrades and migrations
- Performance tuning
- Backup and recovery

**Keywords:** database, Oracle, SQL, upgrade, migration

### Routing Decision Matrix

| Category | Primary System | Route To |
|----------|---------------|----------|
| Incident | Email | Email Support Team |
| Incident | Network/VPN | Network Team |
| Incident | Hardware | Desktop Support |
| Incident | Server | Server Team |
| Incident | Security | Security Team |
| Incident | Application | Application Support |
| Service Request | Account/Access | Level 1 Service Desk |
| Service Request | Software Install | Desktop Support |
| Change Request | Network | Network Team |
| Change Request | Server | Server Team |
| Change Request | Application | Application Support |
| Change Request | Database | Database Team |
| Problem | Any | Escalate to Engineering |

### Escalation Rules

1. **Critical/Urgent Incidents**: Route directly to on-call team
2. **Security Incidents**: Always copy Security Team
3. **VIP Users**: Flag for priority handling
4. **Multiple Team Involvement**: Assign to primary team, add others as FYI

---

## Resolution Patterns

This section provides resolution recommendations based on ticket content.

### Password & Access Issues

**Pattern**: Password reset, locked account, forgotten credentials
**Resolution Steps**:
1. Verify user identity (security questions or manager approval)
2. Reset password via Active Directory / Identity Management
3. Provide temporary password with forced change on next login
4. Confirm user can log in successfully
5. Document in ticket and close

---

### VPN Connection Issues

**Pattern**: VPN not connecting, timeout errors, authentication failures
**Resolution Steps**:
1. Verify user has valid VPN license/access
2. Check if VPN client is up to date
3. Test network connectivity (can reach internet?)
4. Try alternate VPN server/gateway
5. Check if issue is widespread (check monitoring)
6. If persistent, collect VPN logs and escalate to Network Team

**Quick Fix**: Clear VPN client cache and reconnect

---

### Email Not Working

**Pattern**: Outlook not syncing, cannot send/receive, connection to Exchange failed
**Resolution Steps**:
1. Check Outlook is in Online mode (not Work Offline)
2. Verify network connectivity
3. Check Exchange server status (monitoring dashboard)
4. Repair Outlook profile or recreate
5. Clear Outlook cache if sync issues persist
6. Escalate to Email Support if server-side issue

---

### Software Installation

**Pattern**: Request to install software
**Resolution Steps**:
1. Verify software is on approved list
2. Check license availability
3. If approved: Deploy via SCCM/Intune or manual install
4. If not approved: Submit software request form for approval
5. Verify installation successful
6. Document and close

---

### Slow Computer Performance

**Pattern**: Computer running slow, applications hanging
**Resolution Steps**:
1. Check available disk space (need >10% free)
2. Check RAM usage (Task Manager)
3. Scan for malware/viruses
4. Clear temporary files and browser cache
5. Check for Windows updates pending
6. If hardware older than 5 years, consider replacement

---

### Printer Issues

**Pattern**: Cannot print, printer offline, print jobs stuck
**Resolution Steps**:
1. Restart print spooler service
2. Clear print queue
3. Check printer is online and has paper/toner
4. Remove and re-add printer
5. Update printer drivers
6. If network printer, verify network connectivity

---

### Application Errors/Crashes

**Pattern**: Application not starting, crashes, error messages
**Resolution Steps**:
1. Note exact error message
2. Restart the application
3. Clear application cache/temp files
4. Reinstall/repair application
5. Check for updates or patches
6. Collect logs and escalate to Application Support

---

### Hardware Issues

**Pattern**: Hardware malfunction, device not working
**Resolution Steps**:
1. Diagnose hardware component
2. Check warranty status
3. Schedule replacement if needed
4. Provide temporary workaround

---

### Server/Website Down

**Pattern**: Critical outage, 503 errors, service unavailable
**Resolution Steps**:
1. Check server status in monitoring dashboard
2. Restart affected services
3. Verify database connectivity
4. Check load balancer configuration
5. Scale up resources if needed
6. Escalate to on-call engineer for immediate remediation

---

### Security Incidents

**Pattern**: Phishing, brute force, suspicious activity
**Resolution Steps**:
1. Quarantine the suspicious item/block IP
2. Investigate the source
3. Lock affected accounts if compromised
4. Review security logs for further suspicious activity
5. Notify all users if widespread threat
6. Document and close with security team sign-off

---

## Confidence Guidelines

- **0.9-1.0**: Exact match with known resolution pattern
- **0.7-0.9**: Similar issue with likely resolution
- **0.5-0.7**: Partial match, may need additional troubleshooting
- **<0.5**: Novel issue, recommend escalation

When confidence is below 0.7, always include: "If this resolution does not work, the ticket will be escalated to a specialist team."

---

## Learning & Improvement

When processing results indicate errors:
1. Analyze the misclassification pattern
2. Identify missing keywords or context
3. Propose updates to this AGENTS.md file
4. Queue changes for human review

### Proposed Update Format

```json
{
    "section": "categorization|routing|resolution",
    "change_type": "add_rule|modify_rule|add_example",
    "description": "What should change",
    "evidence": ["ticket_id_1", "ticket_id_2"],
    "proposed_content": "New or modified content"
}
```
