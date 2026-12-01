# Topic 17: Security Operations and Observability

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Which signals support an incident hypothesis, and which are missing?

## Explain
Observability uses logs, metrics and traces to understand system behavior. A SOC correlates selected security signals and follows triage and escalation procedures. A SIEM collects and analyzes events while EDR observes endpoint activity; neither guarantees complete coverage. Failed sign-ins followed by success may justify investigation without proving malicious access. Clock alignment and identity context matter.

## Supporting technologies
- **Logs, metrics and traces:** Different evidence types answer different questions.
- **SIEM and EDR:** Collection, correlation and endpoint visibility have coverage limits.
- **Triage:** Assess context and confidence before escalating or containing.
- **Telemetry health:** Missing events can mean missing collection, not no activity.

## Scenario
Northstar sees repeated failures, one successful login and a denied management request for a synthetic account.

```text
utc,user,source,event,result
09:00,u07,192.0.2.17,login,fail
09:01,u07,192.0.2.17,login,fail
09:02,u07,192.0.2.17,login,success
09:03,u07,192.0.2.17,management_request,deny
```

## Hands-on procedure
1. Order the supplied events and identify which are observations versus conclusions.
2. Count failures and success; explain why success alone does not establish compromise.
3. Request MFA outcome, device identity, session actions and approved user activity as additional evidence.
4. Write a triage rule and describe a legitimate-use false-positive case.
5. Create a synthetic case note with confidence, missing evidence, owner and escalation criteria.
6. Define a collection-health check and a test event that should reach the analyst view.

## Expected reasoning and limits
The sequence supports investigation but not a definitive compromise statement. The management denial is evidence of one blocked action, not proof that no other action succeeded.

## Best practices
- Use synchronized timestamps and retained source context.
- Monitor ingestion health and coverage gaps.
- Keep triage conclusions proportional to evidence.
- Restrict access to security logs and avoid unnecessary personal data.

## Vendors, projects and learning
- [Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/): SIEM documentation
- [Splunk](https://docs.splunk.com/): Security analytics documentation
- [Wazuh](https://documentation.wazuh.com/): Open-source security monitoring documentation

## Optional technical extension
Load only the supplied synthetic CSV into a local spreadsheet or approved training SIEM. Paid cloud ingestion is optional and requires separate budget and cleanup planning.

## Career practice
Relevant role families to investigate: SOC analyst trainee, Security monitoring analyst, NOC/SOC technician. No current vacancy or hiring requirement is asserted.

Interview: What additional evidence would you request before declaring this account compromised?

## Sources
- [NIST incident response](https://csrc.nist.gov/projects/incident-response)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 2, Topic 11, Topic 13
