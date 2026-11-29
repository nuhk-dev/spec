# 5. Events and notifications

## Intent

An event is the system's record that something happened. A notification is a
delivery of that event to a person. The two are deliberately separate: an
event exists whether or not anyone is told, and a notification never carries
the event itself, only a reference to it.

The server is the single source of truth for events, their order and their
read state. A phone holds a disposable copy. A notification that is dismissed
from the operating system's tray changes nothing, because the event was never
in the tray.

## Events

The event flow is **Proposed** and works as follows:

1. The tracker opens an event on the bus.
2. The events service stores it and assigns the next change number.
3. The alerts service decides who should be told.
4. The notify service delivers.
5. A push message carries an event reference and nothing else. The
   application then asks the API for that event and for everything since its
   last change number (NUHK-CLI-012).

The stored change and its announcement MUST be written in one transaction, so
that neither can exist without the other.

### NUHK-EVT-001 — Notify only at or above a confidence

A push notification MUST be produced only for objects whose confidence is at
or above the threshold configured for the camera and object type
(NUHK-DET-006).

### NUHK-EVT-002 — Per-account alert rules

Each account MUST have its own alert rules, including:

- a hold-off period between alerts;
- which object types it is told about;
- the confidence thresholds at which it is told.

One account's rules MUST NOT change another account's deliveries.

### NUHK-EVT-003 — Alert modes and schedules

Nuhk MUST support alert modes, at minimum a home mode and an away mode, and
MUST support scheduled modes that decide which alerts are delivered when.

The exact semantics of a schedule, whether modes are set per account or for
the whole deployment, and the defaults are **Undecided** (chapter 14).

### NUHK-EVT-004 — Doorbells

Nuhk MUST support doorbell cameras and MUST deliver a doorbell ring to people
through the alert path, with its own priority.

The list of supported doorbell hardware and the way a ring is presented are
**Undecided** (chapter 14). Two-way talk during a ring builds on the audio
support in NUHK-CAM-002.

## Channels

### NUHK-EVT-005 — Notification channels are modules

Each notification channel MUST be a module that runs in its own pod. Channels
MUST include at least:

- push notifications;
- email;
- SMS;
- WhatsApp;
- Telegram;
- Slack;
- Microsoft Teams;
- a generic webhook.

A channel module MUST communicate by publication and subscription, by API, or
by both. Adding or removing a channel MUST NOT require a change to the event
or alert services.

### NUHK-EVT-006 — The project runs its own push server

The push server used by the mobile application MUST be operated by the
project. A deployment MUST NOT depend on a third-party push service that can
read the notification.

### NUHK-EVT-007 — The push relay is end-to-end encrypted

Apple and Google accept pushes only from the holder of the application's own
key, so the project MUST operate a relay on Cloudflare.

Alerts MUST be encrypted on the Nuhk server to a key pair created on the
phone. Only that phone's Nuhk server MUST be able to encrypt to it. The relay MUST NOT be
able to read the content of any notification, including notifications
belonging to another deployment.

The relay MAY see the device token, the sender address, the time and the
padded size of a message. It MUST NOT see the content. The relay MUST store
nothing that it does not need to deliver the message.

If a phone cannot decrypt a message, it MUST show a neutral alert such as
"Nuhk alert" rather than an error or an empty notification.

### NUHK-EVT-008 — Time and order come from the server

A notification's time and its order relative to other notifications MUST come
from the server, not from when the phone received it. Reading a notification
from the operating system's tray MUST NOT change the event's time or order.

## Monitoring

### NUHK-EVT-009 — Operational monitoring

Nuhk MUST expose metrics and MUST raise alerts for at least:

- recording that has become stale;
- a camera that is not recording;
- a camera setup that was refused;
- the health of each detector.

Operational alerts MUST be delivered through the same channel and rule
machinery as object events, and MUST be distinguishable from them.
