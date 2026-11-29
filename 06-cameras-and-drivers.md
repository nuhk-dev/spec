# 6. Cameras and drivers

## Intent

A camera should become useful with as little human work as possible. A
factory-default camera that is reachable on the network should be taken from
an address to a configured, recording device without anyone typing a
password, opening a vendor application or learning the camera's menu.

Cameras differ by type and by firmware. Nuhk therefore treats each
combination as a driver: a small module that knows how to detect the device,
configure it, read settings back and report a refusal. Drivers are pluggable
and ship in the cameras component (NUHK-SYS-005).

A camera's identity is separate from the device that currently provides it.
Renaming a camera, moving it to another place or replacing the hardware keeps
its history and its rules.

## Drivers and onboarding

### NUHK-CAM-001 — Pluggable drivers per type and firmware

Nuhk MUST support a pluggable driver for each camera type and firmware
combination. A factory-default camera MUST be configurable from just its
network address, or by finding it by MAC address in a DHCP pool.

The first driver families MUST be VIGI and Eufy. Further families MAY be
added as modules.

### NUHK-CAM-004 — Zero-touch setup

A driver MUST set every required setting on the camera, read each setting
back, and raise an alert when the camera refuses a setting or reports a
different value. Setup MUST NOT report success unless the read-back matches
what was written.

### NUHK-CAM-005 — What setup configures

Setup MUST cover at least:

- a generated first password, unique to each camera, which is never typed by
  a person and never displayed;
- streams: a plain codec such as H.264, not a vendor-specific variant; a main
  stream at the camera's full size, rate and bitrate; and a substream;
- NTP, time zone and daylight-saving settings;
- cloud access, UPnP and vendor platform services switched off, skipping any
  setting the camera does not have;
- DHCP left on;
- light settings left at their defaults unless a choice is made.

The generated password MUST be stored so that the driver can use it without
exposing it in an interface or a log.

### NUHK-CAM-006 — Taking over a configured camera

A camera that already has a password MUST be able to be taken over. Setup
MUST offer to switch it to a generated password or to keep the existing one.

### NUHK-CAM-007 — Camera changes never restart recording

Adding a camera, deleting a camera, changing a zone or changing a setting
MUST NOT restart recording on any camera. A change made through the interface
MUST NOT be lost or applied twice.

### NUHK-CAM-008 — History follows identity, not hardware

Renaming a camera, moving it to another place, or swapping the physical
device MUST keep its recorded history, its events and its rules.

### NUHK-CAM-010 — Identity is separate from device

A camera's identity (its name, place and history) MUST be separate from its
device record (model, address and password). Hardware MUST be replaceable or
movable without losing history.

### NUHK-CAM-011 — Stable identifiers

Internal identifiers MUST be stable and MUST never be renumbered. People MUST
see names, never identifiers. An identifier that is freed MAY be reused.

### NUHK-CAM-009 — Protocol detection without lockout

A driver MUST detect the device's protocol from the device itself. It MUST be
tested against every firmware variant that has been seen.

A driver MUST NOT lock a camera out through repeated refused logins. After
repeated failures it MUST stop attempting and MUST raise an alert.

### NUHK-CAM-012 — Zones reach the frame edge

Exclusion zones MUST work to the frame's edge, and the zone editor MUST allow
points to be placed on the edge (NUHK-DET-009).

## Audio

### NUHK-CAM-002 — Two-way audio

Nuhk MUST support two-way audio to and from cameras that support it. A
doorbell call builds on this capability (NUHK-EVT-004); push-to-talk in the
applications is specified in NUHK-CLI-006.

Audio is subject to the privacy rules in chapter 11.

## Networks

### NUHK-CAM-003 — The system spans several networks

Nuhk MUST support a layout with at least:

- a private camera network;
- the household local network;
- internet ingress through an existing edge gateway or through a dedicated
  Cloudflare tunnel.

Only the recorder ingest pods, the live talk pods and the camera driver pods
MAY join the camera network. Cameras MUST reach nothing else. The gateway MUST
be the only service reachable from the local network or from the internet
tunnel.

The gateway, authentication, API and application services are specified in
chapters 2 and 7.

## How a driver behaves

The following behaviour is **Proposed**.

- A driver identifies the device's protocol by probing the device, not by
  trusting a model name supplied by a person.
- A driver applies settings in an order that leaves the camera reachable; it
  does not change the address or the credentials in a way that would strand
  the camera.
- A driver records every setting it wrote and every value it read back, so
  that a refusal can be explained.
- Repeated authentication failures back off and then stop, leaving the camera
  available for a later attempt (NUHK-CAM-009).

Camera privacy masks are applied according to NUHK-EVP-002. The camera network
is one of the deployment's required interfaces (NUHK-DLV-009).
