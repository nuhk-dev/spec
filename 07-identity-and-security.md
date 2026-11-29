# 7. Identity and security

## Intent

There is one way into Nuhk. Every person, every device and every service signs
in through the same authentication engine, and every component checks every
token for itself. There are no split duties, no secondary login path and no
back door for an internal caller.

Nuhk does not invent cryptography or an authentication protocol. It uses
maintained libraries behind a thin component of its own, and that component
must pass conformance and attack testing before it is exposed to the
internet.

## The one engine

### NUHK-SEC-001 — One authentication engine

Every sign-in and every machine token MUST go through one authentication
engine. The engine MUST support:

- Google single sign-on;
- local accounts;
- client-to-machine authentication;
- machine-to-machine authentication.

There MUST NOT be a second authentication path, a separate duty, or a back
door for any component or network location.

### NUHK-SEC-002 — Thin component, maintained libraries

The authentication engine MUST be a thin component built over maintained
libraries. Nuhk MUST NOT hand-write cryptography or an authentication
protocol.

The following conditions MUST be met before the engine is exposed beyond the
local network:

- the engine is built before the components that depend on it;
- the security rules are written before the code;
- the chosen OpenID library passes the OpenID conformance profiles that Nuhk
  uses;
- attack tests are written independently of the engine (NUHK-QLT-002);
- an independent security review is complete.

Until the review is complete, the engine MUST be reachable only from the
local network. It MUST use standard keys and tokens so that the library can be
replaced without changing the components that depend on it.

The library is chosen by trial (chapter 13); the implementation language is
**Undecided** (chapter 14).

## Accounts and permissions

### NUHK-SEC-003 — Accounts have their own permissions

Nuhk MUST support accounts with their own permissions. This MUST include
view-only accounts and view-only devices, such as a wall display.

A view-only account or device MUST NOT be able to change settings, delete
recordings, acknowledge events on behalf of another account, or export
material it has not been granted.

### NUHK-SEC-004 — Enrolment is by sign-in

A mobile application MUST be enrolled by signing in, through Google access or
single sign-on. Enrolment MUST NOT use a pasted token, a shared secret or a
QR-code shortcut.

## Keys

### NUHK-SEC-005 — Export the keys during setup

Setup MUST offer to export the deployment's recovery keys. The export MUST
offer these together:

- emailing the encrypted recovery file;
- downloading the encrypted recovery file;
- saving a passkey, or printing a recovery code, that opens the file.

The recovery material MUST be an encrypted file plus something that opens it.
The file and its opener MUST NOT be delivered together.

At least one export path MUST be tested before setup finishes. Setup MUST NOT
report success until that test passes.

The keys MUST be re-exportable after they change. The recovery file is also
what makes a rebuilt boot disk recover footage (NUHK-REC-008).

## Secrets

### NUHK-SEC-007 — A secure secret store

Nuhk MUST keep secrets in a secure store. Secrets include camera passwords,
notification channel credentials, signing keys, and the credentials components
use for the database and the bus.

A component MUST be able to read only the secrets it needs. Every read and
change MUST be recorded in the chain of custody (NUHK-EVP-003). A secret MUST
NOT appear in settings, the configuration repository, an event, a log or an
interface; settings refer to a secret by name.

Recording MUST NOT stop because the store is unavailable. The store MUST be
recoverable with the recovery material (NUHK-SEC-005).

The store is OpenBao, with its data in its own PostgreSQL database
(NUHK-SYS-013), run as a Deployment (NUHK-SYS-009). How it is opened when a
server starts is **Undecided** (chapter 14).

## Database failure

### NUHK-SEC-006 — Every component survives a database failover

Every component MUST survive a database failover. It MUST reconnect to the new
primary without losing work or corrupting state.

A component's health check MUST fail while it cannot write. A write error MUST
raise an alert rather than being swallowed or retried silently forever.

## How sign-in works

The following mechanism is **Proposed**.

- People authenticate with OpenID Connect and PKCE.
- Machines authenticate with client credentials and receive tokens valid for
  five minutes.
- A token carries one audience, the component being called.
- Every component validates every token itself. The gateway is not trusted to
  vouch for anyone.
- Network policy is a second layer of defence, not the first.

Encryption at rest and the chain of custody are specified in chapter 11. The
audit of every request is part of that chain (NUHK-EVP-003).
