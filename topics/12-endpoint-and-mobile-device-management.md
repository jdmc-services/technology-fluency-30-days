# Topic 12: Endpoint and Mobile Device Management

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Does enrollment mean a device is compliant?

## Explain
Device management enrolls endpoints, applies configuration and reports state. Enrollment alone does not establish encryption, current patches or a valid compliance result. Policies need supported devices, exception handling and verification. Remote wipe is consequential; this topic models the decision without issuing real device actions.

## Supporting technologies
- **Enrollment:** Establish management relationship and ownership.
- **Configuration and compliance:** Desired settings and measured state can differ.
- **Patch rings:** Stage updates and monitor failures.
- **Remote actions:** Scope, ownership and approval determine permissible actions.

## Scenario
Northstar has three synthetic endpoints. A manager asks to allow every enrolled device to access internal resources.

```text
device,enrolled,encrypted,patch_age_days,owner
LAB-A,yes,yes,12,Northstar
LAB-B,yes,no,80,Northstar
LAB-C,no,unknown,unknown,personal
```

## Hands-on procedure
1. Define a fictional compliance rule: enrolled, encrypted and patch age no greater than 30 days.
2. Evaluate each device and explain unknown values rather than treating them as passing.
3. Design a staged remediation for LAB-B with backup and user communication.
4. Write a lost-device response distinguishing organization-owned and personal devices.
5. Propose selective data removal versus full wipe, requiring ownership and approval; execute neither.
6. Record the post-remediation evidence required before restoring access.

## Expected reasoning and limits
Only LAB-A meets the supplied rule. LAB-B is enrolled but noncompliant; LAB-C lacks sufficient evidence. No remote wipe is authorized by this exercise.

## Best practices
- Distinguish ownership before remote actions.
- Stage patches and verify rollback options.
- Protect recovery keys and enrollment credentials.
- Treat missing telemetry as unknown, not compliant.

## Vendors, projects and learning
- [Microsoft Intune](https://learn.microsoft.com/en-us/intune/): Endpoint management documentation
- [Jamf](https://learn.jamf.com/): Apple management documentation
- [SOTI](https://www.soti.net/): Mobile management example

## Optional technical extension
Use a paper policy assignment or a vendor-provided training environment. Do not enroll a personal or workplace device solely to complete the lab.

## Career practice
Relevant role families to investigate: Endpoint support analyst, MDM administrator, Desktop support technician. No current vacancy or hiring requirement is asserted.

Interview: What evidence would you require before declaring an enrolled device compliant?

## Sources
- [Microsoft Intune documentation](https://learn.microsoft.com/en-us/intune/)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 5, Topic 6, Topic 11
