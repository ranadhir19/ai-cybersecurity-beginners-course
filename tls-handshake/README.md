# The TLS Handshake, Step by Step — companion material

Course: AI and Cybersecurity for Beginners (CSB), on The Architect's AI Workshop.
Lesson: "The TLS Handshake, Step by Step" (animation pilot), companion to
CSB 1.02's encryption-in-plain-language segment.
Repo: https://github.com/ranadhir19/ai-cybersecurity-beginners-course

Everything in this folder is fictional and safe to practise on: the bank,
the site names and the transcripts were invented for this lesson. Never
inspect or interfere with traffic on systems you do not own or have
written permission for.

## The handshake in six beats

1. **ClientHello.** Your browser introduces itself: the TLS versions it
   speaks, the scrambling methods (cipher suites) it offers, a random
   number, and its key share — one half of a key-making puzzle.
2. **ServerHello.** The server picks a version and a method, sends its
   own random number, and its key share — the other half of the puzzle.
3. **The mix.** Each side mixes its private half with the public half it
   received. Both arrive at the same shared secret; an observer holding
   both public halves cannot rebuild it. Session keys are derived from
   that secret, fresh for this visit, and never cross the road.
4. **The certificate.** The server presents an identity card for the
   site's name, signed by a certificate authority the browser trusts,
   plus a signature (CertificateVerify) proving it holds the private key
   matching the card, made over this very handshake.
5. **The three checks.** The browser verifies: the signature chain leads
   to a trusted authority; the name on the card matches the site asked
   for; the proof of the private key checks out. Any failure stops the
   connection before your secrets are sent.
6. **Finished, then sealed traffic.** Both sides exchange a checksum
   over the whole conversation, sealed with the new keys. Then the page
   itself travels as sealed envelopes, scrambled with the session keys.

## What the padlock promises — and what it does not

- It promises the **road** is private: content is scrambled with keys an
  observer on the road never saw.
- It promises the keys belong to the **name you asked for** — nothing
  more. A fraudulent site can hold a perfectly valid certificate for
  its own name and earn its own padlock.
- It does **not** protect the endpoints: at each end of the road the
  words sit unscrambled, so a compromised device reads everything.
- The keys are **fresh every visit** (forward secrecy): a recording of
  today's traffic stays sealed even if the site's private key is stolen
  later.

## Exercise

Work through `transcripts.md`: three handshakes, written out flight by
flight. Two are healthy; in one of them the observer wins. For each one,
write your verdict and the step where the outcome was decided, then
check yourself against `answer_key.md`. About ten minutes.

## Words used in this lesson

- **TLS** — Transport Layer Security, the protocol behind the padlock.
- **Key share** — one side's public half of the key-making puzzle
  (Diffie–Hellman). Public to send, useless alone.
- **Session keys** — the scrambling keys derived fresh for one visit.
- **Certificate** — a signed identity card binding a public key to a
  site name.
- **Certificate authority (CA)** — an organisation browsers pre-trust to
  sign certificates after checking the applicant controls the name.
