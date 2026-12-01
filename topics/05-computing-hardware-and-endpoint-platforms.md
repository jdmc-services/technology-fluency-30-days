# Topic 05: Computing Hardware and Endpoint Platforms

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Which device fits the workload rather than the largest specification?

## Explain
A computer combines processing, memory, storage and input/output resources. The limiting resource depends on workload: an application can be CPU-bound, memory-constrained or delayed by storage. Firmware and supported operating-system requirements affect lifecycle decisions. Procurement should consider manageability, accessibility, repair and support as well as purchase price.

## Supporting technologies
- **CPU and memory:** Execution capacity differs from memory working space.
- **Storage:** Capacity, performance and persistence serve different needs.
- **Firmware and TPM:** Boot and hardware trust dependencies require supported configurations.
- **Lifecycle:** Support horizon, repairability and management affect total cost.

## Scenario
Northstar needs devices for browser-based administration, data analysis and a shared classroom. Use fictional device options rather than collect a real employee inventory.

```text
option,RAM_GB,SSD_GB,modeled_cost_USD
A,8,256,450
B,16,512,700
C,32,1024,1100
analysis_workload_RAM_required,24,0,0
```

## Hands-on procedure
1. Write requirements for each role, including supported OS, accessibility and management.
2. Match the analysis workload to sufficient memory; separate minimum requirements from optional headroom.
3. Calculate acquisition cost for five devices of each candidate class.
4. Add synthetic support and replacement assumptions to compare total cost.
5. Document an acceptance test using a sample non-sensitive workload and a measurable completion criterion.
6. Prepare a recommendation and identify vendor specifications that must be checked before purchase.

## Expected reasoning and limits
Only C meets the supplied 24 GB memory requirement as listed. Five C devices cost $5500 before taxes, licensing and support. That does not establish its real application performance; a representative benchmark is needed.

## Best practices
- Match supported hardware to actual software requirements.
- Plan lifecycle, patch support and secure disposal.
- Use approved firmware and encryption settings; record recovery ownership.
- Benchmark representative workloads before accepting performance claims.

## Vendors, projects and learning
- [Dell](https://www.dell.com/): Business endpoint example
- [HP](https://www.hp.com/): Business endpoint example
- [Lenovo](https://www.lenovo.com/): Business endpoint example

## Optional technical extension
On an owned lab device, observe resource usage during a synthetic workload without exporting serial numbers or personal data. Compare observations with the paper recommendation.

## Career practice
Relevant role families to investigate: Desktop support technician, Hardware technician, Endpoint support analyst. No current vacancy or hiring requirement is asserted.

Interview: How would you distinguish a memory bottleneck from a storage problem?

## Sources
- [Windows hardware requirements](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
No earlier topic required; basic browser and file navigation is sufficient.
