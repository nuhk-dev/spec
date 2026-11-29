# 13. Quality and trials

## Intent

Much of the code is written with automated agents and is not reviewed line by
line by a person. Quality is therefore proved by machinery: tests written from
the contract, independent checks, conformance runs on a real cluster, and
trials that compare options before a choice is made.

## Quality requirements

### NUHK-QLT-001 — Quality is proved without an author's review

Correctness MUST be established without relying on the author of a change to
review it. The following MUST be part of the delivery pipeline:

- contract tests on both sides of every API;
- a reference camera simulator that can stand in for real hardware;
- a conformance suite that runs on a real cluster;
- speed and memory budgets that fail the build when exceeded;
- static analysis and a race detector;
- licence and vulnerability checks over code, images and model weights;
- tests written from the contract by a worker other than the one that wrote
  the implementation;
- one plain pass-or-fail page that summarises the result for a non-engineer.

The conformance suite MUST kill each pod, pull each network, fail each disk
and upgrade each component while recording, and MUST count the missing frames.

### NUHK-QLT-002 — Independence is defined

An independent check MUST be performed by a mechanism that cannot share the
author's assumptions, or by a reviewer from a different model family. A
different worker of the same model family MUST NOT be treated as independent.

### NUHK-QLT-003 — Trial discipline

Every trial MUST be written down before it runs, stating:

- the question;
- the pass mark;
- what result would change the decision.

Every trial MUST be run at least three times. A difference smaller than the
spread between identical runs MUST be treated as no difference.

Workers MUST NOT see the hidden tests. Hidden tests MUST be written by a model
of a different family from the worker being tested.

Failures MUST be kept and reported. A claim that something cannot work MUST
cite a primary source and describe a workaround that was tried
(NUHK-GOL-004).

### NUHK-QLT-004 — No eager frameworks in shipped engines

A shipped detection engine MUST NOT use an eager, step-by-step framework,
whatever the implementation language. Shipped engines MUST use a compiled or
graph-executed runtime.

### NUHK-QLT-005 — Caches and redistribution terms

Engine caches MUST have a home on shared storage, not on a node's local disk
(NUHK-REC-011).

The redistribution terms of every accelerator vendor MUST be read and
satisfied before an image containing vendor components is published.

## What the trials establish

The following trials are the programme by which the open choices in this
specification are settled. At the date of this document, none has run.

### Trial 1 — Which language lets a worker ship the fewest defects

**Question:** which language lets a worker whose output is not reviewed ship
the fewest defects?

**Briefs:** ten tasks, with the same words for every language:

1. a lease with fencing;
2. an fMP4 segment writer with crash recovery;
3. an RTSP client against a simulator;
4. an HTTP service with PostgreSQL and permissions;
5. a NATS consumer with an outbox;
6. token validation;
7. a change feed for "since N";
8. retention that never fills the disk;
9. a camera driver against recorded exchanges;
10. WebSocket fan-out with slow readers.

**Languages:** Go, Rust and TypeScript. Two engine briefs are also written in
Python and C++.

**Runs:** three runs per brief per language, plus three runs of the two engine
briefs in each of Python and C++.

**Scoring:** hidden tests measure passes at the first attempt, passes after one
round of failures, defects by severity, suppressions added, turns and cost.
Each survivor is then run under faults: killed mid-write, full disk, clock
jump and slow network.

**Reading the result:** a language with more critical defects than another,
beyond the spread between runs, is out for that kind of work. A tie goes to
fewer languages overall.

**Needs:** CPU only, and a build pool.

### Trial 2 — Sign-in libraries

Each candidate library is run with the smallest real server through the
OpenID conformance suite, covering the Basic, Config and logout profiles, and
then through the same attack tests.

**Pass mark:** no failures in the profiles the system uses. A tie follows
trial 1.

**Needs:** CPU only.

### Trial 3 — Detector, in stages

Each stage can end the trial.

- **a. Decode on the card.** Real H.264 and H.265 packets, decoded with NVDEC
  and never leaving the card, on the P100 and V100. How many streams at the
  chosen sample rate? The ways tried MUST include PyNvVideoCodec, DALI, the
  NVIDIA Video Codec SDK from C++, FFmpeg with CUVID, and GStreamer. If no way
  works on a card, that card's design changes.
- **b. One process against several.** With TensorRT, compare overlap, threads,
  processes and multi-process service. This separates the interpreter lock
  from missing overlap.
- **c. Many cameras at once.** Eight, sixteen and thirty-two cameras, reporting
  the 95th and 99th percentile delay and the host CPU cost.
- **d. What is left for a language.** The best cell in Python, then C++, then
  Go and Rust over the same shim, measuring only the remaining difference.
- **e. Untried combinations.** Card preparation with an older TensorRT, a
  smaller input size with copies, card preparation on the P100, and one tried
  cell each for LibTorch, the ONNX Runtime providers, ncnn and OpenVINO.

Accuracy is fixed before throughput: D-FINE-l and D-FINE-x at FP16 against the
by-eye labels, with their licences checked.

**Needs:** about a day on each target card, in booked windows.

### Trial 4 — Recorder

In the languages that survive trial 1: sixteen simulated cameras for
seventy-two hours on one server with Ceph on three disks in a 2+1 scheme.

The run kills pods, pulls a disk, fills the disk, jumps the clock and upgrades
a component under load.

**Pass mark:** no missing frame in a planned move; crash gaps under ten
seconds for a pod; memory and write delay within budgets set from the first
runs.

**Needs:** a server with three disks.

### Trial 5 — Guardrails

Defects are planted in trial 1's survivors by a model family that cannot see
the quality rules. The trial reports what each guard caught, by class, with
the sample size. Misses become new guards and are rerun with new defects.

A small defect count is a smoke test, not proof of a high detection rate. The
sample size MUST be reported with every claim.

### Trial 6 — Phone

One Expo application on a foldable phone, an ordinary phone and an Android
phone, exercising:

- live video;
- hold-to-talk;
- a doorbell call;
- fold changes;
- an encrypted push through a Cloudflare relay over HTTP/2.

**Needs:** a developer account for the mobile platforms.

## Order and status

Trials 1 and 2 run together, then trial 3a. Trials 3b to 3e, 4 and 5 follow.
Trial 6 runs at any time after the developer account exists.

No result in this specification is a measurement until the relevant trial has
run and its result has been recorded.

The detector language, the ordinary-service language, the sign-in language
and the use of Rust for media and control remain **Undecided** until their
trials report (chapter 14).
