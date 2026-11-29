# 1. Goals, scope and principles

## Intent

Nuhk exists so that a household can run its own cameras, recordings,
detections and alerts, on hardware it chooses. Recording needs no subscription
and no outside service. Parts of the system MAY be placed elsewhere by choice
(NUHK-CAP-004).

The system is designed around a few convictions:

- **Recording is the last thing to break.** Cameras, storage and a recorder
  are enough to record. Every other part of the system may be unavailable
  without stopping the recording of video.
- **The server is the record.** Events, settings and read state live on the
  server. A phone holds a disposable copy. Nothing important exists only on a
  client.
- **People see names, not identifiers.** Every internal identifier is stable
  and every interface speaks in names and plain language.
- **Failure is normal.** Components are replaced while running, nodes are
  lost, disks fail and networks partition. The system is built so that these
  events produce a warning and a short, bounded effect rather than data loss.
- **Simple beats clever.** A component or a dependency that does not earn its
  place is left out. Complexity must be justified by a measured need.

These convictions are not themselves testable requirements. The requirements
below, and those in later chapters, give them force.

## Goals and constraints

### NUHK-GOL-001 — Identity and character

The project is named **Nuhk**, Estonian for a spook. The public tagline is
**"Your own spook, working for you."**

Nuhk is local by default. A hybrid deployment is an extension of that, not a
replacement for it (NUHK-CAP-004).

Branding, documentation and person-facing text MUST NOT present the system as
covert surveillance of other people.

### NUHK-GOL-002 — Open-source licence

Nuhk MUST be released under the MIT licence, and every first-party component
MUST be MIT-licensed.

Third-party code, models and assets MUST be compatible with that licence.
Specifically, a dependency MUST NOT force Nuhk to comply with the GPL or cause
the GPL to apply to Nuhk source. A dependency that is shipped independently and
keeps a clear boundary MAY be used.

The build MUST run a licence check over every dependency and over every
detection model and weight file. A dependency that fails the check MUST fail
the build.

### NUHK-GOL-003 — Simplicity

A component, dependency, service or setting that does not earn its place
SHOULD be left out. New complexity SHOULD be justified by a measured need,
not by a possibility.

### NUHK-GOL-004 — Every option is found and measured

For every design choice the constraints allow, the available options MUST be
found and measured.

A claim that an approach cannot work MUST cite a primary source and MUST
describe a workaround that was tried. An untried approach MUST NOT be
dismissed on the grounds that it is unlikely to win.

### NUHK-GOL-005 — Out of scope: home automation

Integration with home-automation platforms is out of scope for the current
release. In particular, Home Assistant integration is not provided.

### NUHK-GOL-006 — No LAN file sharing

Recordings are not exposed through LAN file-sharing protocols. Viewing inside
the applications and exporting clips are the supported ways to reach recorded
video.

## Scope

In scope:

- continuous recording from IP cameras, with retention and replicated storage;
- live and recorded viewing on the web and on mobile devices;
- object detection, tracking and zone rules;
- events, alert rules, schedules and multi-channel notification delivery;
- camera onboarding, configuration and firmware-specific drivers;
- two-way audio where the hardware supports it;
- evidence marking, chain of custody and encryption at rest;
- optional recognition of people, off by default;
- optional tools: an MCP server, an AI assistant, migration from other
  recording systems, cross-camera tracking and a benchmark harness;
- installation on a conformant Kubernetes cluster, including a single-server
  appliance.

Out of scope for the current release:

- home-automation integration (NUHK-GOL-005);
- LAN file sharing of recordings (NUHK-GOL-006);
- a hosted service operated by the project;
- surviving the loss of a whole server on a single-server installation; this
  is documented as a limitation rather than solved (NUHK-REC-009).

## Design principles

The following principles guide the chapters that follow. They are stated as
intent; the normative requirements are in the chapters named.

1. **One component, one repository, one chart, its own data.** Components meet
   only through versioned APIs and events (NUHK-SYS-004, NUHK-SYS-005,
   NUHK-DLV-002).
2. **Pods are disposable.** Durable state lives only in the database, the
   event bus and the shared filesystem (NUHK-SYS-007, NUHK-SYS-009).
3. **Recording depends on as little as possible:** a camera, a recorder and
   the shared filesystem (NUHK-REC-001, NUHK-SYS-008).
4. **The server is the truth** for events and settings; clients hold a cache
   (NUHK-CLI-012, NUHK-DLV-006).
5. **Nothing is hidden behind a shared table.** A component reads another
   component's data through its API, never through its database
   (NUHK-SYS-004).
6. **Every change is visible and reversible.** Configuration is code, changes
   are reviewed as pull requests, and a rejected change leaves no trace
   (NUHK-DLV-006).
7. **Quality is proved without a reviewer in the loop.** Tests, independent
   checks and conformance runs establish correctness (NUHK-QLT-001).

## Vocabulary

- **Camera** — a physical device that produces video. Its identity (name,
  place, history) is separate from the device that currently provides it
  (NUHK-CAM-010).
- **Recorder** — the component that holds a camera's stream, writes segments
  to storage and restreams the compressed video.
- **Detector** — a component that decodes video, runs an inference engine on
  an accelerator or CPU, and publishes boxes.
- **Tracker** — the component that turns boxes over time into tracks, applies
  zones and thresholds, and opens events.
- **Event** — a record that something of interest happened, with a change
  number that orders it against every other change.
- **Alert** — a delivery of an event to a person through one or more
  channels, subject to that person's rules.
- **Engine** — one detection model and the runtime that executes it.
- **Accelerator** — a GPU or other device that runs inference.
- **Segment** — a short, self-contained unit of recorded video with a
  timestamp and a hash.
- **Lease** — a time-limited claim by a recorder or detector pod to a camera
  or accelerator.
- **Component** — a deployable unit with its own repository and chart.
- **Module** — a pluggable part, such as one camera driver or one notification
  channel, that builds its own image and runs in its own pod.

## Status vocabulary

- **Settled** — the behaviour is required.
- **Proposed** — the mechanism is specified here but may change without
  changing the intent.
- **Target** — a figure to be proved by test.
- **Bonus** — desirable, not required for conformance.
- **Undecided** — the sources do not settle it; see chapter 14.
