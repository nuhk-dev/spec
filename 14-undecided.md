# 14. Undecided items

## How to read this chapter

This chapter lists every question that the specification leaves open. An item
here means that the sources do not settle the behaviour; a conforming
implementation MUST NOT present a guess as a requirement. An implementation
MAY choose, but the choice is outside this specification until it is settled
and this document is updated.

Items marked **Proposed** have a stated mechanism that may change without
changing the intent. Items marked **Unknown** are facts about hardware or
performance that measurement must establish. Items marked **Open** are genuine
choices.

## Platform and delivery

- **Encoder for boxed exports without an accelerator (Open).** A boxed export
  normally uses an accelerator (NUHK-DET-011). On a machine without one, an
  encoder is required whose licence meets NUHK-GOL-002. The encoder is not
  chosen.
- **Ingress product (Open).** The system needs an ingress path (NUHK-DLV-009).
  Whether a deployment uses an existing edge gateway, a Cloudflare tunnel or
  another product is not settled.
- **Ordinary application-service language (Open).** Go and TypeScript are both
  candidates (NUHK-SYS-016). Trial 1 reports.
- **Sign-in component language and library (Open).** The language is not
  settled; the library is chosen by trial 2 (NUHK-SEC-002).
- **Opening the secret store (Open).** What opens OpenBao when a server starts
  unattended, with and without a TPM, is not set (NUHK-SEC-007).
- **Detector driver language (Open).** Python, C++, Rust, or Go over a C++
  shim. Trial 3 reports.
- **Rust for media and control (Open).** Rust enters trial 1 on equal terms
  with Go and TypeScript.
- **Multi-language justification (Open).** The justification and its two
  independent reviews are under way (NUHK-SYS-017).
- **Valkey (Proposed).** Valkey is permitted as a cache only and is left out
  until a measurement shows that it is needed (NUHK-SYS-015).
- **Segment duration (Proposed).** Two to four seconds. It may change with
  measurement (chapter 3).
- **Database and bus split or high availability (Open).** One PostgreSQL
  server is the default. Whether a deployment splits it or runs it in a
  high-availability configuration is a deployment choice, not a requirement
  (NUHK-SYS-013).

## Recording and retention

- **Default retention per camera (Open).** Retention is per camera
  (NUHK-REC-003); the default period is not set.
- **Storage reserve for the database and bus (Open).** Retention must leave
  room for them (NUHK-REC-005); the size of the reserve is not specified.
- **Audio defaults (Open).** Audio recording is supported (NUHK-REC-014);
  whether it is on by default, and its retention, are not set.
- **Off-site copy (Open).** Copying important clips off-site is required
  (NUHK-REC-015); which clips, the destination, the encryption and the
  retention are not set.
- **Ceph performance with small segments (Unknown).** The 2+1 and 4+2 schemes
  with many small segments and syncs must be measured on slow disks before
  the defaults are confirmed (NUHK-REC-007). Trial 4 reports.
- **Boot-disk recovery (Proposed).** The recovery file and the wipe-and-
  recover test are proposed (NUHK-REC-008); the exact format is not settled.

## Detection

- **Default sample rate (Proposed).** Five samples per second may change with
  measurement (NUHK-DET-004).
- **Default detection-history retention (Open).** A configurable period is
  required (NUHK-DET-012); the default is not set.
- **Threshold defaults (Open).** Thresholds must be set after measuring
  run-to-run noise (NUHK-DET-014); no default is given.
- **Throughput per accelerator (Unknown).** No throughput figure is stated
  for any card. Trial 3 reports (NUHK-DET-003).
- **Older accelerator support (Unknown).** Older cards lose toolkit support
  over time. Which generations remain supported, and for how long, is not
  settled.
- **Boxed-export encoder (Open).** See the platform list above.
- **Critical-camera gapless recording (Bonus, Proposed).** The two-recorder,
  memory-only mechanism is proposed (NUHK-CAP-009); whether it is built is not
  settled.

## Alerts and notifications

- **Alert-mode semantics (Open).** Home, away and scheduled modes are required
  (NUHK-EVT-003); whether modes are per account or deployment-wide, and their
  defaults, are not set.
- **Doorbell hardware and presentation (Open).** Doorbell rings are required
  (NUHK-EVT-004); the supported hardware list and the way a ring is presented
  are not set.
- **Capacity-warning thresholds (Proposed).** Seventy-five and ninety per cent
  are proposed and must be tuned after measurement (NUHK-CAP-002).
- **Notification retention (Open).** How long delivery records and events are
  kept is not specified.

## Clients

- **Phone framework (Open, conditional).** React Native with Expo is chosen
  conditionally on trial 6 (NUHK-CLI-011). If the trial fails, the choice
  returns to the project.
- **Shared-link defaults (Open).** Expiry, revocation and an optional extra
  secret are not set (NUHK-EVP-005).
- **Recognition UI (Open).** How naming and grouping are presented in the
  applications is not specified beyond the switches and warnings in chapter
  12.

## Recognition and law

- **Face model and weights licence (Open).** No model is chosen; its licence
  must meet NUHK-GOL-002.
- **Legal basis (Open).** Whether naming familiar people or grouping strangers
  is lawful in a particular jurisdiction is not established. The summary in
  chapter 12 is not legal advice.
- **Recognition accuracy (Open).** No accuracy target is set. The detection
  benchmark does not cover recognition (chapter 13).
- **Stranger-group expiry (Open).** Groups must expire (NUHK-RCG-004); the
  period is not set.
- **Deletion mechanics (Open).** How a deletion request is authenticated,
  recorded and proved is not set (NUHK-RCG-004, NUHK-RCG-005).

## Quality and trials

- **Trial outcomes (Open).** Every trial in chapter 13 is unrun. Its result
  settles the corresponding item above.
- **Independent review (Open).** The outcome of the multi-language review is
  not recorded (NUHK-SYS-017).
- **Audit-log retention (Open).** The chain of custody is required
  (NUHK-EVP-003); how long it is kept is not set.

## Unknowns and risks

These are not choices. They are facts that measurement or time will settle.

- Whether each camera accepts a second connection, which a gapless planned
  move requires (chapter 9).
- The encoder cost, and the generation of quality lost, when a camera cannot
  apply its own privacy mask (NUHK-EVP-002).
- Whether the default data-protection schemes perform acceptably with many
  small segments on slow disks (chapter 3).
- How long older accelerator generations remain supported by their toolkits
  (chapter 4).
- The behaviour of the shared database and bus as shared servers under the
  target deployment's load (chapter 2).
