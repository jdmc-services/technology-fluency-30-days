# Topic 04: Physical Infrastructure and Data Centers

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Which shared dependency can take down two otherwise redundant systems?

## Explain
Applications depend on physical media, power, cooling and protected spaces. A logical architecture can appear redundant while both devices use one circuit or one cable route. Physical infrastructure work requires ownership, labeling, accurate records and appropriate qualified personnel. Learners use a paper model here rather than perform electrical or facilities work.

## Supporting technologies
- **Structured cabling:** Labeled copper/fiber paths with tested endpoints.
- **Racks and power:** Space, power draw, circuit limits and compatible distribution.
- **UPS and cooling:** Runtime and heat removal are constraints, not unlimited protection.
- **Physical access:** Control and log access to equipment and patching.

## Scenario
Two Northstar edge devices use separate network links but share one UPS. Budget priorities must address the actual single point of failure.

```text
device,power_W,feed
edge_A,80,UPS_A
edge_B,80,UPS_A
switch,120,UPS_A
server,300,UPS_A
usable_UPS_energy_Wh,600,model
```

## Hands-on procedure
1. Inventory the modeled loads and total their watts.
2. Calculate ideal runtime from usable watt-hours divided by load watts; list conversion and battery-age limitations.
3. Draw both network and power paths; mark all shared components.
4. Create a rack and cable label convention with source, destination and owner.
5. Propose a monitoring check for power loss, temperature and access events; define escalation responsibility.
6. Recommend one resilience improvement and one validation exercise. Do not perform electrical work or pull real power feeds.

## Expected reasoning and limits
The modeled load is 580 W. Ideal runtime is 600/580 hours, about 62 minutes; actual runtime must come from device data and safe testing. Shared UPS_A remains a common failure dependency.

## Best practices
- Validate power and heat requirements with qualified facilities staff.
- Keep labels and diagrams aligned with actual patching.
- Test notifications and escalation under approved procedures.
- Track shared physical dependencies alongside logical redundancy.

## Vendors, projects and learning
- [Schneider Electric / APC](https://www.apc.com/): UPS and physical infrastructure example
- [Vertiv](https://www.vertiv.com/): Power and thermal infrastructure example
- [Eaton](https://www.eaton.com/): Power management example

## Optional technical extension
Build a spreadsheet for a second rack with declared wattage assumptions and spare capacity. Have a reviewer challenge the assumptions; this is planning evidence, not an electrical design certification.

## Career practice
Relevant role families to investigate: Data center technician, Infrastructure technician, Low-voltage project coordinator. No current vacancy or hiring requirement is asserted.

Interview: How would you verify that a redundant network design has independent power?

## Sources
- [NIST CSF 2.0](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 1
