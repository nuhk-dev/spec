# 4. Detection

## Intent

Detection turns recorded video into events without becoming a dependency of
recording. A detector reads the same compressed stream that the recorder
writes, decodes it on an accelerator, samples it, runs an inference engine,
and publishes boxes. A separate tracker turns boxes over time into tracks,
applies zones and thresholds, and opens events.

The detector must not care which accelerator it runs on. Engines are chosen
from a list, each engine is a small image with a stable API, and a new
accelerator generation is supported by adding an engine rather than by
changing the rest of the system.

## Engines

### NUHK-DET-001 — Engines behind one API

Detection engines MUST be reachable through one API and MUST be selectable
from a list. The API MUST NOT depend on whether the engine runs on an
accelerator or on a CPU.

Before an accelerated engine serves traffic, it MUST check its answers
against a reference result and MUST refuse to serve if they do not match.

### NUHK-DET-002 — Hardware independence

The detection engine MUST be independent of the accelerator vendor and model.
Nuhk MUST provide GPU and CPU consumer pods behind the same API, and the list
of engines presented for selection MUST be a property of the deployment, not
of a particular machine.

### NUHK-DET-003 — Older hardware is a target

Nuhk MUST perform on ex-datacentre and ex-office hardware with older CPUs and
accelerators. Modern accelerators are possible but are not assumed.

The target accelerator classes are the NVIDIA P4, P100, V100 and T10. These
are target classes only; the specification does not require any particular
card to be present.

Throughput on any card is **Undecided** until the benchmark in chapter 13
runs on the target hardware.

### NUHK-DET-015 — One small image per engine

Each detection engine MUST ship as its own small container image. An engine
MUST NOT require the whole detection component's build to be deployed.

### NUHK-DET-016 — Preparation happens on the accelerator

Frame preparation MUST happen on the accelerator before any reduction in
numeric precision is considered.

## Sampling and inference

### NUHK-DET-004 — Sampling and consecutive samples

Detection MUST sample each camera at a configurable rate. A default of five
samples per second is **Proposed**.

An alarm MUST require a configurable number of consecutive samples to contain
the object inside an armed zone. A single sample MUST NOT raise an alarm
unless that number is configured to one.

### NUHK-DET-005 — Tiled inference for wide views

For wide cameras, detection MUST also cut the frame into overlapping tiles in
addition to processing the whole frame, and MUST merge boxes that describe
the same object. Tiling exists so that small or distant people are found.

### NUHK-DET-006 — Start and hold thresholds

For each camera and each object type, detection MUST apply two thresholds:

- a **start threshold** at or above which a track is started and an alarm may
  be raised;
- a lower **hold threshold** at or above which an existing track is kept.

### NUHK-DET-007 — Object types

Detection MUST support people, vehicles and animals as an object group, and
MUST allow further object types to be added.

## Tracking and zones

### NUHK-DET-008 — Tracking over time

Detection MUST maintain an object's identity over time. A stationary object
MUST NOT raise an alarm by remaining still, unless the choice below includes it.

For each camera, the configuration MUST choose which objects may alarm:

- moving objects only;
- moving objects, plus people even when stationary;
- all objects.

### NUHK-DET-009 — Zones

Detection MUST support zones with a per-zone selection of object types. A
zone MUST be able to be an exclusion zone that ignores chosen object types.
Detection MUST be switchable on and off per camera.

Zone geometry MUST reach the frame's edge; the editor MUST allow points to be
placed on the edge (NUHK-CAM-012).

### NUHK-DET-010 — Boxes are metadata

Boxes MUST be stored as metadata and time-synchronised to the video. Nuhk
MUST NOT record a second, pre-annotated video stream for this purpose.

Boxes MUST be drawn over live and recorded video. Boxes for a track that has
ended MUST fade. The frame that raised an alarm MUST be identifiable.

## Boxed output

### NUHK-DET-011 — Boxed stream and boxed export

Nuhk MUST provide a boxed stream for the wall display (NUHK-CLI-013).

Nuhk MUST provide a boxed export, encoded on an accelerator. A boxed export
MUST be deleted once it has been fetched, or one hour after it was produced,
whichever comes first.

A boxed export on a machine without an accelerator requires an encoder whose
licence meets NUHK-GOL-002. The encoder is **Undecided** (chapter 14).

### NUHK-DET-012 — Detection history

Detection history MUST be kept for a configurable period.

The default period is **Undecided** (chapter 14).

## Accuracy

### NUHK-DET-013 — Benchmark harness

Nuhk MUST include a benchmark harness that runs engines, runtimes and
accelerators against recorded frames and compares the results with labels
made by eye. For each combination it MUST report:

- objects found;
- objects missed;
- false positives;
- speed.

### NUHK-DET-014 — Accuracy is measured against labels made by eye

Accuracy MUST be measured against labels made by eye, never against another
run of the same model. False positives on known spots MUST be treated as a
first-class result, not discarded as noise. Every engine MUST be scored
before it can be selected in a deployment.

The benchmark MUST be runnable on recorded frames without a camera and
without writing to the recording store.

## Cross-camera tracking (bonus)

### NUHK-DET-017 — Clip of clips

**Bonus.** Nuhk SHOULD discover automatically where camera views overlap. On
request, it SHOULD track one object across cameras and export either:

- a **clip of clips**: one clip containing every shot of that object in order;
  or
- each camera's shots as separate clips.

Cross-camera tracking MUST NOT depend on recognition of people
(NUHK-RCG-001).

## How the detection path works

The following mechanism is **Proposed**.

- Compressed packets go to the detector, not raw frames. A raw frame is far
  larger than the compressed video that produced it.
- The detector decodes on the accelerator, samples, tiles, prepares and
  infers there, and publishes boxes only.
- A detector pod owns one accelerator. It advertises the capacity it measures
  at start-up, after the reference check in NUHK-DET-001. A CPU detector
  exposes the same API with a smaller capacity figure.
- The tracker consumes boxes and needs no accelerator. Its state is
  checkpointed in the bus, so a camera that moves to another pod resumes its
  tracks.
- Older accelerator generations use engines pinned to older toolkits, and
  each generation ships as its own image. A generation that loses toolkit
  support is a known risk (chapter 14).

Placement and scaling of detectors are specified in chapter 9. The language
of the detector driver is **Undecided** (NUHK-SYS-016 and chapter 14).
