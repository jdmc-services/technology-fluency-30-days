# Topic 20: Technology Governance and Risk Management

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Who can accept the risk, and what evidence informs that decision?

## Explain
Governance sets direction, accountability and decision rights. Policies express intent, standards specify required conditions, procedures describe steps and guidelines support judgment. Risk connects uncertain events to objectives; controls reduce aspects of likelihood or impact but do not remove every uncertainty. Exceptions require an owner, compensating measures, expiration and an authorized acceptance decision.

## Supporting technologies
- **Policy / standard / procedure / guideline:** Distinguish obligation from implementation advice.
- **Risk and controls:** Describe asset, event, consequence and response.
- **Third-party risk:** Evaluate dependencies and supplier responsibilities.
- **Acceptance:** Assign authority and review residual risk.

## Scenario
Northstar wants to launch a portal before an access-review control is implemented. The project sponsor asks the technician to approve the risk.

```text
item,value
asset,learning_portal
risk,excessive_access
control_pending,role_review
proposed_exception_days,14
acceptance_authority,designated_risk_owner
```

## Hands-on procedure
1. Write the risk in cause-event-impact form without claiming a known probability.
2. Create one policy statement, one measurable standard, one procedure and one optional guideline for access reviews.
3. Define interim restrictions and their verification evidence.
4. Draft the 14-day exception with owner, expiration, review date and trigger for stopping access.
5. Explain why the technician may recommend but cannot assume the designated authority.
6. Write an executive decision brief covering options, residual risk and evidence still missing.

## Expected reasoning and limits
The exception needs the designated risk owner. A deadline or a documented control does not establish that the control is operating or that residual risk is accepted.

## Best practices
- Specify decision authority and escalation.
- Use measurable control evidence rather than policy existence alone.
- Expire and review exceptions.
- Assess suppliers against actual service and data dependencies.

## Vendors, projects and learning
- [ServiceNow](https://www.servicenow.com/): Governance and service management example
- [Microsoft](https://learn.microsoft.com/en-us/purview/): Compliance and governance documentation
- [NIST](https://www.nist.gov/cyberframework): Public framework publisher, not a vendor

## Optional technical extension
Peer-review the decision brief against the control evidence. Record objections and revisions; do not represent this synthetic exercise as a compliance certification.

## Career practice
Relevant role families to investigate: GRC analyst trainee, Technology risk analyst, Security program coordinator. No current vacancy or hiring requirement is asserted.

Interview: How would you explain residual risk and identify who may accept it?

## Sources
- [NIST CSF 2.0](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 11, Topic 13
