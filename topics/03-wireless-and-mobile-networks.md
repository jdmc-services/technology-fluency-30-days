# Topic 03: Wireless and Mobile Networks

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Why does a strong Wi-Fi signal not prove an application will work?

## Explain
Wireless access shares radio capacity and connects clients into a wider network. Signal strength is one input alongside interference, channel use, authentication, DHCP, DNS and upstream reachability. An SSID is a network name, not a complete security boundary. Guest isolation requires policy and testing across the network. A site survey and representative client tests are more useful than relying on advertised access-point speed.

## Supporting technologies
- **SSID and authentication:** Name a service and control who can join.
- **Radio conditions:** Channel overlap, interference, signal and airtime affect performance.
- **Guest segmentation:** Separate guest traffic and deny management access.
- **Roaming and mobile access:** Changing access points or networks can affect active sessions.

## Scenario
Northstar has staff and guest Wi-Fi. Synthetic survey records show one classroom has strong signal but heavy channel use; another has weak signal. Choose distinct investigations.

```text
room,signal_dBm,channel_utilization_pct,portal_pass
A,-48,88,no
B,-78,22,no
C,-55,31,yes
```

## Hands-on procedure
1. Download the synthetic records and identify which room has a coverage symptom and which has a contention symptom.
2. Draw staff and guest paths. State how authentication and network segmentation differ.
3. Write tests for association, DHCP lease, DNS, gateway and application access in that order.
4. Create an access matrix: staff to portal allowed; guests to public services allowed; guests to management denied.
5. Use a local simulator if available to create two SSIDs or separate wired VLAN equivalents. Test allowed and denied flows; do not scan nearby networks.
6. Report the observations needed before moving access points or changing channels. Separate modeled observations from real radio measurements.

## Expected reasoning and limits
Room A suggests contention despite strong signal; B suggests weak coverage. Neither record establishes a root cause without further tests. A guest denial test is necessary even when the SSID differs.

## Best practices
- Survey representative client locations and times; retain channel and signal context.
- Use strong supported authentication and restrict administrator access.
- Verify guest restrictions at the policy boundary rather than trusting the SSID name.
- Check DHCP and DNS before attributing all failures to radio coverage.

## Vendors, projects and learning
- [Cisco](https://www.cisco.com/site/us/en/products/networking/wireless/index.html): Enterprise wireless learning
- [HPE Networking](https://www.juniper.net/documentation/product/us/en/mist/): Mist wireless documentation
- [Ubiquiti](https://help.ui.com/): UniFi networking documentation

## Optional technical extension
On your own approved lab access point, compare a baseline with a changed channel using the same client and location. Record changes and restore the original settings; do not disrupt shared Wi-Fi.

## Career practice
Relevant role families to investigate: Wireless support technician, Network technician, Field support specialist. No current vacancy or hiring requirement is asserted.

Interview: What would you check when Wi-Fi shows full bars but a user cannot reach an application?

## Sources
- [Microsoft networking troubleshooting](https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/networking-overview)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 2
