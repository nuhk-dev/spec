# 10. Clients

## Intent

People meet Nuhk through a web interface, a mobile application and a wall
display. All three are clients: they hold no data of their own that matters,
they read from the API, and they can be closed or lost without losing
anything.

The interface is written for people who are not engineers. It uses plain
words, names rather than identifiers, live countdowns and stable layouts. It
must be usable by a household member who has never seen the system before.

## The web interface

The web interface is entirely client-side and is served as static files from
its own pods (NUHK-SYS-011). It provides management, live viewing, recorded
viewing, event review, exports and settings. Its mock-ups and its shared design
tokens are governed by NUHK-DLV-011 and its warnings by NUHK-DLV-012.

## The mobile application

### NUHK-CLI-011 — An OS-agnostic framework

The mobile application MUST be built with an operating-system-agnostic
framework so that it can be delivered through the Apple App Store, through
Google Play and as an installable package for Android.

The chosen framework is React Native with Expo. The choice is conditional on
the first build step passing a trial of live video, push-to-talk and foldable
behaviour on real devices (chapter 13). If that trial fails, the choice
returns to the project.

### NUHK-CLI-001 — Home tab

The application MUST provide a home tab with a scrollable list of cameras,
each showing a preview.

### NUHK-CLI-002 — Live and archived view

Each camera MUST open to a live view. The view MUST be switchable to the
archive at intervals of one hour, three hours, twelve hours, one day, seven
days and thirty days, up to the camera's maximum available history.

### NUHK-CLI-003 — In-app export

The application MUST export video from within the application, for a period
of up to one hour.

### NUHK-CLI-004 — Notifications tab

The application MUST provide a notifications tab. Each notification MUST link
to the event it refers to.

### NUHK-CLI-005 — Settings tab

The application MUST provide a settings tab covering recording parameters,
times, detection zones, and night, day, infrared and light settings.

### NUHK-CLI-006 — Push-to-talk

For devices that support audio, the application MUST provide two-way talk from
a notification or from the live view. Push-to-talk MUST support both a
momentary mode (talk while pressed) and a latched mode (talk until stopped).

### NUHK-CLI-007 — Built for people

The application MUST use plain words, live countdowns, stable layouts and
names rather than identifiers. It MUST NOT display machine strings,
raw error codes or internal identifiers.

The layout MUST remain stable when data changes: a new event MUST NOT move the
controls that a person is about to press.

### NUHK-CLI-008 — A foldable-native design

The application MUST include a third design, native to foldable phones, in
addition to the ordinary phone design.

### NUHK-CLI-009 — Folding behaviour

When a foldable device is flat open, content MAY cross the fold, for example
a full-screen video. When the device is half folded, the interface MUST split
sensibly at the fold. When the device is closed, the interface MUST transfer
to the front screen without losing the person's place.

### NUHK-CLI-010 — Landscape layout

When a foldable device is open flat in landscape, the layout MUST be a 30/70
split, with a list on the left and content on the right. The right side MAY
span the seam. When the device is half folded, the split MUST follow the fold
(NUHK-CLI-009).

### NUHK-CLI-012 — The server is the source of truth

The server MUST be the single source of truth for events and notifications. A
notification MUST carry an event reference, and opening it MUST make the
application fetch that event from the server. The application's list MUST be
obtained from the server as "everything since the last event", never built
from the operating system's notification tray.

The following mechanism is **Proposed**:

- the application synchronises on every open and while it is open;
- "since" is a server change number, not a clock time;
- the feed includes edits and removals, not only additions;
- read marks live on the server;
- the phone's copy is a disposable cache;
- an unknown change number causes a full refetch.

Dismissing a notification from the tray MUST NOT change the event, its time,
its order or its read state (NUHK-EVT-008).

## The wall display

### NUHK-CLI-013 — A first-class view-only screen

Nuhk MUST provide a wall display as a first-class, view-only screen showing
cameras and alerts.

The wall display is a view-only sign-in of the web client, not a separate
repository or component. It uses a view-only account or device
(NUHK-SEC-003). It MAY show the boxed stream specified in NUHK-DET-011.

## Tools for assistants

### NUHK-CLI-014 — MCP server

Nuhk MUST provide an MCP server, exposed with authentication through the one
identity engine (NUHK-SEC-001). It MUST expose at least:

- events;
- clips;
- detection data;
- disk use.

The MCP server MUST enforce the permissions of the account or machine that
calls it. It MUST NOT expose face prints or recognition data (NUHK-RCG-005).

### NUHK-CLI-015 — Optional AI assistant

Nuhk MAY provide an optional AI assistant sidecar, as a chat interface over
the system.

The assistant MUST support standard connectors: Ollama, OpenAI-compatible
endpoints and Cloudflare Workers. It MUST be optional and MUST NOT be required
for any other component to work.
