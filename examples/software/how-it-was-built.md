## Setup answers

The learner is made up for this example.

- Goal: take a "website will not load" ticket, find the failing layer and hand it over with proof.
- Where they are today: (d) uses dig and curl a little at work and wants to go further.
- How they like to start: (b) a real problem first, explained while working on it.
- What they reach for when stuck: (d) poking at it.
- Time per sitting and date: (c) about two hours, no date.
- How they check: (b) things to debug, with interview-style questions as well.
- What helps: long explanations kept closed until wanted; nothing else.
- What this changed in the course: every part opens with a ticket and a command to try, the long walk-throughs sit in closed blocks, and the checks are debug cases and interview questions.

## Research notes

- The capture machine had no `dig`, so the DNS output is from `host`; the `dig` forms in the text come from its manual page and were not run.
- A made-up name under example.com returned NOERROR with no answer where I expected NXDOMAIN, so the chapter shows that and warns about it.
- Forcing TLS 1.1 failed inside the local OpenSSL before anything reached the server, which became the "who refused?" walk-through.
- RFC 9525 says the certificate Common Name must not be used for matching, while the OpenSSL options page says its hostname check looks at the alternative names or the Common Name. The chapter says it is not supposed to be used.
- Negative caching time comes from the SOA record (RFC 2308), which is easy to miss when a new hostname "does not work yet".
- Left out: HTTP/3, proxy configuration, packet captures and Windows commands, to keep each chapter to one sitting.

## Pilot review

No real learner read the course; this was a reread of chapter 1 as the made-up beginner.

- Added the triage flow chart under the first diagram, because the DNS sequence alone did not say where DNS sits in a ticket.
- Added the `getent` versus `host` explanation and its check, since a beginner would treat the two as the same lookup.
- Moved the DNSSEC and cache-time material into closed blocks so the main line stays short.
