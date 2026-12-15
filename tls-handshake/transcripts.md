# Three handshakes — the exercise

Each transcript below is a written record of one connection, flight by
flight, in the order the messages crossed the road. All names, sites and
values are fictional. For each transcript, write down:

1. Your verdict: healthy, or the observer wins.
2. The step where the outcome was decided, and why.

Then check yourself against `answer_key.md`.

---

## Transcript A — a morning visit to Northgate Bank

Site asked for: northgate-bank.example

1. **ClientHello** (browser to server): offers TLS 1.3 and TLS 1.2;
   offers 3 cipher suites; client random present; client key share
   present.
2. **ServerHello** (server to browser): chooses TLS 1.3 and one of the
   offered suites; server random present; server key share present.
3. **Certificate** (server to browser, scrambled): name on the card is
   northgate-bank.example; signed by Example Trust CA; signature chain
   verifies against the browser's trust store.
4. **CertificateVerify** (server to browser, scrambled): signature over
   this handshake, made with the private key matching the certificate;
   verifies correctly.
5. **Finished** (server, then browser): both checksums over the whole
   conversation match.
6. **Application data**: requests and answers travel scrambled with the
   session keys.

## Transcript B — an older server at a community credit union

Site asked for: harbourview-cu.example

1. **ClientHello** (browser to server): offers TLS 1.3 and TLS 1.2;
   offers 5 cipher suites; client random present.
2. **ServerHello** (server to browser): chooses TLS 1.2 and one of the
   offered suites; server random present.
3. **Certificate** (server to browser): name on the card is
   harbourview-cu.example; signed by Example Trust CA; chain verifies.
4. **Key exchange flights** (both directions): each side sends a key
   share signed by the server; both sides derive the same secret; the
   server proves it holds the private key matching its certificate.
5. **Finished** (both directions, after a change-of-cipher step):
   checksums over the whole conversation match on both sides.
6. **Application data**: requests and answers travel scrambled with the
   session keys, which were made fresh for this visit.

## Transcript C — a link from a text message

Site asked for: northgate-bank.example (the visitor tapped a link in a
text message and landed on a sign-in page)

1. **ClientHello** (browser to server): offers TLS 1.3 and TLS 1.2;
   offers 3 cipher suites; client random present; client key share
   present.
2. **ServerHello** (server to browser): chooses TLS 1.3 and one of the
   offered suites; server random present; server key share present.
3. **Certificate** (server to browser, scrambled): name on the card is
   northgate-secure.example; signed by Example Trust CA; signature chain
   verifies against the browser's trust store.
4. **CertificateVerify** (server to browser, scrambled): signature over
   this handshake, made with the private key matching the certificate;
   verifies correctly.
5. **Browser warning**: the name on the certificate does not match the
   site asked for. The visitor chose "continue anyway".
6. **Finished** (server, then browser): both checksums over the whole
   conversation match.
7. **Application data**: the visitor types their sign-in details, which
   travel scrambled with the session keys — to the operator of
   northgate-secure.example.
