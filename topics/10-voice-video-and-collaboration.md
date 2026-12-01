# Topic 10: Voice, Video, and Collaboration

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Why can a call connect but have no usable audio?

## Explain
Real-time communication separates signaling from media. SIP can establish a session while RTP media follows a path affected by routing, NAT, firewall policy or endpoint configuration. Codecs and bandwidth matter, but delay variation and loss also influence experience. A session border controller can mediate signaling and media boundaries; it does not remove the need to test representative call paths.

## Supporting technologies
- **SIP and SDP:** Session signaling and media negotiation information.
- **RTP / SRTP:** Real-time media transport; protection depends on configured endpoints and paths.
- **QoS and codecs:** Prioritization and encoding interact with capacity and network behavior.
- **SBC and numbering:** Boundary control and routing require planned ownership and testing.

## Scenario
Northstar has a synthetic call where signaling completes, but a firewall denies an expected media flow. No real phone numbers or emergency-service tests are used.

```text
event,result
SIP_INVITE,received
SIP_200_OK,received
SIP_ACK,received
RTP_path_A,allowed
RTP_path_B,denied
user_report,one_way_audio
```

## Hands-on procedure
1. Separate signaling evidence from media evidence in the supplied record.
2. Draw both media directions and label the policy boundary.
3. List hypotheses for one-way audio: policy, address advertisement, NAT, routing or endpoint behavior.
4. Specify the minimal additional evidence needed before changing policy; do not open all UDP ports.
5. Create a representative non-emergency call test matrix covering inbound, outbound, hold, transfer and agreed failover.
6. Write a controlled correction and rollback plan, with audio verification in both directions.

## Expected reasoning and limits
Successful signaling does not establish usable bidirectional media. The denied media direction supports a policy investigation, but the correct negotiated addresses and ports must be confirmed.

## Best practices
- Test signaling and media separately.
- Use least-privilege media rules based on validated requirements.
- Record quality metrics and user acceptance, not connectivity alone.
- Keep emergency-service validation outside uncoordinated classroom testing.

## Vendors, projects and learning
- [Cisco](https://www.cisco.com/site/us/en/products/collaboration/index.html): Collaboration product and learning example
- [Microsoft](https://learn.microsoft.com/en-us/microsoftteams/): Teams administration documentation
- [AudioCodes](https://www.audiocodes.com/): SBC product example

## Optional technical extension
Analyze an instructor-supplied synthetic packet trace in an isolated lab. Do not capture workplace calls or recordings; record which protocol details are visible and which are inferred.

## Career practice
Relevant role families to investigate: Unified communications support technician, Voice support analyst, Collaboration administrator. No current vacancy or hiring requirement is asserted.

Interview: How would you investigate one-way audio after a successful call setup?

## Sources
- [SIP specification RFC 3261](https://www.rfc-editor.org/rfc/rfc3261)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 2, Topic 3
