# Chapter 3: Read what the server and the browser say

After this chapter you can read an HTTP answer, say where a slow request spends its time and use the browser's Network panel. You finish with a ticket the next team can act on without asking you anything.

## The whole picture

```mermaid
sequenceDiagram
  participant B as Browser
  participant E as Edge or proxy
  participant O as Origin app
  B->>E: 1. GET with Host header
  E->>E: 2. Cached copy still fresh?
  E->>O: 3. If not, forward request
  O-->>E: 4. Status, headers, body
  E-->>B: 5. Response
  B->>E: 6. More requests for CSS, JS, data
```

*The server that answers you may not be the one that runs the app.*

In words: the browser asks for a page by name, a proxy or cache in front may answer itself or pass the request to the application, and the page then triggers more requests that can each fail on their own.

## The project

Finish the runbook and use it to write one escalation ticket. It is done when a colleague could reproduce your finding from the ticket alone.

## Guess first

1. A server returns 404. Do DNS, TCP and TLS work?

<details><summary>Answer</summary>

Yes. A status code arrives only after all three succeeded. The fault is in what was asked for or how the server handles it.

</details>

## Part 1: The status code says who answered and what they thought

**The ticket:** "The site is down." Ask for headers only with `-I`:

```text
$ curl -sS -I --max-time 15 https://example.com/
HTTP/2 200
content-type: text/html; charset=utf-8
server: cloudflare               <- who answered
age: 4405                        <- seconds held in a cache
cf-cache-status: HIT             <- came from the cache
```

4405 seconds is about 73 minutes. The application may be broken right now while this cached copy still looks fine, so note `age` before you say "it's up".

| Code | Plain meaning | First thing to check |
|---|---|---|
| 301, 302 | Moved, see `location` | Follow with `-L`, watch for loops |
| 401 | Not logged in | Credentials |
| 403 | Known, not allowed | Permissions, blocking rules |
| 404 | Nothing at this path | The URL |
| 429 | Too many requests | Rate limit |
| 500 | The app failed | Application logs |
| 502 | Proxy got a bad reply from behind | The app or the link to it |
| 503 | Not ready right now | Maintenance or overload |
| 504 | Proxy waited too long | Slow or stuck app |

4xx points at the request, and 5xx at the server side. A 503 may carry `Retry-After`, which says when to try again.

```text
$ curl -sS -i --max-time 15 http://github.com/
HTTP/1.1 301 Moved Permanently
Location: https://github.com/

$ curl -sS -I --max-time 20 https://httpbin.org/status/503
HTTP/2 503                       <- a test service returning 503 on request
```

<details><summary>Long walk-through: the Host header and vendor codes</summary>

Many sites share one address. The `Host` request header says which one you want, and HTTP/1.1 requests must send it. Send a name the server does not know and see what happens:

```text
$ curl -sS -o /dev/null --max-time 15 -w '%{http_code}\n' \
    -H 'Host: nosuchsite.example' http://example.com/
409
```

This network answered 409. Another server might send 404 or its default site. So a strange code right after a DNS change can mean the name now points at a server that was never told about it.

Some proxies add their own codes. Cloudflare uses 520 to 526 for trouble between itself and your origin: 521 is web server down, 522 a connection timeout, 525 a failed TLS handshake, 526 an invalid certificate. If you see one, your chapter 2 tests belong on the link from the proxy to the origin, which the server team can reach and you may not.

</details>

**Where it fails:** a 200 can still be a broken page. An error message inside a normal page, or a missing script, both return 200 for the document.

**Check:** the home page is 200 from cache with `age: 4405`, and logging in returns 502. Is the app healthy?

<details><summary>Answer</summary>

Probably not. The home page can come from the cache, while login has to reach the application, and the proxy got a bad reply from it. Report the 502 with its URL and time.

</details>

## Part 2: Split "it's slow" into phases

**The ticket:** "It takes forever." Make curl print when each stage finished:

```text
$ curl -sS -o /dev/null --max-time 15 -w '%{http_code} dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer} total=%{time_total}\n' https://example.com/
200 dns=0.003670 tcp=0.038282 tls=0.457706 ttfb=0.495679 total=0.495956
```

Each number is seconds counted from the start, so subtract the one before it:

| Phase | Subtraction | Time |
|---|---|---|
| DNS | 0.003670 | 3.7 ms |
| TCP | 0.038282 - 0.003670 | 34.6 ms |
| TLS | 0.457706 - 0.038282 | 419.4 ms |
| Waiting for first byte | 0.495679 - 0.457706 | 38.0 ms |
| Download | 0.495956 - 0.495679 | 0.3 ms |

Most of this request was the TLS phase. A second run gave 264.4 ms for TLS. These numbers show where the time went and do not say why, so write "TLS took 264 to 419 ms in two runs" and stop there.

Now a server that accepts and then says nothing. In one terminal, start a fake one that runs for 60 seconds:

```bash
python3 -c 'import socket,time; s=socket.socket(); s.bind(("127.0.0.1",38765)); s.listen(); time.sleep(60)'
```

In another, run the timing command against it:

```text
$ curl -sS -o /dev/null --max-time 5 -w '...same format...' http://127.0.0.1:38765/
curl: (28) Operation timed out after 5001 milliseconds with 0 bytes received
000 dns=0.000055 tcp=0.001666 tls=0.000000 ttfb=0.000000 total=5.001384
```

`tcp` has a value, so the connection opened. `ttfb=0` means no byte ever came back. `tls=0` is normal here because the URL is `http`. A zero means that stage never happened or did not apply.

<details><summary>Long walk-through: what each slow phase suggests</summary>

- Slow DNS: the resolver is slow or an early one is not answering. Go to chapter 1.
- Slow TCP: distance or packet loss on the path.
- Slow TLS: extra round trips, or a busy server.
- Long wait for the first byte: usually the application or what it calls, such as a database. It includes one network round trip.
- Long download: a large body or a slow link.

Run it three times. One slow run can be noise, and the first run may include a lookup that later runs have cached. Also run it from a second network if you can, because it separates "slow site" from "slow path from here".

</details>

**Where it fails:** curl fetches one file. A page with many scripts and images can be slow while the first file is fast.

**Check:** `dns=0.01 tcp=0.05 tls=0.09 ttfb=7.09 total=7.10` (made up). Where did the time go?

<details><summary>Answer</summary>

Waiting for the first byte: 7.09 - 0.09 = 7.00 seconds. Send it to the application team. Blaming the network is the tempting mistake, but TCP took only 0.04 s.

</details>

## Part 3: Open the browser and hand it over

**The ticket:** "curl works, my browser does not." The browser adds a cache, cookies, extensions and many requests.

1. Open DevTools (Control+Shift+J on Windows or Linux, Command+Option+J on Mac) and pick **Network**.
2. Tick **Preserve log** so redirects and reloads stay listed, and **Disable cache** to act like a first visit.
3. Reload. Look at the **Status** column for red rows.
4. Click a row. **Headers** shows what was sent and received. **Timing** shows DNS lookup, initial connection (TCP and TLS), waiting for server response and content download.

If there is no page at all, Chrome shows an error name. The curl column is my matching from the two sets of descriptions:

| Chrome error (starts `ERR_`) | Meaning | Layer, curl code |
|---|---|---|
| `NAME_NOT_RESOLVED` | No address | DNS, 6 |
| `CONNECTION_REFUSED` | Attempt refused | TCP, 7 |
| `CONNECTION_TIMED_OUT` | No reply in time | TCP, 28 |
| `CERT_DATE_INVALID` | Expired or not yet valid, by your clock | TLS, 60 |
| `CERT_AUTHORITY_INVALID` | Signer not trusted | TLS, 60 |
| `SSL_VERSION_OR_CIPHER_MISMATCH` | No shared version or cipher | TLS, 35 |
| `EMPTY_RESPONSE` | Closed without sending data | HTTP, 52 |

<details><summary>Long walk-through: HAR files and the ticket</summary>

A HAR file is a JSON record of the requests in the Network panel, and you can export it from there. Chrome leaves `Cookie`, `Set-Cookie` and `Authorization` headers out by default. Keep that default, and still read the file before sharing it, since addresses and bodies can carry private data.

A ticket that works, with made-up details:

```text
Summary: portal.example.com login returns 502 for all users tested
When: 31 Dec 2026 05:55 UTC, still failing 06:10
Who: 3 users, office and home networks
DNS: resolves to 203.0.113.20
TCP/TLS: ok, certificate valid to 22 Feb 2027
HTTP: GET / is 200 from cache (age 4405). POST /login is 502
Steps: open /login, submit any test account
Ruled out: cache disabled, second browser
Ask: app team, check upstream logs at the times above
```

</details>

**Where it fails:** if it works in a private window and fails in the normal one, look at cookies and extensions before you wake anyone.

**Check:** the document is 200, but the page stays blank. What do you do in the panel?

<details><summary>Answer</summary>

Look for other rows that failed, such as a script or a data request with a 4xx, 5xx or `(failed)`. Reporting "returns 200" would close the ticket while the user still sees nothing.

</details>

## The whole again

The name resolves, TCP opens, TLS passes. The browser sends a request with a Host header. A cache may answer, or the request reaches the app and comes back with a status. The browser then fetches the rest of the page. Your runbook follows the same line: `getent` or `host`, then `nc`, then `openssl s_client`, then `curl` with timings, then the Network panel. Stop at the first failure and write down the line that proves it.

## Project finish

Pick `https://expired.badssl.com/`, `https://example.com/nope` or the silent local server. Run the whole runbook without looking back and write the ticket in the shape above. Done means the ticket names the layer, shows one proof line, says what you ruled out and names who should act.

## Chapter quiz

1. Interview: what do 502, 503 and 504 tell you?
2. Interview: how do you use curl timings on a slow page?
3. Interview: what do you look at in the Network panel?
4. Interview: what goes into a good escalation ticket?
5. From chapter 2: Chrome shows `ERR_CONNECTION_REFUSED`. Which single command confirms it outside the browser?
6. From chapter 1: after a migration one user sees 404 and everyone else sees the new site. Give a likely cause.

<details><summary>Answers</summary>

1. 502: a proxy got an invalid reply from the server behind it. 503: not ready, often maintenance or overload. 504: the proxy gave up waiting. All three arrive after TLS worked between you and the proxy.
2. Subtract each cumulative time from the next, find the biggest phase, repeat a few times, and report numbers without guessing the reason.
3. Status, which request failed, headers, the timing phases, with Preserve log on and cache disabled.
4. Symptom, time with zone, who is affected, the result at each layer with proof, steps to repeat, what you ruled out, what you want from whom.
5. `nc -vz -w 5 host 443`, or curl with a connect timeout.
6. That user's machine still reaches the old server: a cached DNS answer or a hosts file line. Compare `getent` with the authoritative answer.

</details>
