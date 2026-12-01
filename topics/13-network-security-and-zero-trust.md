# Topic 13: Network Security and Zero Trust

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Which access must work, and which must be denied?

## Explain
Network policy should express required communication, not simply place all internal systems in one trusted zone. Segmentation limits reachability; identity, device context and resource authorization provide additional controls. Zero Trust is an architectural approach, not a single firewall or product. A useful control has an owner, defined scope and evidence that both necessary access and restrictions work.

## Supporting technologies
- **Segmentation:** Separate traffic by resource and business purpose.
- **Policy rules:** Specify source, destination, service and action.
- **Zero Trust:** Evaluate access to resources rather than assume trust from location.
- **Verification:** Positive and negative tests establish policy behavior.

## Scenario
Northstar guests need public Internet access. Staff need the portal. Only an approved management role can administer infrastructure.

```text
source,destination,service,expected
guest,management,HTTPS,deny
staff,portal,HTTPS,allow
management_role,edge_admin,HTTPS,allow
guest,portal_admin,HTTPS,deny
```

## Hands-on procedure
1. Draw guest, staff, server and management zones.
2. Convert the supplied access matrix into ordered conceptual rules, with a default-deny policy for the protected boundaries.
3. Check for a broad earlier allow that could shadow a later deny.
4. In a simulator or paper trace, evaluate each flow and record the matched rule.
5. Introduce a synthetic broad guest allow, explain the regression and restore the restricted rule set.
6. Write an acceptance report showing allowed business traffic and denied management access.

## Expected reasoning and limits
All four tests must match the matrix. A successful staff test alone cannot establish guest isolation. Default deny must be scoped to avoid silently breaking required services.

## Best practices
- Start with explicit required flows and owners.
- Restrict management separately from user access.
- Review rule order, temporary exceptions and expiration.
- Retest negative cases after changes.

## Vendors, projects and learning
- [Palo Alto Networks](https://docs.paloaltonetworks.com/): Network security documentation
- [Fortinet](https://www.fortinet.com/products/sd-wan): Security and SD-WAN example
- [OPNsense](https://docs.opnsense.org/): Open-source firewall documentation

## Optional technical extension
Build separate VLANs in an isolated simulator and implement the matrix. Packet Tracer or other tools model selected features; record any feature gaps.

## Career practice
Relevant role families to investigate: Network security support analyst, Firewall administrator, SOC analyst. No current vacancy or hiring requirement is asserted.

Interview: How would you prove a segmentation rule works without breaking required access?

## Sources
- [NIST Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 2, Topic 11
