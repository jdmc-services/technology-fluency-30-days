# Topic 21: Service Management and Technical Support

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Did the ticket close, or did the service improve?

## Explain
Service management organizes requests, incidents, recurring problems, changes and knowledge. A closed ticket can still represent a poor user outcome. Useful records capture impact, evidence, actions and verification. Measures such as response time, restoration time and reopen rate answer different questions; averages can hide severe outliers. Automation should improve a defined service outcome with human escalation.

## Supporting technologies
- **Incident vs request:** Restore disrupted service versus fulfill an agreed need.
- **Problem and change:** Investigate recurrence and control modifications.
- **Knowledge:** Reusable guidance needs ownership and review.
- **Service measures:** Define numerator, denominator and time boundaries.

## Scenario
Northstar has three synthetic tickets. One was closed without verification and reopened.

```text
id,type,restore_minutes,reopened
T01,incident,20,no
T02,incident,100,yes
T03,request,30,no
```

## Hands-on procedure
1. Classify each record and explain why request fulfillment should not silently mix with incident restoration.
2. Calculate the mean of the two incident restoration values.
3. Calculate the incident reopen rate and state the small sample limitation.
4. Rewrite T02 with symptom, impact, tests, actions and user verification rather than a vague resolved note.
5. Create a knowledge article with scope, steps, expected result, escalation and review date.
6. Propose one improvement and define baseline and follow-up measures before automating.

## Expected reasoning and limits
The two-incident mean is 60 minutes and the reopen rate is 50%. These small synthetic samples are practice evidence, not real service-performance claims.

## Best practices
- Capture user impact and acceptance.
- Define metrics and exclusions before comparing.
- Separate incident restoration from root-cause elimination.
- Maintain knowledge owners and escalation paths.

## Vendors, projects and learning
- [ServiceNow](https://www.servicenow.com/): IT service management example
- [Atlassian](https://www.atlassian.com/software/jira/service-management): Jira Service Management example
- [GLPI](https://glpi-project.org/): Open-source service management example

## Optional technical extension
Build a spreadsheet dashboard from the supplied CSV, displaying sample size, mean and individual values. Explain what more data is needed before a staffing decision.

## Career practice
Relevant role families to investigate: Service desk analyst, IT support specialist, Service operations coordinator. No current vacancy or hiring requirement is asserted.

Interview: Which measures would you use to show a support improvement beyond ticket closures?

## Sources
- [Atlassian incident management guidance](https://www.atlassian.com/incident-management)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 2, Topic 6
