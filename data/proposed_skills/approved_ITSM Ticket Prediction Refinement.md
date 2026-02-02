---
name: ITSM Ticket Prediction Refinement
description: Improves ITSM ticket prediction accuracy by identifying missed patterns and applying specific rules for better resolution.
version: 1.0
generated: 2026-02-02T15:00:24.179209
source_tickets: TKT-002, TKT-003, TKT-006, TKT-007, TKT-008, TKT-009, TKT-011, TKT-012, TKT-013, TKT-014, TKT-015, TKT-017, TKT-018, TKT-019, TKT-020
---

# Learned Resolution Patterns

This skill was generated from analyzing 15 incorrect resolution predictions. It captures patterns that should be recognized to improve future accuracy.

## When to Apply

This skill should be used when processing tickets that match these patterns:
- Lack of emphasis on following established processes (e.g., software request forms).
- Insufficient attention to specific error messages or keywords in descriptions (e.g., 'Connection lost', 'phishing').
- Overlooking the importance of recent history or similar past incidents.
- Prematurely escalating to complex troubleshooting without exhausting simpler solutions (e.g., client updates).
- Failure to recognize potential security threats and prioritize security protocols.

## Learned Patterns

- Lack of emphasis on following established processes (e.g., software request forms).
- Insufficient attention to specific error messages or keywords in descriptions (e.g., 'Connection lost', 'phishing').
- Overlooking the importance of recent history or similar past incidents.
- Prematurely escalating to complex troubleshooting without exhausting simpler solutions (e.g., client updates).
- Failure to recognize potential security threats and prioritize security protocols.

## Decision Rules

1. Always check for and adhere to established processes (e.g., software request forms, standard onboarding procedures) before initiating actions.
2. Prioritize initial actions based on keywords indicating specific issues (e.g., 'VPN' suggests client/MTU issues, 'phishing' triggers security protocols).
3. Review recent incident history for similar issues and resolutions before starting new troubleshooting steps.
4. Attempt simpler solutions (e.g., updates, configuration adjustments) before escalating to complex troubleshooting or development teams.
5. Immediately escalate any ticket containing keywords or phrases indicative of a potential security threat (e.g., 'suspicious email', 'password reset') to the security team.

## Examples

### Request for project management software
**Description**: Our team is starting a new project next month and we'd like to request installation of Asana for project tracking. We have 5 team members who would ne...
**Incorrect suggestion**: Provision Asana licenses for the 5 team members and install the software on their machines or provid...
**Correct resolution**: Submitted software request form for Asana licenses

### VPN keeps disconnecting
**Description**: For the past week, my VPN connection drops every 10-15 minutes. I'm working from home and this is really affecting my work. Getting error 'Connection ...
**Incorrect suggestion**: Troubleshoot GlobalProtect client and VPN connection. Check VPN server logs for disconnect events as...
**Correct resolution**: Updated VPN client and adjusted MTU settings

### New employee laptop setup
**Description**: New employee Sarah Johnson is starting on Monday February 3rd in the Marketing department. She will need a laptop with standard software plus Adobe Cr...
**Incorrect suggestion**: Provision a new laptop with standard software and Adobe Creative Suite for Sarah Johnson, and ensure...
**Correct resolution**: Prepared laptop with standard image plus Adobe CC licenses

### Suspicious email received
**Description**: I received an email that looks like it's from IT asking me to reset my password, but the link goes to a strange website. The email is from 'IT-Support...
**Incorrect suggestion**: Forward the email to the security team for analysis and instruct the user not to click any links or ...
**Correct resolution**: Confirmed phishing attempt. Blocked sender domain and sent company-wide alert

### Recurring application crashes
**Description**: The CRM application crashes every time I try to generate a sales report. This has happened 3 times this week. I get an error message 'Unhandled except...
**Incorrect suggestion**: Investigate application logs and database for root cause of 'Unhandled exception' error during repor...
**Correct resolution**: Identified root cause as database query timeout. Optimized report queries


## Output Format

```json
{
    "suggested_resolution": "value based on rules above",
    "confidence": 0.0-1.0,
    "reasoning": "Brief explanation citing which rule or pattern was matched"
}
```
