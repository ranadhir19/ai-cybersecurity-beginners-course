# CSB 3.03 — Specimens and Cards (Part 1)

## Cold-open specimen (Part 1 §3a, shown in S1, judged in S3)

Nia's request to herself, verbatim on the card:

> "It works — share the code so friends can copy it."

The shared page (fictional, drawn): the app code for Nia's notes summariser, and in the code the visitor's browser downloads, one short masked line labelled on the board only as the app's access key in small print. Its exact specimen wording is not a real key and is never completed on screen; Part 3's sandbox lab handles a plainly fake placeholder key (`DEMO-KEY-0000`) as data while moving it into an environment variable.

## Story and concept cards (Part 1 §3b, shown in S2–S7)

- **Discovery card (S2):** usage Nia never made, quota nearly drained, `REVOKE` done, rotation as the cure.
- **Key-as-password pattern (S3):** a key sitting in visitor (client) code is readable by anyone who downloads the page — small print is still print; and a public repository remembers earlier versions, so deleting a committed key later does not uncopy a copied key.
- **Five-threat ranking (S4):**
  1. **T1 — leaked key:** one copy ends your control of the account.
  2. **T2 — cost runaway:** helpful answers become a meter spinning in an empty room.
  3. **T3 — open endpoint:** strangers use your paid service as their free one.
  4. **T4 — secrets in the logs:** debugging records quietly store keys, or private material users pasted.
  5. **T5 — late discovery:** the first four are found by the bill.
- **Control-pinning card (S5):** server-side key in environment variables (T1), rate limit (T2), allowlist (T3), safe logging (T4), spend alert (T5).
- **Security-not-billing card (S6):** a rate limit is a security control standing on the request path, not merely a billing feature; it protects against both strangers and a faulty loop in your own code. The rate limit slows runaway calls and the spend alert tells a human — partners, not duplicates.
- **The log drawn twice (S7):** unsafe log (prints the key at startup and stores full user prompts) versus safe log (redacts secrets before writing and logs metadata only: caller, outcome, prompt size in characters).
