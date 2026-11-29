# 9. Capacity and failure

## Intent

A home deployment grows: more cameras, more detections, a larger disk, a
second server. Nuhk must scale by adding capacity, not by replacing the
system, and it must warn before capacity runs out. Finding out that the system
has reached its limit because it has broken is not acceptable.

Failure is expected. A pod dies, a node is drained, an accelerator overheats,
a database fails over, a site loses its link. Each failure must have a
bounded, stated effect, and the system must recover without losing video.

## Scaling out

### NUHK-CAP-001 — Capacity adds up across nodes

Scale-out MUST be supported. Detector capacity MUST add up across nodes: a
detector pod uses the accelerator available to it, and adding another node
with another accelerator MUST add detection capacity rather than divide the
existing capacity.

A single component MUST NOT become the bottleneck for adding cameras or
detectors. Placement, the bus and the database MUST scale or be sized so that
they do not cap detector or recorder capacity at the target deployment size.

### NUHK-CAP-002 — Warn before capacity runs out

The system MUST warn before capacity is exhausted. The warning MUST include,
at least:

- a warning level as the system approaches its limit;
- an estimate of the time until the limit is reached;
- a warning when the failure of one server would leave insufficient capacity.

The proposed thresholds are 75 per cent and 90 per cent of capacity. They are
**Proposed** and MUST be tuned after measurement.

Warnings MUST use the presentation required by NUHK-DLV-012.

### NUHK-CAP-003 — At the limit, add a pod and rebalance

When a deployment reaches its limit on frames, cameras or accelerator
capacity, it MUST add a pod and rebalance the work without disruption,
without visibility to the people using the system, and without losing video.

The only exception is the total resource limit of the system: when there is no
free node, accelerator or decoder to use, no additional capacity can be
created. That condition MUST be warned about in advance (NUHK-CAP-002).

### NUHK-CAP-008 — Crash gaps are bounded

A crash MAY leave a short gap in a camera's recording. The targets are:

- under 10 seconds for the loss of a recorder pod;
- under 30 seconds for the loss of a server.

These figures are **Targets**. They MUST be proved by test (chapter 13) and
MUST NOT be presented as measurements until they are.

### NUHK-CAP-009 — No gap for critical cameras (bonus)

**Bonus.** Cameras marked critical SHOULD have no gap when a recorder pod
fails, without storing the video twice.

The proposed mechanism is that two recorders connect to the camera; one
writes, and the other holds recent video in memory only. If the writing
recorder fails, the second takes over from the last finished segment. No
second copy of the video is written to storage.

## Placement and leases

The following mechanism is **Proposed**.

- Recorder ingest pods, detector pods and tracker pods register their capacity
  and renew leases.
- Placement assigns cameras to pods. It asks Kubernetes for another pod when
  the pool passes its high mark and a free node, accelerator or decoder
  exists. It never adds a pod that would only share a fully used accelerator.
- A planned move connects the new pod, reaches a keyframe and starts writing
  before the old lease ends. The library trims the overlap, so no video is
  missing when the camera accepts a second connection.
- A crash is handled by lease expiry: another pod takes the camera. Placement
  watches leases rather than Kubernetes node timeouts, because node timeouts
  are slower, and it keeps headroom in running pods.
- A lease number only rises. Segments carry it, so a frozen pod that wakes
  cannot replace its successor's video; any extra segments it writes are
  discarded.
- If placement, the bus or the database is down, pods keep the cameras they
  already hold. Ingest keeps writing and announces its segments later.

### NUHK-CAP-007 — Alerts and waits name the real cause

When a request waits on a shared resource, or an alert reports a problem, the
message MUST name the actual holder or cause. It MUST NOT report a generic
timeout or a symptom when the system knows which component, lease or
operation is responsible.

## Degradation order

When capacity is short, the system MUST shed work in this order:

1. detection samples less often;
2. live viewing quality drops;
3. exports wait;
4. recording is affected last.

People MUST be warned before step 1 begins (NUHK-CAP-002).

## Deployment topologies

### NUHK-CAP-004 — Hybrid deployments

Nuhk MUST support a hybrid topology: for example, an on-premises node running
the recorder and the detector, with the API and archival storage in a cloud.

Components MUST be placeable across sites over a wide-area network. The
on-premises-only topology MUST be the first deliverable; the hybrid topology
MAY follow.

In a hybrid deployment, cameras, recorder, detector, tracker, placement and a
bus MUST stay beside the cameras. The API, events and archive MAY move. The
bus MUST store and forward across the link. Video MUST cross the link only
when it is requested or when a clip is copied off-site.

### NUHK-CAP-005 — Cheap hardware is the target

Nuhk MUST be designed to run on-premises on inexpensive second-hand hardware.
A large multi-node cluster is the exception, not the assumption.

### NUHK-CAP-006 — An appliance installer

Nuhk MUST provide a Talos-based appliance: the operating system layer and
Nuhk on top, installed from scratch by a project-provided installer.

The installer MUST be usable on a single machine and on a small cluster. It
MUST state the data-protection choices and limits described in chapter 3.

## What each failure does

| Fails | Recording | What people notice |
|---|---|---|
| Any one stateless pod | Continues | Nothing |
| A recorder ingest pod | A gap on its cameras, **Target** under 10 seconds | A short gap |
| A detector or accelerator | Continues | Detection moves, or samples less often; a warning |
| Placement, the bus or the database | Continues | Alerts and settings wait, then catch up |
| Authentication | Continues | Signed-in sessions last until their tokens expire |
| One storage disk | Continues | A warning |
| The only server | Stops | Everything, until it returns; footage survives |
| The boot disk | Stops | Rebuild, then recover with the recovery material |

Database failover behaviour is specified in NUHK-SEC-006. Storage and boot
recovery are specified in chapter 3. The accepted limits of a single-server
installation are specified in NUHK-REC-009 and NUHK-REC-010.
