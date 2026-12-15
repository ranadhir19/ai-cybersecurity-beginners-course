# Three handshakes — the answer key

Repo: https://github.com/ranadhir19/ai-cybersecurity-beginners-course

## Transcript A — healthy

Verdict: **healthy.** Every beat lands where it should. The two key
shares let both sides derive the same secret (step 2 completes the
puzzle), the certificate names the site that was asked for, the chain
verifies, the private-key proof verifies over this handshake, and the
Finished checksums match. The outcome was decided across steps 3–5:
identity and secrecy both established before any application data moved
(step 6).

## Transcript B — healthy

Verdict: **healthy.** TLS 1.2 takes more flights than 1.3 and arranges
them differently, but every protection the lesson names is present: key
shares exchanged and a shared secret derived (step 4), a certificate
whose name matches the site asked for and whose chain verifies (step
3), proof of the private key (step 4), matching Finished checksums
(step 5), and fresh session keys (step 6). An older version is not the
same thing as a broken handshake; judge the protections, not the flight
count.

## Transcript C — the observer wins

Verdict: **the observer wins**, and the outcome was decided at **step
3**, confirmed at step 5.

The handshake itself never malfunctioned. The key exchange was sound,
the certificate was genuinely signed by a trusted authority, and the
private-key proof was valid — for the name northgate-secure.example.
That name is not the name the visitor asked for. The one check designed
to catch exactly this, the name check, fired correctly at step 5, and
the warning was overridden.

Every protection then worked perfectly — for the wrong destination.
The session keys faithfully scrambled the visitor's sign-in details on
their way to the operator of the look-alike site. This is the padlock's
promise at its exact size: the road was private; the destination was
not honest. The defence costs nothing and lives outside the protocol:
never continue past a name-mismatch warning, and reach your bank
through an address you typed or saved yourself, never through a link a
message supplied.
