# Architecture Comparison Report (with Learning Loop)

Generated: 2026-02-02 15:01:11
Tickets Processed: 20
Skills Accepted During Learning: 2

---

## Summary

| Metric | V1 (Skills) | V2 (Agents.md) | V1+ (Learned) | V1→V1+ Improvement |
|--------|-------------|----------------|---------------|-------------------|
| **Processing Time** | 48867ms | 50767ms | 46799ms | - |
| **Category Accuracy** | 100.0% | 95.0% | 95.0% | -5.0% |
| **Routing Accuracy** | 40.0% | 80.0% | 75.0% | +35.0% |
| **Resolution Accuracy** | 25.0% | 65.0% | 30.0% | +5.0% |

### Average Confidence Scores

| Metric | V1 (Skills) | V2 (Agents.md) | V1+ (Learned) |
|--------|-------------|----------------|---------------|
| Category | 0.95 | 0.93 | 0.93 |
| Routing | 0.87 | 0.9 | 0.89 |
| Resolution | 0.81 | 0.79 | 0.78 |

---

## Test Methodology

This comparison tests three scenarios:

1. **V1 (Skills)**: Initial run with the existing modular skill files
2. **V2 (Agents.md)**: Run with unified AGENTS.md context
3. **V1+ (Learned)**: V1 re-run after accepting skills proposed from the initial failures

This demonstrates the **self-learning capability** of the Skills architecture.

---

## Architectural Differences

### Skills Architecture (V1 / V1+)
- **Pattern**: Multiple SKILL.md files in `.agent/skills/` directories
- **Context Loading**: Skills are loaded on-demand based on task type
- **Learning**: Proposes new SKILL.md files for failures, accepts them for V1+
- **Pros**: Modular, learns from mistakes
- **Cons**: Multiple files to maintain

### Agents.md Architecture (V2)
- **Pattern**: Single AGENTS.md file at repository root
- **Context Loading**: Full context loaded once
- **Learning**: Would propose edits to AGENTS.md (not tested here)
- **Pros**: Single source of truth
- **Cons**: File can grow large

---

## Detailed Results

### V1 (Skills Architecture - Initial)


#### Ticket: TKT-001
- **Category**: Incident ✅
- **Routing**: Email Support Team ✅
- **Resolution**: Verify user's network connectivity. Check Exchange server status and connectivity. Troubleshoot Outl... ✅

#### Ticket: TKT-002
- **Category**: Service Request ✅
- **Routing**: Software Deployment Team ❌
- **Resolution**: Provision Asana licenses for the 5 team members and install the software on their machines or provid... ❌

#### Ticket: TKT-003
- **Category**: Incident ✅
- **Routing**: Network Team ✅
- **Resolution**: Troubleshoot GlobalProtect client and VPN connection. Check VPN server logs for disconnect events as... ❌

#### Ticket: TKT-004
- **Category**: Service Request ✅
- **Routing**: Helpdesk ❌
- **Resolution**: Reset the user's password and inform them of the temporary password or password reset process. ✅

#### Ticket: TKT-005
- **Category**: Incident ✅
- **Routing**: SAP Team ❌
- **Resolution**: Investigate server performance metrics (CPU, memory, disk I/O) for the SAP application server. Check... ✅

#### Ticket: TKT-006
- **Category**: Service Request ✅
- **Routing**: IT Support ❌
- **Resolution**: Provision a new laptop with standard software and Adobe Creative Suite for Sarah Johnson, and ensure... ❌

#### Ticket: TKT-007
- **Category**: Incident ✅
- **Routing**: Security Team ✅
- **Resolution**: Forward the email to the security team for analysis and instruct the user not to click any links or ... ❌

#### Ticket: TKT-008
- **Category**: Problem ✅
- **Routing**: Application Support ✅
- **Resolution**: Investigate application logs and database for root cause of 'Unhandled exception' error during repor... ❌

#### Ticket: TKT-009
- **Category**: Change Request ✅
- **Routing**: Network Security Team ❌
- **Resolution**: Implement the firewall rule change as described in the ticket, ensuring proper documentation and tes... ❌

#### Ticket: TKT-010
- **Category**: Incident ✅
- **Routing**: IT Support ❌
- **Resolution**: Restart the printer and check network connectivity. Verify the printer IP address is correct and tha... ✅

#### Ticket: TKT-011
- **Category**: Service Request ✅
- **Routing**: Network Team ✅
- **Resolution**: Provision VPN access for the user, ensuring compliance with security policies. Verify manager approv... ❌

#### Ticket: TKT-012
- **Category**: Incident ✅
- **Routing**: Web Operations Team ❌
- **Resolution**: Escalate to on-call engineer for immediate investigation and service restoration. Check server statu... ❌

#### Ticket: TKT-013
- **Category**: Change Request ✅
- **Routing**: Change Management Team ❌
- **Resolution**: Create a formal change request, assess impact, schedule the maintenance window, and notify users as ... ❌

#### Ticket: TKT-014
- **Category**: Incident ✅
- **Routing**: Hardware Support ❌
- **Resolution**: Troubleshoot monitor cable connection, test with a different monitor, or replace the monitor if the ... ❌

#### Ticket: TKT-015
- **Category**: Service Request ✅
- **Routing**: SharePoint Team ❌
- **Resolution**: Grant user access to the Finance team's SharePoint site after manager approval. Verify user's manage... ❌

#### Ticket: TKT-016
- **Category**: Incident ✅
- **Routing**: Security Team ✅
- **Resolution**: Immediately investigate the source IP address (192.168.50.100), block it at the firewall, and reset ... ✅

#### Ticket: TKT-017
- **Category**: Service Request ✅
- **Routing**: Storage Team ❌
- **Resolution**: Increase OneDrive storage quota for the user. Standard increase is 50GB, but given the user's role (... ❌

#### Ticket: TKT-018
- **Category**: Incident ✅
- **Routing**: Network Team ✅
- **Resolution**: Check user's network connection and bandwidth. Investigate potential network issues affecting Teams ... ❌

#### Ticket: TKT-019
- **Category**: Change Request ✅
- **Routing**: Database Team ✅
- **Resolution**: Schedule a meeting with the application team and database team to plan the upgrade, including schedu... ❌

#### Ticket: TKT-020
- **Category**: Incident ✅
- **Routing**: Hardware Support ❌
- **Resolution**: Troubleshoot wireless keyboard connectivity. Check USB receiver, try different USB port, update driv... ❌


### V2 (Agents.md Architecture)


#### Ticket: TKT-001
- **Category**: Incident ✅
- **Routing**: Email Support Team ✅
- **Resolution**: 1. Check Outlook is in Online mode (not Work Offline). 2. Verify network connectivity. 3. Check Exch... ✅

#### Ticket: TKT-002
- **Category**: Service Request ✅
- **Routing**: Desktop Support ✅
- **Resolution**: Verify software is on approved list. Check license availability. If approved: Deploy via SCCM/Intune... ✅

#### Ticket: TKT-003
- **Category**: Incident ✅
- **Routing**: Network Team ✅
- **Resolution**: 1. Verify user has valid VPN license/access. 2. Check if VPN client is up to date. 3. Test network c... ✅

#### Ticket: TKT-004
- **Category**: Service Request ✅
- **Routing**: Level 1 Service Desk ✅
- **Resolution**: 1. Verify user identity (security questions or manager approval). 2. Reset password via Active Direc... ✅

#### Ticket: TKT-005
- **Category**: Problem ❌
- **Routing**: Escalate to Engineering ❌
- **Resolution**: Escalate to on-call engineer for immediate remediation. Check server status in monitoring dashboard.... ❌

#### Ticket: TKT-006
- **Category**: Service Request ✅
- **Routing**: Desktop Support ✅
- **Resolution**: 1. Verify software is on approved list. 2. Check license availability. 3. If approved: Deploy standa... ✅

#### Ticket: TKT-007
- **Category**: Incident ✅
- **Routing**: Security Team ✅
- **Resolution**: Quarantine the suspicious email, investigate the source, and notify all users if widespread threat. ... ❌

#### Ticket: TKT-008
- **Category**: Problem ✅
- **Routing**: Escalate to Engineering ❌
- **Resolution**: Escalate to Engineering for root cause analysis. Since this is a recurring issue with the CRM applic... ✅

#### Ticket: TKT-009
- **Category**: Change Request ✅
- **Routing**: Network Team ✅
- **Resolution**: Open port 8443 on the external firewall for vendor IP range 203.0.113.0/24. Security team approval a... ❌

#### Ticket: TKT-010
- **Category**: Incident ✅
- **Routing**: Desktop Support ✅
- **Resolution**: 1. Restart print spooler service on affected computers. 2. Clear print queue on affected computers. ... ✅

#### Ticket: TKT-011
- **Category**: Service Request ✅
- **Routing**: Network Team ✅
- **Resolution**: 1. Verify user's manager has approved VPN access. 2. Check if user has a valid VPN license/access. 3... ✅

#### Ticket: TKT-012
- **Category**: Incident ✅
- **Routing**: Server Team ✅
- **Resolution**: Check server status in monitoring dashboard. Restart affected services. Verify database connectivity... ✅

#### Ticket: TKT-013
- **Category**: Change Request ✅
- **Routing**: Server Team ✅
- **Resolution**: Schedule maintenance window, notify affected users, perform security patching, and verify successful... ❌

#### Ticket: TKT-014
- **Category**: Incident ✅
- **Routing**: Desktop Support ✅
- **Resolution**: 1. Check monitor cable connection (both ends). 2. Try a different monitor cable. 3. Test with a diff... ✅

#### Ticket: TKT-015
- **Category**: Service Request ✅
- **Routing**: Level 1 Service Desk ✅
- **Resolution**: Verify user identity and manager approval. Grant access to the Finance team's SharePoint site. Confi... ✅

#### Ticket: TKT-016
- **Category**: Incident ✅
- **Routing**: Security Team ✅
- **Resolution**: 1. Quarantine the suspicious item/block IP. 2. Investigate the source. 3. Lock affected accounts if ... ❌

#### Ticket: TKT-017
- **Category**: Service Request ✅
- **Routing**: Cloud Services Team ❌
- **Resolution**: Increase OneDrive storage quota for the user. Verify user's role requires additional storage. Increa... ✅

#### Ticket: TKT-018
- **Category**: Incident ✅
- **Routing**: Cloud Services Team ❌
- **Resolution**: 1. Verify user has stable internet connection. 2. Check Teams client is up to date. 3. Clear Teams c... ❌

#### Ticket: TKT-019
- **Category**: Change Request ✅
- **Routing**: Database Team ✅
- **Resolution**: Schedule upgrade with application team, plan downtime, and execute upgrade. ❌

#### Ticket: TKT-020
- **Category**: Incident ✅
- **Routing**: Desktop Support ✅
- **Resolution**: 1. Verify the keyboard is powered on. 2. Check the USB receiver is properly connected. 3. Try a diff... ✅


### V1+ (Skills Architecture - After Learning)


#### Ticket: TKT-001
- **Category**: Incident ✅
- **Routing**: Email Support Team ✅
- **Resolution**: Check Outlook is in Online mode. Verify network connectivity. Check Exchange server status. Repair O... ✅

#### Ticket: TKT-002
- **Category**: Service Request ✅
- **Routing**: Desktop Support ✅
- **Resolution**: Verify software is on approved list, check license availability, deploy via SCCM/Intune or manual in... ❌

#### Ticket: TKT-003
- **Category**: Incident ✅
- **Routing**: Network Team ✅
- **Resolution**: Verify user has valid VPN license/access. Check if VPN client is up to date. Test network connectivi... ❌

#### Ticket: TKT-004
- **Category**: Service Request ✅
- **Routing**: Level 1 Service Desk ✅
- **Resolution**: Verify user identity and reset password via Active Directory. Provide temporary password with forced... ✅

#### Ticket: TKT-005
- **Category**: Problem ❌
- **Routing**: Escalate to Engineering ❌
- **Resolution**: Investigate server performance. Check CPU, memory, and disk I/O. Review SAP application logs for err... ❌

#### Ticket: TKT-006
- **Category**: Service Request ✅
- **Routing**: Desktop Support ✅
- **Resolution**: Provision a laptop with standard software and Adobe Creative Suite for the new employee, Sarah Johns... ❌

#### Ticket: TKT-007
- **Category**: Incident ✅
- **Routing**: Security Team ✅
- **Resolution**: Forward the email to the security team for analysis and delete it. Do not click on any links or prov... ❌

#### Ticket: TKT-008
- **Category**: Problem ✅
- **Routing**: Escalate to Engineering ❌
- **Resolution**: Escalate to the Engineering team for root cause analysis of the recurring CRM application crashes. P... ❌

#### Ticket: TKT-009
- **Category**: Change Request ✅
- **Routing**: Network Team ✅
- **Resolution**: Implement the firewall rule change as requested, opening port 8443 for the vendor's IP range 203.0.1... ❌

#### Ticket: TKT-010
- **Category**: Incident ✅
- **Routing**: Desktop Support ✅
- **Resolution**: Restart print spooler service on affected machines, clear print queue, check printer is online and h... ✅

#### Ticket: TKT-011
- **Category**: Service Request ✅
- **Routing**: Network Team ✅
- **Resolution**: Verify user's manager approval. Configure VPN access on the user's laptop. Provide instructions to c... ✅

#### Ticket: TKT-012
- **Category**: Incident ✅
- **Routing**: Application Support ❌
- **Resolution**: Check web server status and application logs for errors. Restart web server if necessary. Investigat... ❌

#### Ticket: TKT-013
- **Category**: Change Request ✅
- **Routing**: Server Team ✅
- **Resolution**: Schedule maintenance window, notify affected users, apply security patches, and verify server functi... ❌

#### Ticket: TKT-014
- **Category**: Incident ✅
- **Routing**: Desktop Support ✅
- **Resolution**: Check monitor cable connection, try a different monitor cable, update graphics drivers, test with a ... ✅

#### Ticket: TKT-015
- **Category**: Service Request ✅
- **Routing**: Level 1 Service Desk ✅
- **Resolution**: Verify user identity and manager approval. Grant access to the Finance team's SharePoint site. Confi... ❌

#### Ticket: TKT-016
- **Category**: Incident ✅
- **Routing**: Security Team ✅
- **Resolution**: Investigate the source IP address and the affected admin account. Check for compromised systems and ... ✅

#### Ticket: TKT-017
- **Category**: Service Request ✅
- **Routing**: Cloud Services Team ❌
- **Resolution**: Increase OneDrive storage quota for the user. ❌

#### Ticket: TKT-018
- **Category**: Incident ✅
- **Routing**: Network Team ✅
- **Resolution**: Check user's network connectivity and bandwidth. Verify Teams client is up to date. Clear Teams cach... ❌

#### Ticket: TKT-019
- **Category**: Change Request ✅
- **Routing**: Application Support ❌
- **Resolution**: Schedule downtime, coordinate with application team, upgrade database, and test functionality. ❌

#### Ticket: TKT-020
- **Category**: Incident ✅
- **Routing**: Desktop Support ✅
- **Resolution**: Troubleshoot wireless keyboard connectivity. Check USB receiver, try different USB port, update driv... ❌


---

## Conclusions


### Learning Loop Effectiveness

The V1 architecture successfully learned from its failures:
- **2 new skill(s)** were proposed and accepted
- **Average improvement**: +11.7% across all metrics

This demonstrates the **self-improving** nature of the Skills architecture.


### Recommendations

1. **For Continuous Improvement**: Use V1 (Skills) - the learning loop allows iterative improvement
2. **For Quick Setup**: Use V2 (Agents.md) - simpler to configure initially
3. **For Production**: Run both and compare on your specific ticket patterns

