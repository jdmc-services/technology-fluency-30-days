# Topic 02: Enterprise Networking and Connectivity

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Why can a user reach an address but not an application by name?

## Explain
Networking moves data between endpoints using local links and routed paths. DHCP can supply an address, mask, gateway and DNS setting; DNS resolves names; switching forwards frames; routing connects IP networks. These functions depend on each other but are not interchangeable. OSI provides a seven-layer reasoning aid while the four-layer TCP/IP model more closely groups deployed protocols. Use both to form testable hypotheses, not to assign every real implementation rigidly to one box.

## Supporting technologies
- **OSI layers 1–3:** Physical media; Ethernet/MAC/VLANs; IP and routing.
- **OSI layers 4–7:** TCP/UDP transport; session and presentation concepts; application protocols. Real implementations can cross boundaries.
- **TCP/IP mapping:** Link broadly maps to OSI 1–2; Internet to 3; Transport to 4; Application to 5–7.
- **Name and address services:** DHCP leases configuration. DNS answers names. A valid address alone does not prove name resolution.

## Scenario
Build an isolated Northstar LAN. The portal and clients share one subnet. Diagnose a deliberately incorrect client DNS setting without changing any real network.

```text
item,value
network,192.168.10.0/24
gateway,192.168.10.1
server_DNS_HTTP,192.168.10.10
client_pool,192.168.10.100-149
portal,portal.northstar.test
fault_DNS,192.168.10.99
```

## Hands-on procedure
1. In Packet Tracer, place a router, switch, two PCs and a server. Connect them with appropriate Ethernet links; configure and enable the router LAN interface as 192.168.10.1/24.
2. Give the server 192.168.10.10/24 and gateway 192.168.10.1. In its DHCP service, define a pool starting .100 with 50 clients, mask 255.255.255.0, gateway .1 and DNS .10.
3. Enable server DNS and add portal.northstar.test as an A record for .10. Enable HTTP. Set both PCs to DHCP and record their assigned configuration.
4. Establish a baseline: test gateway reachability, server reachability and portal access by name in the simulated client browser. Note that ICMP success alone does not prove HTTP works.
5. On one simulated PC, retain valid static addressing outside the DHCP pool and change only its DNS to .99. Compare IP access and a fresh name lookup with the unaffected PC; account for cached answers.
6. Restore DNS to .10, retest and save the project. Explain why same-subnet access can still work with an incorrect gateway; add a second subnet only as an extension.

## Expected reasoning and limits
Both clients initially receive valid configuration and open the local HTTP portal. With uncached requests, incorrect DNS breaks name-based access while IP reachability can remain. Correcting DNS restores the name test. This lab does not establish Internet access, encrypted HTTP, inter-VLAN routing or production readiness.

## Best practices
- Reserve infrastructure addresses outside dynamic pools; verify no overlap.
- Document approved resolvers and test resolution separately from reachability.
- Restrict management paths and avoid exposing management services to guests.
- Record the failing test before changing configuration, then repeat it after the correction.

## Vendors, projects and learning
- [Cisco](https://www.netacad.com/cisco-packet-tracer): Packet Tracer simulation and networking learning
- [Microsoft](https://learn.microsoft.com/en-us/windows-server/networking/): Windows Server DNS and DHCP roles
- [HPE Networking](https://www.juniper.net/documentation/product/us/en/mist/): Mist wired, wireless and WAN documentation

## Optional technical extension
Use Simulation Mode to observe ARP, DNS and TCP/HTTP where supported. Map events to OSI/TCP-IP, then add a routed subnet and test its gateway dependence. Packet Tracer enrollment/download is external and UI labels may differ by version.

## Career practice
Relevant role families to investigate: IT support technician, Network technician, Junior network administrator. No current vacancy or hiring requirement is asserted.

Interview: Walk through a user who can access a service by IP but not by name. What would you test before changing anything?

## Sources
- [DHCP overview](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-top)
- [DNS overview](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-overview)
- [Packet Tracer tutorials](https://tutorials.ptnetacad.net/)
- [TCP/IP host requirements RFC 1122](https://www.rfc-editor.org/rfc/rfc1122)
- [DHCP RFC 2131](https://www.rfc-editor.org/rfc/rfc2131)
- [DNS concepts RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 1
