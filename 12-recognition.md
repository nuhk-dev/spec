# 12. Recognition

## Intent

Nuhk may optionally recognise people: naming familiar people, and grouping
strangers seen repeatedly. This is a **Bonus** capability. It is not required
for conformance, it is off by default, and it is never a dependency of any
other feature.

Recognition is treated with caution because it is the part of the system most
likely to conflict with law and with the expectations of people who are
recorded. Nuhk does not decide whether recognition is lawful in a particular
place. It provides switches, warnings and controls, and leaves the decision
and the responsibility with the person who enables it.

## Legal context

The following is a summary of public research, not legal advice.

- In some jurisdictions, a household privacy exemption covers a person
  recording for personal, family or household affairs. The exemption may not
  cover a camera that films public space, even partly.
- Automated identification of faces may be treated as sensitive personal
  information, with obligations around notice, policy and compliance.
- The rules differ between countries, and within a country between states or
  territories.

The specification does not establish whether a particular deployment may use
recognition, and does not resolve the differences between jurisdictions. Those
questions are **Undecided** (chapter 14) and require qualified advice.

### NUHK-RCG-006 — No legal advice and no claim of legality

Nuhk MUST NOT state or imply that recognition is legal in the place where it
is used.

The documentation and the interface MUST make clear that the person enabling
recognition is responsible for complying with the law, and MUST advise
obtaining qualified legal advice before enabling it.

## The two capabilities

### NUHK-RCG-001 — Recognition is an optional module

Recognition MUST be delivered as an optional module. It MUST provide two
capabilities:

- **naming familiar people**, so that a known person can be identified by
  name;
- **grouping strangers**, so that repeated appearances of an unknown person
  can be grouped without being named.

Recognition MUST NOT be required by any other component. Cross-camera tracking
MUST NOT depend on it (NUHK-DET-017). Recognition MUST NOT process a masked
area (NUHK-EVP-002).

### NUHK-RCG-002 — Two switches, off by default, per camera

Naming familiar people and grouping strangers MUST be two separate switches.
Both MUST be off by default. Both MUST be chosen per camera, and MUST be off
by default on every camera.

Enabling either switch MUST NOT enable the other.

### NUHK-RCG-003 — Grouping requires an acknowledged warning

Before grouping strangers is enabled, the person enabling it MUST acknowledge
a warning. The acknowledgement MUST be recorded in the access log with the
time and the account that gave it.

The warning MUST state that grouping may be restricted or prohibited by law,
that Nuhk does not determine whether it is lawful, and that the person
enabling it is responsible.

### NUHK-RCG-004 — Groups expire and can be deleted

A stranger group MUST expire on its own. A group MUST be deletable at once. A
person's recognition data MUST be deletable on request.

The expiry period and the exact scope of a deletion are **Undecided**
(chapter 14).

### NUHK-RCG-005 — Face prints never leave the system

Face prints and recognition data MUST NOT leave the deployment. They MUST NOT
appear in:

- exports;
- shared links;
- off-site copies;
- the MCP server;
- any API response that is not part of the recognition module's own
  authenticated interface.

A deletion under NUHK-RCG-004 MUST remove the face prints it covers from the
deployment, not merely hide them from an interface.

## What is not settled

The following are **Undecided** and are listed again in chapter 14:

- the face model and the licence of its weights;
- whether the legal basis for naming or grouping holds in any particular
  jurisdiction;
- the default expiry period for stranger groups;
- how a deletion request is authenticated and recorded;
- the accuracy target for recognition, which is not covered by the detection
  benchmark in chapter 13.

Recognition remains a bonus. A deployment that does not enable it is fully
conformant.
