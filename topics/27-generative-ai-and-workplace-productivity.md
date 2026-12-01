# Topic 27: Generative AI and Workplace Productivity

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Does a faster draft remain useful after verification and rework?

## Explain
Generative AI produces outputs based on learned patterns and supplied context. Fluent text can contain unsupported claims. A productive workflow defines the task, approved information, output format and verification steps. Measure total effort including review and correction rather than prompt time alone. Do not place workplace, student or private information into an unapproved service.

## Supporting technologies
- **Prompt context:** State task, audience, constraints and format.
- **Grounding and verification:** Check material claims against authorized evidence.
- **Human review:** Keep accountability for the final work.
- **Productivity measure:** Include generation, verification and rework time.

## Scenario
Northstar compares manual drafting with an assisted draft of a fictional support article. Use a scripted mock answer if no approved AI service is available.

```text
method,draft_minutes,review_minutes,rework_minutes
manual,30,5,5
assisted,8,12,7
fact,portal_support_hours,09:00-17:00
mock_claim,portal_support_hours,24_hours
```

## Hands-on procedure
1. Write a prompt requesting a 150-word support article using only the stated support hours and explicitly marking missing facts.
2. Inspect the supplied mock claim of 24-hour support and flag it as unsupported.
3. Revise the draft to preserve 09:00–17:00 hours and an escalation placeholder rather than invent a contact.
4. Calculate total time for each method and the modeled saving.
5. Assess quality separately from time: factual accuracy, completeness, clarity and privacy.
6. Record the prompt, output, corrections and limitations; disclose AI or mock-output use.

## Expected reasoning and limits
Manual total is 40 minutes; assisted total is 27, a modeled saving of 13 minutes (32.5%). That single synthetic comparison is not a real ROI claim. The 24-hour assertion must be corrected.

## Best practices
- Use approved inputs and services only.
- Require sources or explicit uncertainty for factual claims.
- Count review and rework in productivity measures.
- Retain human approval for public or consequential outputs.

## Vendors, projects and learning
- [Microsoft](https://learn.microsoft.com/en-us/copilot/): Copilot learning example
- [Google](https://ai.google.dev/gemini-api/docs): Gemini developer documentation
- [OpenAI](https://platform.openai.com/docs/): Developer documentation; optional service

## Optional technical extension
With an approved tool, compare two prompt designs using only the fictional facts. No API key or paid model is required; the mock-output path completes the core exercise.

## Career practice
Relevant role families to investigate: AI enablement coordinator, Knowledge management analyst, Business operations analyst. No current vacancy or hiring requirement is asserted.

Interview: How would you measure whether an AI-assisted workflow improved both quality and effort?

## Sources
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 15, Topic 26
