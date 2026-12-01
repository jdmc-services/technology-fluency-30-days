# Topic 11: Identity and Access Management

**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**

## Opening question
Who should be allowed to perform this action, and for how long?

## Explain
Identity establishes who or what is requesting access; authorization determines permitted actions. MFA strengthens authentication but does not fix excessive privileges. Roles, federation and privileged-access workflows help govern access across applications. Joiner, mover and leaver processes keep privileges aligned with current responsibilities. Service identities also need owners, scoped permissions and lifecycle review.

## Supporting technologies
- **Authentication and MFA:** Verify the identity with appropriate factors.
- **Authorization and roles:** Limit actions to business need.
- **SSO and federation:** Trust identity assertions across defined boundaries.
- **Privileged access:** Make elevated permissions controlled, time-limited and auditable.

## Scenario
A Northstar temporary instructor should read course materials but cannot export all learner records or administer identities.

```text
role,read_course,export_records,manage_users
instructor,allow,deny,deny
registrar,allow,allow,deny
identity_admin,deny,deny,allow
```

## Hands-on procedure
1. Copy the role matrix and identify allowed and denied actions for a temporary instructor.
2. Add start and end dates for temporary access; identify an owner who can approve it.
3. Trace a sign-in through identity provider, application role and audit record.
4. Create three synthetic access requests: legitimate reading, prohibited export and expired access.
5. Evaluate all three with explicit reasons; a successful MFA challenge must not override the role decision.
6. Write a review and removal procedure including active-session handling where supported.

## Expected reasoning and limits
The instructor can read only while access is valid. Bulk export and user administration remain denied after MFA. Expiration needs application/session verification, not only a date in a spreadsheet.

## Best practices
- Review roles and service identities periodically.
- Use strong supported MFA and restrict emergency access.
- Separate privileged and routine work.
- Verify both allowed actions and denied actions after role changes.

## Vendors, projects and learning
- [Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/): Identity documentation
- [Okta](https://developer.okta.com/docs/): Identity platform documentation
- [Keycloak](https://www.keycloak.org/documentation): Open-source identity documentation

## Optional technical extension
In a disposable identity lab, create non-personal test users and roles, test denial and remove the users. Review external tool requirements before installation; do not connect a real directory.

## Career practice
Relevant role families to investigate: IAM support analyst, Identity administrator, IT support analyst. No current vacancy or hiring requirement is asserted.

Interview: Why does MFA not solve excessive access?

## Sources
- [NIST Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)

## Portfolio evidence
Use the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.

## Suggested prerequisites
Topic 2, Topic 6
