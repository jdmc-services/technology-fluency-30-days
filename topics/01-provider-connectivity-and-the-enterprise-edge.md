# Topic 01: Provider Connectivity and the Enterprise Edge

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
If the primary connection fails, what can the organization still do?

## Explain
A provider connection joins the premises to external services. Its speed is only one requirement: upload capacity, support ownership, restoration terms, physical routing and power also shape the service. The demarcation is the agreed boundary between responsibilities, not a promise that everything beyond it is protected. Northstar must define normal operation and a smaller outage workload before comparing offers. A second provider may share a conduit or upstream dependency; a backup earns confidence through evidence, not its label.

## Supporting technologies
- **Demarcation:** Contractual and physical service boundary; identify both owners.
- **Broadband and dedicated Internet:** Different service arrangements; compare actual commitments rather than product labels.
- **Edge routing and NAT:** Route traffic and, where configured, translate addresses. Neither alone proves security.
- **Performance and resilience:** Distinguish throughput, latency, loss, restoration targets and actual failover behavior.

## Scenario
Northstar opens a 25-person training site. Normal modeled demand is 120 Mbps down and 35 Mbps up. Outage demand is 10 Mbps down and 8 Mbps up. Budget is $800/month. Management requires a contracted primary service commitment and a separate backup path.

```text
offer,download_Mbps,upload_Mbps,monthly_USD,terms
A,500,50,140,best effort
B,200,200,650,defined contractual commitment
C,100,20,90,cellular model and 100 GB allowance
```

## Hands-on procedure
1. Copy the three fictional offers into a comparison table. Separate mandatory requirements from preferences.
2. Calculate the ideal transfer time for a 1 GB decimal upload: 8000 megabits divided by upload Mbps. Compare with the five-minute normal-workload requirement.
3. Choose primary and backup offers within $800. State what is assumed about coverage, installation and path independence.
4. Draw the handoff, customer edge, primary and backup, power dependency and cloud application. Assign support ownership at each boundary.
5. Write a failover procedure: confirm baseline access, disconnect only the simulated primary path, test the restricted workload, observe restoration, and record defects.
6. Produce a go/no-go recommendation. Label planned tests separately from tests actually performed; include a rollback and a monthly data-allowance check.

## Expected reasoning and limits
B plus C costs $740. B meets the modeled normal demand; C meets the restricted demand under the supplied model. A 1 GB upload takes an ideal 400 seconds on C, so C does not satisfy the five-minute normal requirement. Independence and real performance remain unverified. There is no production failover evidence in this paper exercise.

## Best practices
- Define a restricted outage workload; verify capacity against it.
- Establish physical and upstream path independence; record unanswered questions.
- Protect edge management with restricted access and MFA where supported; retain configuration backups.
- Test shared power dependencies and document who may authorize disruption.

## Vendors, projects and learning
- [AT&T Business](https://www.business.att.com/products/att-dedicated-internet.html): Dedicated Internet service example
- [Verizon Business](https://www.verizon.com/business/products/internet/): Dedicated and business connectivity example
- [Comcast Business](https://business.comcast.com/learn/internet): Business connectivity example
- [Fortinet](https://www.fortinet.com/products/sd-wan): Secure SD-WAN edge example

## Optional technical extension
Optional simulator: model two routes and observe loss of the primary. Record supported features and timers; do not claim that this reproduces cellular or commercial SD-WAN behavior.

## Career practice
Relevant role families to investigate: NOC technician, Network support technician, Telecommunications provisioning coordinator. No current vacancy or hiring requirement is asserted.

Interview: How would you separate a provider outage from a customer-edge or power problem?

## Sources
- [Cisco Packet Tracer learning](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
No earlier topic required; basic browser and file navigation is sufficient.
