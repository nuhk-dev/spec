# The Nuhk specification

**Your own spook, working for you.**

Nuhk is a self-hosted home security system. It records video from network
cameras continuously, detects objects in that video, raises events, and
delivers alerts. People watch live, review history, export clips and, where
the hardware supports it, talk through the camera.

Nuhk is Kubernetes-native. It is built from small, independently deployable
components that meet only through versioned APIs and events. It is designed
to run on ordinary, inexpensive hardware, including second-hand servers and
older accelerators, and to keep working when parts of it fail.

The name is Estonian for a spook. This one is yours. It is local by default, and it works on your behalf.

## Status

This document is a **specification**. It states the intended behaviour of
the system; it is not a description of shipped software. At the date below,
implementation had not begun, the web and mobile designs were approved as
mock-ups, and the verification programme described in chapter 13 had not
run.

Where a requirement depends on a decision that is not yet made, it is marked
**Undecided** and listed again in chapter 14. Where a figure is an
expectation to be proved by test rather than a measurement, it is marked
**Target**.

- Version: 0.1 draft
- Date: 29 November 2026
- Licence: MIT

## Licence

Nuhk is open source under the MIT licence. Every first-party component is
MIT-licensed. Third-party dependencies must remain compatible with that
licence: a dependency MUST NOT force Nuhk to comply with the GPL or cause the
GPL to apply to Nuhk source. A dependency that can be shipped independently and
keeps the boundary clear is acceptable. A licence check over every
dependency, including detection model weights, is part of the build.

See NUHK-GOL-002.

## Audience

This specification is written for engineers and contributors who have not
worked on the project. It assumes familiarity with Kubernetes, IP cameras,
streaming media and machine learning inference at a general level, and
explains the system's specific choices. It contains no private operational
detail: no personal names, no network addresses, no installation records and
no measured results from any particular deployment.

## How to read this document

The key words **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**,
**SHOULD**, **SHOULD NOT**, **RECOMMENDED**, **MAY** and **OPTIONAL** are to
be interpreted as described in RFC 2119 and RFC 8174 when, and only when,
they appear in capitals.

Each requirement has a permanent identifier of the form
`NUHK-<AREA>-<number>`, for example `NUHK-REC-001`. Identifiers are never
renumbered or reused. The numeric part is a permanent label, not a reading
order; requirements are grouped by subject. A cross-reference names an
identifier rather than repeating a requirement; each requirement is stated in
exactly one place.

The chapters are:

| Chapter | Subject |
|---|---|
| 01 | Goals, scope and principles |
| 02 | Architecture: layers, components and rules |
| 03 | Recording and storage |
| 04 | Detection |
| 05 | Events and notifications |
| 06 | Cameras and drivers |
| 07 | Identity and security |
| 08 | Configuration and delivery |
| 09 | Capacity and failure |
| 10 | Clients |
| 11 | Evidence and privacy |
| 12 | Recognition |
| 13 | Quality and trials |
| 14 | Undecided items |

Read chapters 01 and 02 first. They define the vocabulary and the rules that
every later chapter assumes. Chapters 03 to 12 are domain chapters and may be
read in any order. Chapter 13 describes how conformance is proved. Chapter
14 collects every question the specification leaves open.

## Conformance

A deployment conforms to this specification when it satisfies every
requirement marked MUST or MUST NOT that applies to it, and can show how it
satisfies each requirement marked SHOULD. Requirements that are marked
**Bonus** are desirable but do not affect conformance.

This document is normative. Where the text of a requirement and the intent
of its chapter appear to conflict, the requirement governs. Where this
document is silent, the behaviour is unspecified rather than forbidden.
