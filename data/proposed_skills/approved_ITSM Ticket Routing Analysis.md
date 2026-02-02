---
name: ITSM Ticket Routing Analysis
description: Analyzes ITSM ticket descriptions to identify patterns leading to incorrect routing and provides rules for accurate ticket assignment.
version: 1.0
generated: 2026-02-02T14:57:00.188871
source_tickets: TKT-002, TKT-004, TKT-005, TKT-006, TKT-009, TKT-012, TKT-013, TKT-014, TKT-015, TKT-017, TKT-018, TKT-020
---

# Learned Routing Patterns

This skill was generated from analyzing 12 incorrect routing predictions. It captures patterns that should be recognized to improve future accuracy.

## When to Apply

This skill should be used when processing tickets that match these patterns:
- Misinterpreting software requests as deployment issues instead of standard desktop support.
- Assuming password resets are general helpdesk issues instead of Level 1 Service Desk tasks.
- Routing performance issues based on the affected application instead of the underlying infrastructure (servers).
- Routing new employee setups to general IT support instead of the specific Desktop Support team.
- Over-emphasizing security aspects of firewall changes and neglecting the general network operations team.

## Learned Patterns

- Misinterpreting software requests as deployment issues instead of standard desktop support.
- Assuming password resets are general helpdesk issues instead of Level 1 Service Desk tasks.
- Routing performance issues based on the affected application instead of the underlying infrastructure (servers).
- Routing new employee setups to general IT support instead of the specific Desktop Support team.
- Over-emphasizing security aspects of firewall changes and neglecting the general network operations team.

## Decision Rules

1. IF ticket description contains 'install', 'installation', 'software' AND refers to standard applications (e.g., Asana) THEN route to 'Desktop Support'.
2. IF ticket description contains 'password reset', 'account locked', 'forgot password' THEN route to 'Level 1 Service Desk'.
3. IF ticket description contains 'performance degradation', 'slow', AND mentions 'server' THEN route to 'Server Team'.
4. IF ticket description contains 'new employee', 'laptop setup', 'standard software' THEN route to 'Desktop Support'.
5. IF ticket description contains 'firewall rules', 'open port' AND 'approved by security' THEN route to 'Network Team'.

## Examples

### Request for project management software
**Description**: Our team is starting a new project next month and we'd like to request installation of Asana for project tracking. We have 5 team members who would ne...
**Incorrect**: Software Deployment Team
**Correct**: Desktop Support

### Password reset for corporate account
**Description**: Hi, I forgot my password and now my account is locked. Can you please reset it? My username is jsmith....
**Incorrect**: Helpdesk
**Correct**: Level 1 Service Desk

### Server performance degradation - multiple users affected
**Description**: Multiple users from the finance team are reporting that the SAP application is extremely slow today. Response times are 5-10 seconds for every action....
**Incorrect**: SAP Support Team
**Correct**: Server Team

### New employee laptop setup
**Description**: New employee Sarah Johnson is starting on Monday February 3rd in the Marketing department. She will need a laptop with standard software plus Adobe Cr...
**Incorrect**: IT Support
**Correct**: Desktop Support

### Request to modify firewall rules
**Description**: We need to open port 8443 on the external firewall for a new vendor integration. The vendor's IP range is 203.0.113.0/24. This change has been approve...
**Incorrect**: Network Security Team
**Correct**: Network Team


## Output Format

```json
{
    "primary_team": "value based on rules above",
    "confidence": 0.0-1.0,
    "reasoning": "Brief explanation citing which rule or pattern was matched"
}
```
