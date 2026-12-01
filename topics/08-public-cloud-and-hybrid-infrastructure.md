# Topic 08: Public Cloud and Hybrid Infrastructure

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Who secures an application after it moves to the cloud?

## Explain
Cloud services expose infrastructure or application capabilities under a service agreement. IaaS, PaaS and SaaS allocate operational responsibilities differently; none removes customer responsibility for data, access and configuration. Hybrid infrastructure joins environments and adds identity, routing and name-resolution dependencies. A cost estimate should identify usage assumptions rather than assume a free tier is costless.

## Supporting technologies
- **IaaS / PaaS / SaaS:** Service models change operational responsibilities.
- **Regions and availability:** Placement and failover require explicit design.
- **Identity and networking:** Access, private connectivity and DNS remain dependencies.
- **Cost controls:** Budgets, quotas and cleanup must accompany experiments.

## Scenario
Northstar compares a self-managed VM with a managed portal service. A team member assumes the provider handles all account and data protection.

```text
control,VM_model,managed_portal
guest_OS_patching,customer,provider_managed_layer
user_access,customer,customer
data_classification,customer,customer
service_configuration,shared_by_contract,shared_by_contract
```

## Hands-on procedure
1. Create a responsibility matrix for identity, OS, application, backup, configuration and incident escalation.
2. Mark unknown responsibilities and find the relevant service documentation rather than infer from the cloud label.
3. Draw the premises-to-cloud path with identity, DNS and logging dependencies.
4. Estimate a fictional monthly cost from compute $40, storage $12, traffic $8 and monitoring $10.
5. Propose a paper-only deployment with least privilege, no public management ports, synthetic data and a cleanup owner.
6. Write acceptance criteria for access, backup and cost alerts. Do not create paid resources for the core exercise.

## Expected reasoning and limits
The fictional estimate totals $70/month. Customer access and data decisions remain required in both models. Exact boundaries need service-specific confirmation; a generic matrix is not a contract.

## Best practices
- Read service-specific shared-responsibility boundaries.
- Restrict roles and avoid public management exposure.
- Set budgets and cleanup before optional provisioning.
- Validate identity, recovery and observability across environments.

## Vendors, projects and learning
- [AWS](https://aws.amazon.com/compliance/shared-responsibility-model/): Cloud fundamentals and responsibility guidance
- [Microsoft Azure](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility): Shared responsibility guidance
- [Google Cloud](https://cloud.google.com/architecture/framework): Architecture guidance

## Optional technical extension
Use official guided learning without provisioning, or an approved sandbox with explicit cost limits. Record the exact service and teardown evidence if you deploy anything.

## Career practice
Relevant role families to investigate: Cloud support associate, Hybrid infrastructure analyst, Junior cloud administrator. No current vacancy or hiring requirement is asserted.

Interview: Which responsibilities remain with a SaaS customer?

## Sources
- [Azure shared responsibility](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 2, Topic 7
