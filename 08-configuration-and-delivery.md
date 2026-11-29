# 8. Configuration and delivery

## Intent

The whole system is described as code. A deployment can be rebuilt from its
repository, every artefact is built by a pipeline, every version is pinned,
and no secret is ever written to a log.

Configuration has two faces that must not diverge. A person changes a setting
in the interface, and the change is applied at once; the same change is
recorded as a pull request against the configuration repository. Merging the
pull request keeps the change; closing it undoes the change. A deployment
that changes the repository directly is detected as drift and shown.

## Repositories and charts

### NUHK-DLV-001 — A master chart manages the system

The whole system MUST be managed by a master Helm chart.

### NUHK-DLV-002 — Every component has its own chart

Each component MUST have its own deployment chart. The master chart MUST
compose the full system from those charts.

A component's chart MUST be installable, upgradeable and testable on its own,
without the rest of the system.

### NUHK-DLV-005 — A public specification

The project MUST keep this specification public and current.

## Configuration

### NUHK-DLV-006 — Settings as code, and in the interface

The whole system MUST be configurable as code through a separate
configuration and deployment repository, and through the interface.

A change made in the interface MUST apply at once and MUST open a pull request
against the configuration repository. Merging the pull request MUST keep the
change. Closing the pull request MUST undo the change.

Drift between the running deployment and the repository MUST be detected and
shown.

### NUHK-DLV-007 — Everything is configurable, and nothing restarts

Everything that can sensibly vary between deployments MUST be configurable
from an administration interface. A single setting change MUST NOT cause a
full service restart.

### NUHK-DLV-008 — Structural changes are background jobs

Adding a camera, deleting a camera, changing zones and similar structural
changes MUST be API-triggered background jobs.

These changes MUST NOT restart recording (NUHK-CAM-007). Detection MUST
adapt to a change on the fly where the change allows it.

## How settings flow

The following mechanism is **Proposed**.

1. The interface calls the API.
2. The API calls the config service.
3. The config service validates the change, stores it, announces it on the bus
   and opens a pull request against the configuration repository.
4. Pods apply the announced change live.
5. No component reads another component's settings table (NUHK-SYS-004).

The config service owns settings, their history, the pull requests and the
drift report. The repository is the durable record; the running deployment is
expected to match it.

## Platform

### NUHK-DLV-009 — Any conformant Kubernetes cluster

Nuhk MUST run on any conformant Kubernetes cluster. Accelerators MUST be
optional.

The cluster's needs MUST be stated as interfaces, not as products:

- storage classes for the recording filesystem, the database and the bus;
- a network attachment for the camera network;
- an ingress path;
- a secret store.

A deployment MAY satisfy these interfaces with any product that meets them.

### NUHK-DLV-010 — Delivery from repositories

Every artefact MUST be built by continuous integration. Every version MUST be
pinned. No secret MUST ever be printed, including in build logs and error
messages.

A deployment MUST be reproducible from its repositories and pinned versions.

## Interface design

### NUHK-DLV-011 — Mock-ups before code

The web interface and the mobile applications MUST be fully mocked up as
clickable artefacts before implementation begins.

The mock-ups and the implementation MUST share design tokens and components,
so that styling carries over directly rather than being re-created.

### NUHK-DLV-012 — Warning and critical colours

Warnings MUST use a bright yellow or amber background that is not dull.
Critical conditions MUST use red.

These colours apply wherever a warning or a critical condition is shown,
including the capacity warnings in chapter 9.

## Migration

### NUHK-DLV-013 — Import from another recording system

Nuhk MUST provide an importer module for each source recording system it
supports. The first supported source MUST be ZoneMinder.

An importer MUST handle recordings, events, detection history, accounts,
zones and settings. It MUST support:

- a defined order of import;
- rollback of an import;
- running the source system and Nuhk side by side during the migration.

The importer runs as its own module and MUST NOT require the source system to
stop before the migration is accepted.

## Delivery artefacts

The delivery layer is not a running component. It consists of:

| Artefact | Purpose |
|---|---|
| master chart | Composes every component chart into one deployment |
| installer | Installs the appliance, including the operating system layer (chapter 9) |
| contracts | Versioned API and event schemas, with a schema registry |
| kit | Shared libraries used by components |
| conformance | Tests that prove a deployment meets this specification (chapter 13) |

A component's chart MUST pin the versions of the images it deploys. The master
chart MUST pin the versions of the component charts it composes.
