# Topic 09: Storage, Backup, and Recovery

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
A backup job is green. Can the organization recover?

## Explain
Storage keeps data available; backup creates recovery material; recovery restores a useful service. These are related but distinct outcomes. RPO expresses tolerated data loss in time and RTO expresses a recovery-time objective. Replication can copy unwanted deletions, so independent versions and access boundaries matter. Recovery evidence should include integrity and application usability, not merely a successful copy.

## Supporting technologies
- **File / block / object:** Different access models for different workloads.
- **RPO and RTO:** Time-based objectives require defined scope and measurement.
- **Versions and independent copies:** Separate failures and malicious deletion paths.
- **Restore verification:** Check integrity, access and service usefulness.

## Scenario
Northstar backs up every four hours. A disruption at 15:30 requires a two-hour RPO and a 90-minute RTO.

```text
event,time
last_good_backup,12:00
disruption,15:30
restore_started,15:40
service_accepted,17:20
```

## Hands-on procedure
1. Calculate the potential data-loss interval and the measured disruption-to-acceptance time.
2. Compare both measurements with the stated objectives; do not use restore-start time as the outage start.
3. Design a revised schedule and identify bandwidth, retention and independence assumptions.
4. Create a small synthetic text file on an owned lab device; make an independent copy in a separate lab folder.
5. Change the working copy, restore the original into a new folder, and compare content or SHA-256 hashes without overwriting personal files.
6. Record what this local copy test does not establish, including ransomware resilience and application-consistent backup.

## Expected reasoning and limits
The model risks 3.5 hours of data loss and takes 110 minutes to accepted recovery; both exceed objectives. Matching test-file hashes shows integrity for that file only.

## Best practices
- Define the business service covered by recovery objectives.
- Protect backup administration separately from ordinary accounts.
- Test recovery into an isolated destination.
- Retain recovery logs and business acceptance criteria.

## Vendors, projects and learning
- [Veeam](https://www.veeam.com/): Backup and recovery example
- [Microsoft](https://learn.microsoft.com/en-us/azure/backup/): Azure Backup documentation
- [Restic](https://restic.readthedocs.io/en/stable/): Open-source backup documentation

## Optional technical extension
Try an open-source backup tool on a synthetic folder after reviewing official instructions. Use a new destination, retain the source and demonstrate a restore before cleanup.

## Career practice
Relevant role families to investigate: Backup support technician, Storage support analyst, Systems administrator. No current vacancy or hiring requirement is asserted.

Interview: Why is a successful backup job insufficient evidence of recovery readiness?

## Sources
- [NIST CSF 2.0](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 6
