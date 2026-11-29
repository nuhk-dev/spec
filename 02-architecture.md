# 2. Architecture

## Intent

Nuhk is a set of small services on Kubernetes. Each service has one duty, its
own repository, its own deployment chart and its own data. Services meet only
through versioned APIs and through events on a message bus. No service reads
another service's database, mounts another service's files or calls a private
endpoint. This is what makes it possible to replace, scale or lose one part
without disturbing the rest.

The system is organised in layers. A layer may call the layer below it; it
must not reach around it. Clients speak to the gateway and the public API.
The public API composes application services. Application services use media,
detection and control services, and all of them use the database, the bus and
the shared filesystem.

## Layers and components

| Layer | Component | Duty | Scales by | Owns |
|---|---|---|---|---|
| Clients | web | Management interface; static files served from its own pods | replicas | nothing |
| | mobile | Phone and foldable applications | not applicable | a disposable cache |
| | wall display | A view-only sign-in of the web client; not a separate repository | not applicable | nothing |
| | AI tools | External assistants, through the MCP server | not applicable | nothing |
| Edge | gateway | TLS, routing, rate limits; a Cloudflare tunnel or an existing gateway | replicas | nothing |
| Access | auth | Every human sign-in and every machine token | replicas | accounts, clients, keys |
| Application | api | The one public API; composes the other services and holds no rules of its own | requests | nothing |
| | config | Settings, history, pull requests, drift | replicas | settings |
| | cameras | Places, devices and jobs; one driver pod per camera type and firmware | jobs | places, devices |
| | events | Events, the numbered change feed and read marks | replicas | events |
| | alerts | Modes, schedules and per-account rules | replicas, by event | rules |
| | notify | Delivery; one pod per channel | queue depth | delivery log |
| | audit | Append-only, hash-chained record of every request; signing for evidence | replicas | audit log |
| | health | Metrics, capacity forecasts and warnings | one | metrics |
| Media | recorder | Ingest pods record and restream; library pods index, play back and apply retention | cameras; requests | all recordings on the shared filesystem |
| | live | Live viewing and talk to web and phones | viewers | nothing |
| | export | Clips, boxed clips, clip-of-clips, watermark and evidence packs | queue depth | exports until fetched |
| Detection | detector | One image per engine; decode, prepare and infer on one accelerator | accelerators | nothing |
| | tracker | Tracks, zones and thresholds; opens and closes events | cameras | recoverable track state in the bus |
| Control | placement | Which pod holds which camera; scaling and capacity | one active, one standby | leases in the bus |
| Optional | mcp, assistant, importer, benchmark, follow, faces | As named | replicas | their own |
| Delivery | chart, installer, contracts, kit, conformance | Not running components | not applicable | not applicable |

Kubernetes, the storage system, the database and the bus are platform, not
part of Nuhk. They are named in this specification only as interfaces, except
where a product is required for a reason given in the relevant chapter.

## Core rules

### NUHK-SYS-001 — Kubernetes-native and containerised

Every Nuhk service MUST run as a container on Kubernetes. Nuhk MUST NOT
require a runtime that is not available on a conformant cluster.

### NUHK-SYS-002 — Components split by duty and horizontally scalable

Components MUST be split by duty, not by convenience. Each component SHOULD
be horizontally scalable by adding replicas, except where a duty is
inherently singular, such as placement, which runs as one active instance
with one standby.

### NUHK-SYS-003 — Everything is an API

Every interaction between components MUST be an API call or an event.
Inter-service calls MUST be protected with standard machine-to-machine
tokens.

### NUHK-SYS-004 — No back doors and no shared data

Components MUST communicate only through APIs, queues or the notification
bus, in any combination. A component MUST NOT read or write another
component's database, share a table, share a file, or expose an internal
endpoint for another component to call.

### NUHK-SYS-005 — One repository per component

The system MUST be a microservice architecture at the level of duty
components: recorder, detector, API, web interface, assistant and so on.
Each component MUST have its own repository.

Pluggable modules live in their component family's repository: camera drivers
in the cameras component, notification channels in the notifications
component, detection engines in the detector component. Each module MUST
still build its own image and run in its own pod.

### NUHK-SYS-006 — Independent and fault-tolerant

Every component MUST stand on its own, MUST be upgradeable on its own, and
MUST tolerate the failure or upgrade of every other component without losing
data or corrupting its own state.

### NUHK-SYS-007 — Stateless wherever possible

A component SHOULD hold no state that it cannot rebuild. Durable state MUST
live in the database, the bus or the shared filesystem, never in a pod's
local filesystem.

### NUHK-SYS-008 — Streaming, recording and the API are stateless

The streaming, recording and API components MUST be totally stateless. A pod
MUST be replaceable at any time without loss of configuration or of recorded
video. A planned replacement MUST NOT leave a gap where the camera accepts a
second connection; a crash is bounded by NUHK-CAP-008.

### NUHK-SYS-009 — Deployments, never StatefulSets

Nuhk's own workloads MUST run as Deployments and MUST NOT use StatefulSets.
This applies equally to third-party software that Nuhk ships: a bundled
operator or chart MUST NOT create a StatefulSet.

Durable state MUST be reached through a backing-service interface that the
deployment provides, not through a workload's identity or its node-local
disk.

### NUHK-SYS-010 — Replace before stopping

A component upgrade MUST launch and validate the new version before stopping
the old one. A failed validation MUST leave the old version serving.

### NUHK-SYS-011 — Client-side front end

The web interface MUST be entirely client-side. It MUST be served as static
files from its own pods and MUST obtain all data by calling the API.

### NUHK-SYS-012 — Architecture is documented and kept current

The system MUST have a maintained architecture diagram and description
covering components, their place in the stack, the database, the API, the
message bus and queues, storage, the web front end, the mobile applications
and the notification flow.

The first version of the diagram MUST follow the approved interface mock-ups,
including the foldable-device mock-up. The diagram and this specification MUST
be updated when the architecture changes.

### NUHK-SYS-013 — One PostgreSQL per deployment

A deployment MUST use one PostgreSQL server, with a separate database and a
separate login for each component that needs one. The server MAY be split
into more than one if a measured need arises, and MAY run in a
high-availability configuration.

Sharing the server MUST NOT become a way to share data: a component MUST NOT
read another component's database (NUHK-SYS-004).

### NUHK-SYS-014 — NATS JetStream is the bus

NATS JetStream MUST provide the message bus, the work queue and the lease
store.

### NUHK-SYS-015 — Valkey is a cache only

Valkey MAY be used only as an in-memory cache. If it is unavailable, a
component MUST fall back to the database. Valkey MUST NOT hold the only copy
of any data.

Valkey is not required. It SHOULD be left out until a measurement shows that
it is needed (NUHK-GOL-003).

### NUHK-SYS-016 — Language choice

No implementation language is mandated. A language MUST be fast, efficient,
free of duplication and used according to its accepted best practice.

The settled and provisional choices are:

| Area | Language | Status |
|---|---|---|
| Web, phone, push relay | TypeScript | Settled by React Native and Cloudflare Workers |
| Media, placement, tracker | Go | Provisional until the language trial (chapter 13) |
| Ordinary application services | Go or TypeScript | Undecided |
| Sign-in component | Go or TypeScript | Undecided |
| Detector driver | Python, C++, Rust or Go over a C++ shim | Undecided |
| Media and control in Rust | Rust | Undecided; enters the language trial on equal terms |

C, C++ and CUDA code arrive with accelerators and encoders. They MUST be
treated as first-party code for the purpose of quality gates (chapter 13).

### NUHK-SYS-017 — Multi-language justification

A multi-language implementation MUST be justified. The justification MUST
show why one language is not sufficient, MUST prove the mechanical
guardrails, tests and standards that keep the languages consistent, and MUST
be challenged by two independent reviewers of different model families before
the choice is accepted.

## Media path

The media path is the part of the system that must keep working when
everything else is degraded.

1. A camera's main stream is held by one recorder *ingest* pod, the pod that
   holds that camera's lease. Cameras see one connection, except during a
   planned handover.
2. If a camera has a privacy mask that the camera itself cannot apply, the
   stream is decoded, masked and re-encoded before anything is written or
   restreamed. This costs a hardware encoder session and is refused when no
   session is free. Where the driver reports native masking support, the mask
   is applied in the camera (NUHK-EVP-002).
3. Unmasked video is not transcoded. Ingest writes short, self-contained
   segments to the shared filesystem under a temporary name, syncs, hashes,
   signs and renames them. A segment's name carries the camera, the start
   time, the lease number and the hash, so the index can be rebuilt from the
   files alone.
4. Ingest restreams the same compressed packets to the detector and to live
   viewers over gRPC.
5. Library pods, in the recorder component, are the only other component that
   mounts the recording filesystem. Every other component reads video through
   the library API.
6. The original is never altered. Watermarks are applied to exports; the
   original is protected by its signed hash chain (NUHK-EVP-001).

Segment duration is 2 to 4 seconds. This is a proposed figure and may change
with measurement.

## Detection path

Compressed packets are sent to the detector, not raw frames: a raw frame is
far larger than the compressed video that produced it. The detector decodes
on the accelerator, samples, tiles, prepares and infers there, and publishes
boxes only (chapter 4).

A detector pod owns one accelerator and advertises the capacity it measures
at start-up, after checking its answers against the reference engine. CPU
detectors expose the same API with a smaller capacity figure. The tracker
consumes boxes and needs no accelerator; its state is checkpointed in the bus
so that a camera moved to another pod resumes its tracks.

Accelerator generations differ. Older cards are supported by engines pinned
to older toolkits, and each generation ships as its own image. Throughput per
card is unknown until the benchmark runs on the target hardware (chapter 13).

## Placement

Recorder ingest pods, detector pods and tracker pods register their capacity
and renew leases. Placement assigns cameras to pods and asks Kubernetes for
another pod when the pool passes its high mark and a free node, accelerator
or decoder exists. It never adds a pod that would only share a full
accelerator.

A planned move connects the new pod, reaches a keyframe and starts writing
before the old lease ends. The library trims the overlap. A crash is handled
by lease expiry. Lease numbers only rise, so a frozen pod that wakes cannot
overwrite its successor's video. These mechanisms, and their targets, are
specified in chapter 9.

## Events and notifications

The tracker opens an event on the bus. The events service stores it and
assigns the next change number. The alerts service decides who should be
told. The notify service delivers. The push message carries an event
reference and nothing else; the application then asks the API for that event
and for everything since its last change number.

The stored change and its announcement are written in one transaction, so
neither can exist without the other. Chapter 5 specifies the details.

## Settings

The web interface calls the API, which calls the config service. A change is
validated, stored, announced on the bus and opened as a pull request against
the configuration repository. Pods apply changes live. No component reads
another component's settings table. Merging the pull request keeps the
change; closing it undoes the change (NUHK-DLV-006).

## Sign-in

People sign in with OpenID Connect and PKCE. Machines use client credentials
and receive tokens valid for five minutes, scoped to one audience per called
component. Every component validates every token itself; network policy is a
second layer, not the first. The gateway is not trusted to vouch for anyone.
Chapter 7 specifies the identity engine.

## Networks

Only the recorder ingest pods, the live talk pods and the camera driver pods
join the camera network. Cameras reach nothing else. Only the gateway is
reachable from the local network or from the internet tunnel. Chapter 6
specifies the network layout.

## Sites

One site is the default. In a hybrid deployment, cameras, recorder, detector,
tracker, placement and a bus stay beside the cameras, while the API, events
and archive may move to another site. The bus stores and forwards across the
link. Video crosses the link only when someone asks for it or when a clip is
copied off-site. Chapter 9 specifies the hybrid requirements.
