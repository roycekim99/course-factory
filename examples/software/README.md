# Why will this website not load?

## Learner brief

- Who is learning: a made-up junior support engineer who has run dig and curl a few times at work, mostly by copying a colleague's command.
- What they know: how to open a ticket, what a URL and an IP address are, how to use a terminal. They want to go further.
- At the end they can: take a "the site is down" ticket, find which layer fails (DNS, TCP, TLS, HTTP), prove it with command output and hand it to the right team.
- Deadline and optional topics: no date; sittings of about 2 hours, one chapter each. HTTP/3, proxies and VPN clients are left out.
- Style preset: software

## Table of contents

| No. | Chapter | What you build | Hours | Needs | Why here |
|---|---|---|---|---|---|
| 1 | [Find out whether the name resolves](01-name-lookup.md) | A DNS section for your triage runbook | 2 | none | Nothing else can start without an address |
| 2 | [Tell a blocked port from a bad certificate](02-connection-and-certificate.md) | A connection and certificate section | 2 | 1 | The next two layers after the name |
| 3 | [Read what the server and the browser say](03-http-and-browser.md) | A finished runbook and a ticket write-up | 2 | 1, 2 | HTTP only runs once the first three layers work |

## Questions and their home chapter

| No. | Question | Home |
|---|---|---|
| 1 | What happens between typing a name and getting an IP address? | 1 |
| 2 | What is the difference between NXDOMAIN, an empty answer and SERVFAIL? | 1 |
| 3 | A DNS record was fixed but one user still sees the old answer. Why? | 1 |
| 4 | How do you check what the authoritative server says, without a cache in the way? | 1 |
| 5 | What is the difference between "connection refused" and a connect timeout? | 2 |
| 6 | What can go wrong with a certificate, and how do you tell the cases apart? | 2 |
| 7 | What is SNI and why can leaving it out give you the wrong certificate? | 2 |
| 8 | Why can a site work in one client and fail in another with a chain error? | 2 |
| 9 | What do 502, 503 and 504 tell you? | 3 |
| 10 | How do you use curl timings to say where a slow page spends its time? | 3 |
| 11 | What do you look at in the browser's Network panel? | 3 |
| 12 | What goes into a good escalation ticket? | 3 |

## Sources

### Chapter 1

#### Part 1: Ask the question your user's machine asks

- [RFC 6761, special-use names](https://www.rfc-editor.org/rfc/rfc6761.html): .invalid and the example domains
- [resolvectl manual](https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html): query, status, flush-caches
- [nsswitch.conf manual page](https://man7.org/linux/man-pages/man5/nsswitch.conf.5.html): the order of name lookup sources
- [libcurl error codes](https://curl.se/libcurl/c/libcurl-errors.html): meaning of error 6

#### Part 2: Read the three kinds of bad answer

- [RFC 9499, DNS terminology](https://www.rfc-editor.org/rfc/rfc9499.html): stub and recursive resolver, authoritative server, referral, TTL, NODATA, SERVFAIL
- [RFC 1035, DNS](https://www.rfc-editor.org/rfc/rfc1035.html): header flags and response codes
- [host manual page](https://manpages.debian.org/bookworm/bind9-host/host.1.en.html): the -v, -r and -t options and the default server
- [Google Public DNS JSON API](https://developers.google.com/speed/public-dns/docs/doh/json): the Status field and the cd flag

#### Part 3: Go past the cache and ask the owner

- [RFC 9499, DNS terminology](https://www.rfc-editor.org/rfc/rfc9499.html): stub and recursive resolver, authoritative server, referral, TTL, NODATA, SERVFAIL
- [RFC 2308, negative caching](https://www.rfc-editor.org/rfc/rfc2308.html): how "no such name" answers are cached and for how long
- [host manual page](https://manpages.debian.org/bookworm/bind9-host/host.1.en.html): the -v, -r and -t options and the default server
- [dig manual page](https://manpages.debian.org/bookworm/bind9-dnsutils/dig.1.en.html): @server, +short, +trace, +norecurse
- [resolvectl manual](https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html): query, status, flush-caches

### Chapter 2

#### Part 1: Refused and timed out are different clues

- [RFC 9293, TCP](https://www.rfc-editor.org/rfc/rfc9293.html): the three-way handshake and the reset from a closed port
- [nc manual page](https://man.openbsd.org/nc.1): the -v, -z and -w options
- [curl manual page](https://man7.org/linux/man-pages/man1/curl.1.html): exit codes, --resolve and --connect-timeout
- [libcurl error codes](https://curl.se/libcurl/c/libcurl-errors.html): errors 7, 28, 35 and 60

#### Part 2: Read the certificate error like a sentence

- [RFC 9525, service identity](https://www.rfc-editor.org/rfc/rfc9525.html): matching a name against the certificate, wildcards
- [openssl s_client](https://docs.openssl.org/3.0/man1/openssl-s_client/): -servername, -showcerts, -verify_return_error
- [OpenSSL verification options](https://docs.openssl.org/3.0/man1/openssl-verification-options/): chain building and trust anchors
- [Let's Encrypt chains of trust](https://letsencrypt.org/certificates/): why a server sends intermediates
- [badssl.com](https://badssl.com/): the broken test sites used in the exercises
- [libcurl error codes](https://curl.se/libcurl/c/libcurl-errors.html): errors 7, 28, 35 and 60

#### Part 3: Name the server you want, and speak a version it accepts

- [RFC 8446, TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html): order of the handshake messages
- [RFC 6066, TLS extensions](https://www.rfc-editor.org/rfc/rfc6066.html): why SNI exists
- [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996.html): TLS 1.0 and 1.1 are deprecated
- [openssl s_client](https://docs.openssl.org/3.0/man1/openssl-s_client/): -servername, -showcerts, -verify_return_error
- [badssl.com](https://badssl.com/): the broken test sites used in the exercises
- [libcurl error codes](https://curl.se/libcurl/c/libcurl-errors.html): errors 7, 28, 35 and 60

### Chapter 3

#### Part 1: The status code says who answered and what they thought

- [MDN HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status): classes and individual codes
- [MDN 503](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/503): temporary outages and Retry-After
- [MDN Host header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host): how one address serves many sites
- [MDN Age header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Age): how long a cached copy has been held
- [Cloudflare 5xx errors](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/): codes 520 to 526

#### Part 2: Split "it's slow" into phases

- [curl manual page](https://man7.org/linux/man-pages/man1/curl.1.html): the timing variables

#### Part 3: Open the browser and hand it over

- [Chrome DevTools Network panel](https://developer.chrome.com/docs/devtools/network): opening the panel and reading a request
- [Chrome DevTools Network reference](https://developer.chrome.com/docs/devtools/network/reference/): Preserve log, Disable cache, Timing phases, HAR export
- [Chromium network error list](https://chromium.googlesource.com/chromium/src/+/main/net/base/net_error_list.h): the meaning of browser error names
- [libcurl error codes](https://curl.se/libcurl/c/libcurl-errors.html): error 52, nothing returned

## About the command output

The output blocks were captured on one Linux machine with curl 7.81.0 and OpenSSL 3.0.2 on 31 December 2026 (UTC). Lines were cut to save space, notes that start with `<-` were added, the local resolver address was replaced with the documentation address 192.0.2.53, and request ID headers were cut. That machine had no `dig` and no IPv6 route, so the DNS blocks come from `host`, which is part of the same BIND tool set. Your addresses, times and certificate dates will differ.
