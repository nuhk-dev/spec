# 3. Recording and storage

## Intent

Recording is the part of Nuhk that must not stop. A camera, a recorder and the
shared filesystem are enough to keep writing video; every other component may
be unavailable without interrupting the recording of a camera that a recorder
still holds.

Recorded video is the household's primary asset. It is replicated so that a
disk failure does not lose it, retained for as long as the household chooses,
and never altered after it is written. The only supported ways to reach it
are the applications and exports (NUHK-GOL-006).

## Continuous recording

### NUHK-REC-001 — Continuous recording from the main stream

Every enabled camera MUST be recorded continuously, all the time, from its
main stream. The same main stream MUST feed detection; Nuhk MUST NOT open a
second stream to a camera for detection when the first is available
(chapter 2).

Recording MUST NOT depend on motion, detection or any event. A camera with no
detections is still recorded.

### NUHK-REC-002 — Replicated storage and retention

Recordings MUST be stored on replicated storage. Retention MUST be applied by
age, and the oldest recordings MUST be purged when storage reaches its limit.

### NUHK-REC-003 — Retention is per camera

Retention MUST be configurable per camera. One camera's retention period MUST
NOT be forced onto every other camera.

Default retention periods are **Undecided** (chapter 14).

## Storage layout

### NUHK-REC-004 — The recording filesystem is CephFS

Recordings MUST live on a CephFS filesystem. Nuhk MUST NOT require an S3 or
MinIO object store on the same machine.

An S3 connector MAY be provided only if something must be pushed to a cloud
service. It is not planned for the current release, because it adds
complexity without a measured need (NUHK-GOL-003).

### NUHK-REC-005 — Database and bus storage

The database and the message bus MUST use Ceph RBD and MUST share the same
underlying storage disks as the recording filesystem.

Retention MUST keep recordings below a level that reserves enough space for
the database and the bus. The reserve MUST be enforced, not advisory.

### NUHK-REC-006 — Data protection is chosen at setup

The Ceph data-protection scheme MUST be chosen during the initial setup.
Three storage disks are an acceptable minimum for a single machine.

### NUHK-REC-007 — Default data-protection schemes

Unless the installer chooses otherwise, the default scheme MUST be:

| Storage disks | Default scheme |
|---|---|
| 3 to 5 | 2+1 |
| 6 or more | 4+2 |

The scheme applies regardless of the number of servers and MUST be
configurable during setup.

The setup MUST state the consequence of these defaults: with few servers, the
loss of a server can take recordings offline even though no disk failed. That
limit is described in NUHK-REC-012.

### NUHK-REC-008 — The boot disk

The boot disk need not be redundant. A mirrored boot disk is preferred but is
not required.

A rebuilt boot disk MUST recover access to all footage. The state needed to
reattach the storage, including encryption keys, MUST be backed up off the
boot disk and MUST be openable with the recovery material exported during
setup (NUHK-SEC-005).

This recovery MUST be proved by a wipe-and-recover test before release
(chapter 13).

### NUHK-REC-009 — What a single-server installation survives

A single-server installation MUST survive the failure of one storage disk.

It MUST NOT be described as surviving the loss of the server itself. The
installer and the documentation MUST state this limitation plainly.

### NUHK-REC-010 — Disk failure and server failure are different promises

Built-in data protection MUST cover disk failure. Surviving the failure of a
whole server is the responsibility of an advanced deployment that configures
for it.

### NUHK-REC-011 — No state on node-local disks

Durable state MUST NOT live on a node's local disk. Every store MUST be
replicated. A node MUST be able to be wiped and rejoin the cluster with
nothing lost. The boot disk's own state, and the single-server limit, are the
exceptions and are covered by NUHK-REC-008 and NUHK-REC-009.

### NUHK-REC-012 — Recordings survive a server loss in an advanced deployment

In a deployment configured to survive the loss of a server, recordings MUST
survive the loss of any one server.

The default single-site configuration does not promise this. Setup MUST state
the limit (NUHK-REC-007) and the installer MUST NOT imply otherwise
(NUHK-REC-009).

### NUHK-REC-013 — Nothing depends on temporary folders

A component MUST NOT depend on a temporary directory for correctness. Scratch
space MAY be used for work in progress, but its loss MUST NOT lose data,
corrupt a recording or leave the system in an unrecoverable state.

## How video is written

The following mechanism is **Proposed**. It may change without changing the
requirements above.

- Ingest holds one main-stream connection per camera, held under a lease.
- Unmasked video is not transcoded. Ingest writes 2 to 4 second,
  self-contained fMP4 segments under a temporary name, syncs them, hashes and
  signs them, and then renames them.
- A segment's name carries the camera, the start time, the lease number and
  the hash. The index can therefore be rebuilt from the files alone.
- Ingest restreams the same compressed packets to the detector and to live
  viewers. A camera sees one connection except during a planned handover.
- Library pods are the only component besides ingest that mounts the
  recording filesystem. Every other component reads video through the library
  API.
- The original is never altered. A watermark is applied to exports, not to
  the original, and the original is protected by its signed hash chain
  (NUHK-EVP-001).

Privacy masks are applied before anything is written or restreamed; see
NUHK-EVP-002.

## Audio

### NUHK-REC-014 — Audio recording

Nuhk MUST support recording audio from cameras that have microphones.

Whether audio is recorded by default, which cameras enable it and how it is
retained are **Undecided** (chapter 14). Audio is subject to privacy rules in
the same way as video (chapter 11).

## Off-site copies

### NUHK-REC-015 — Off-site copy of important clips

Nuhk MUST support copying important clips to a location off the site.

Which clips are selected, where they are copied, how they are encrypted and
how long they are kept are **Undecided** (chapter 14). An off-site copy MUST
NOT contain face prints or recognition data (NUHK-RCG-005).

## Failure behaviour

| Failure | Effect on recording | What people notice |
|---|---|---|
| Any one stateless component | Continues | Nothing |
| A recorder ingest pod | A gap on its cameras only, **Target** under 10 seconds | A short gap |
| One storage disk | Continues | A warning |
| The only server | Stops until it returns | Everything; footage survives |
| The boot disk | Stops | Rebuild, then recover with the recovery material (NUHK-REC-008, NUHK-SEC-005) |

Capacity limits, degradation order and the warnings that precede them are in
chapter 9.
