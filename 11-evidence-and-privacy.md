# 11. Evidence and privacy

## Intent

Recorded video may need to be used as evidence, and it always contains
private life. Nuhk therefore protects the original, records who did what with
it, encrypts it at rest, and lets a household hide areas that must never be
recorded or shown.

Privacy is the default, not a setting that has to be found. Recognition of
people is off unless it is deliberately enabled (chapter 12). Notifications
are end-to-end encrypted (NUHK-EVT-007).

## Evidence

### NUHK-EVP-001 — Evidence-grade marking

Nuhk MUST produce recordings and exports whose provenance can be
demonstrated. The mechanism is **Proposed**:

- the original recording is never altered;
- every original segment is hashed and signed when it is written, and the
  hashes are chained so that removing or reordering a segment is detectable;
- an export carries a watermark identifying the deployment, the camera, the
  time range and the export;
- an evidence pack can be produced that contains the export, its watermark,
  its hash chain and the relevant audit entries.

The watermark MUST NOT be applied to the original. The original's integrity
rests on its signed hash chain.

What constitutes legal evidence varies by jurisdiction. Nuhk MUST NOT claim
that an export is legally admissible; it MUST make the provenance available
for a court or an investigator to assess.

### NUHK-EVP-003 — Chain of custody

Nuhk MUST log every request against recordings and exports. The log MUST be
append-only and hash-chained, and MUST record at least:

- who made the request, whether a person, a device or a service;
- when it was made;
- what was requested;
- what was returned or changed;
- whether it succeeded.

The log MUST NOT be editable through any interface. Entries MUST be signed
for evidence. An export MUST be accompanied by the audit entries that relate
to it.

The retention period for the audit log is **Undecided** (chapter 14).

### NUHK-EVP-004 — Encryption at rest

All data MUST be encrypted at rest. This includes:

- recorded video and audio;
- the database;
- the message bus;
- exports and evidence packs;
- backups and off-site copies.

Encryption keys MUST be managed by the deployment and MUST NOT be stored with
the data they protect. Recovery keys are exported during setup
(NUHK-SEC-005) and are what make a rebuilt boot disk recover footage
(NUHK-REC-008).

## Privacy

### NUHK-EVP-002 — Privacy masks

Nuhk MUST support privacy masks: areas of a camera's view that are never
recorded and never shown.

A mask MUST be configured per camera. A masked camera's stream MUST be
decoded, masked and re-encoded before anything is written or restreamed,
unless the camera itself applies the mask and the driver reports that it does.

Applying a mask in Nuhk costs a hardware encoder session. If no session is
free, the camera MUST be refused rather than recorded unmasked.

A mask MUST apply to live viewing, playback, exports, boxed streams and any
other output. Recognition MUST NOT process a masked area (NUHK-RCG-001).

A privacy mask hides pixels. It is not the same as a detection exclusion
zone, which only suppresses alarms (NUHK-DET-009). A camera MAY use both.

### NUHK-EVP-005 — Sharing a clip by link

Nuhk MUST support sharing a clip by link, with an expiry and with access
control.

A shared link MUST NOT contain face prints or recognition data
(NUHK-RCG-005). The default expiry period, whether a link can be revoked
before it expires, and whether a link can require an additional secret are
**Undecided** (chapter 14).

Sharing MUST be recorded in the chain of custody (NUHK-EVP-003).

## Privacy principles

The following principles apply across the system:

- **Local by default.** The system belongs to the people who run it, is local to
  them and works on their behalf. Placing parts elsewhere is an extension they
  choose (NUHK-CAP-004).
- **Least access.** An account or device sees only what its permissions allow
  (NUHK-SEC-003).
- **Minimisation.** Recognition is off by default; masks are available; audio
  is configurable (NUHK-REC-014).
- **Encryption in transit and at rest.** Machine and human traffic is
  authenticated and encrypted (chapters 7 and 11).
- **Traceability.** Every access to a recording or an export is logged
  (NUHK-EVP-003).
- **No hidden copies.** An off-site copy is deliberate and recorded
  (NUHK-REC-015); face prints never leave the system (NUHK-RCG-005).

The law on recording and on recognising people differs between jurisdictions
and is discussed in chapter 12. This specification does not give legal advice.
