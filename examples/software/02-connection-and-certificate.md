# Chapter 2: Tell a blocked port from a bad certificate

After this chapter you can say whether a failure is a closed port, a silent firewall, a certificate problem or a protocol mismatch. You can prove each one with a single command and quote the line that shows it.

## The whole picture

```mermaid
sequenceDiagram
  participant C as curl
  participant S as Server port 443
  C->>S: 1. SYN
  S-->>C: 2. SYN and ACK
  C->>S: 3. ACK, TCP is open
  C->>S: 4. ClientHello with server name
  S-->>C: 5. ServerHello
  S-->>C: 6. Certificate and Finished
  C->>C: 7. Check chain, dates, name
  C->>S: 8. Finished, then the request
```

*TCP has to open before TLS can say a word.*

In words: three TCP messages open the connection, then the TLS handshake picks keys and shows the server's certificate, and your client checks it before any web request is sent.

## The project

Add a connection and certificate section to your runbook. It is done when, for each of the four broken cases below, your notes give the command, the line of output that settles it and the team that gets the ticket.

## Guess first

1. One server answers your connection attempt with "no". Another says nothing at all. Which error appears faster?

<details><summary>Answer</summary>

The "no" appears at once. Silence has to wait until a timer runs out.

</details>

## Part 1: Refused and timed out are different clues

**The ticket:** "The name resolves and the page still spins." Try the port by itself, with no web stuff on top:

```text
$ nc -vz -w 5 example.com 443
Connection to example.com (104.20.23.154) 443 port [tcp/https] succeeded!

$ nc -vz -w 5 127.0.0.1 9
nc: connect to 127.0.0.1 port 9 (tcp) failed: Connection refused

$ nc -vz -w 5 example.com 81
nc: connect to example.com (104.20.23.154) port 81 (tcp) timed out: ...
nc: connect to example.com (172.66.147.243) port 81 (tcp) timed out: ...
nc: connect to example.com (2606:4700:10::ac42:93f3) port 81 (tcp) failed: Network is unreachable
```

`-z` only tests whether something is listening, `-w 5` gives up after 5 seconds, and `-v` prints the result.

- **Refused:** something replied with a TCP reset. A host does this when nothing listens on the port. The machine or a device in front of it is reachable.
- **Timed out:** nothing came back. A firewall that drops packets, a dead host or a broken route all look like this.
- **Network is unreachable:** your own machine has no route there. The test machine had no IPv6, so those lines are about the client.

curl shows the same difference:

```text
$ curl -sv -o /dev/null --connect-timeout 5 --max-time 8 https://example.com:81/
*   Trying 172.66.147.243:81...
* After 2499ms connect time, move on!        <- gives the next address a turn
* connect to 172.66.147.243 port 81 failed: Connection timed out
*   Trying 104.20.23.154:81...
* Failed to connect to example.com port 81 after 3853 ms: Connection timed out
                                             <- exit code 28
```

<details><summary>Long walk-through: one bad address among several</summary>

A name can have several addresses, and one of them can be broken while the rest work. Users then report "it fails sometimes". Test each address by hand with `--resolve`, which tells curl what address to use for a name and port while keeping the name in the request:

```text
$ curl -sS -o /dev/null --max-time 15 -w '%{http_code} %{remote_ip}\n' \
    --resolve example.com:443:104.20.23.154 https://example.com/
200 104.20.23.154
```

Do not test by putting the bare address in the URL. The certificate is for the name, so you would create a certificate error that your user never had.

Exit codes are worth writing down. 7 means the connection failed, such as a refusal. 28 means a time limit ran out. Always set `--connect-timeout` and `--max-time` in a runbook, so a silent firewall cannot hang your terminal.

</details>

**Where it fails:** a successful `ping` proves little here, because ping does not use your TCP port. A firewall can pass one and drop the other.

**Check:** port 443 on the portal is refused, and the server team says the machine is up. What is the likely story?

<details><summary>Answer</summary>

Nothing is listening on 443, for example the web server process stopped or is bound to another port. A firewall that silently drops would give a timeout. A firewall can also be set to send resets, so ask the server team to check the listener and the rules.

</details>

## Part 2: Read the certificate error like a sentence

**The ticket:** "Browser says the connection is not private." TCP worked. Now the client is rejecting what the server showed it. There are public test sites that break in exactly one way each, so poke at them:

| Test host under badssl.com | curl says (exit 60) | What is wrong |
|---|---|---|
| `expired` | `certificate has expired` | Past its end date |
| `wrong.host` | `no alternative certificate subject name matches` | Name not on the certificate |
| `self-signed` | `self-signed certificate` | Nobody vouches for it |
| `untrusted-root` | `self-signed certificate in certificate chain` | Root is not in your trust store |
| `incomplete-chain` | `unable to get local issuer certificate` | A link in the chain is missing |

Get the facts from the certificate itself:

```text
$ openssl s_client -connect expired.badssl.com:443 \
    -servername expired.badssl.com </dev/null | openssl x509 -noout -dates
notBefore=Apr  9 00:00:00 2015 GMT
notAfter=Apr 12 23:59:59 2015 GMT     <- expired in 2015
```

And a healthy one, trimmed to the chain:

```text
$ openssl s_client -connect example.com:443 -servername example.com </dev/null
 0 s:CN = example.com                               <- the site
   i:... CN = Cloudflare TLS Issuing ECC CA 3       <- who signed it
   v:NotBefore: Nov 24 23:48:34 2026 GMT; NotAfter: Feb 22 23:53:08 2027 GMT
 1 s:... CN = Cloudflare TLS Issuing ECC CA 3       <- intermediate
   i:... CN = SSL.com TLS Transit ECC CA R2
 (2 more links cut)
Verification: OK
```

`s:` is the subject, the owner of that certificate. `i:` is the issuer. Each issuer should be the next subject, until your machine reaches a root it already trusts, called a trust anchor. At capture time this certificate had 53 days left, out of a life of 90.

<details><summary>Long walk-through: the missing intermediate and the name rules</summary>

The incomplete chain sends only one certificate:

```text
$ openssl s_client -connect incomplete-chain.badssl.com:443 \
    -servername incomplete-chain.badssl.com </dev/null
verify error:num=20:unable to get local issuer certificate
Certificate chain
 0 s:CN = *.badssl.com
   i:C = US, O = Let's Encrypt, CN = YR2          <- YR2 itself was not sent
```

A server is meant to send its certificate plus the intermediates, so the visitor does not have to find them. When it leaves one out, a client that can fetch or already holds that link succeeds, and one that cannot fails. That is how you get "works in my browser, fails in the script". The fix belongs to whoever configures the server.

`s_client` keeps going after a certificate error so that you can inspect things. Add `-verify_return_error` when you want it to stop.

For names, the client compares what you typed with the Subject Alternative Name list on the certificate. The older Common Name field is not supposed to be used. A wildcard covers one label: `*.example.com` matches `a.example.com` and does not match `a.b.example.com`.

</details>

**Where it fails:** `curl -k` skips verification, so the page loads and the ticket looks solved. It is fine for one peek. It is never the fix.

**Check:** every machine reports "expired", but one laptop reports "not yet valid". What do you check on that laptop?

<details><summary>Answer</summary>

"Not yet valid" means the client's time is before `notBefore`, so look at the laptop's clock. The dates are judged against the client's own time. If other machines say "expired", the certificate also needs renewing.

</details>

## Part 3: Name the server you want, and speak a version it accepts

**The ticket:** "I get a certificate for some other company." One server can host many sites on one address. SNI, Server Name Indication, is the name your client puts in its first TLS message so the server can pick the matching certificate. Without it the server has to guess.

`curl` sends the name from the URL. With `openssl s_client`, pass `-servername` every time, so you know what was sent:

```text
openssl s_client -connect 203.0.113.20:443 -servername portal.example.com </dev/null
```

The address there is made up. This form also lets you test a new server before DNS points to it.

The handshake can also fail before any certificate arrives. That is exit code 35. TLS 1.0 and 1.1 are formally deprecated, so old clients and new servers sometimes share no version. Try to force the old one:

```text
$ curl -sv -o /dev/null --max-time 15 --tls-max 1.1 https://tls-v1-2.badssl.com:1012/
* Connected to tls-v1-2.badssl.com (104.154.89.105) port 1012 (#0)
* TLSv1.3 (OUT), TLS alert, protocol version (582):     <- OUT: sent by us
* error:0A0000BF:SSL routines::no protocols available
```

<details><summary>Long walk-through: who refused?</summary>

Read the arrows in `-v`. `(OUT)` is from your client and `(IN)` is from the server. Above, there is no `Client hello` line at all, and the only alert goes out. The local OpenSSL on this machine would not offer a version that old, so the server was never asked. If you had written "server rejects TLS 1.1" in the ticket, it would have been wrong.

A healthy TLS 1.3 handshake shows, in order: Client hello out, Server hello in, then Encrypted Extensions, Certificate, CERT verify and Finished in, and your Finished out. Where the list stops tells you how far things got.

</details>

**Where it fails:** a proxy or antivirus on the user's machine may replace certificates. Look at the issuer the user sees. If it is your company's own name, you are looking at the proxy's certificate and the public site may be fine.

**Check:** `s_client` without `-servername`, against a bare IP address, shows the wrong certificate. Is the server misconfigured?

<details><summary>Answer</summary>

You cannot tell yet. With a bare address there is no name to send, so the server picked a default. Repeat with `-servername` set to the real name.

</details>

## The whole again

curl has an address from chapter 1. It sends SYN. A reset gives "refused", silence gives a timeout, SYN and ACK means the port is open. Then ClientHello goes out with the server name. No shared version or settings ends it there with exit 35. Otherwise the certificate arrives and the client checks chain, dates and name, and a failure is exit 60. Only after that does your request leave the machine.

## Project finish

From a blank file, write the section, then run it against `expired.badssl.com`, `wrong.host.badssl.com`, `example.com:81` and `127.0.0.1:9`. Done means four verdicts, each with its proof line and owner, and no use of `-k`.

## Chapter quiz

1. Interview: what is the difference between "connection refused" and a connect timeout?
2. Interview: list what can be wrong with a certificate and how you tell them apart.
3. Interview: what is SNI, and what happens without it?
4. Interview: a site works in a browser but `curl` says "unable to get local issuer certificate". Why might that be?
5. Debug (made-up output): `curl: (28) Failed to connect to portal.example.com port 443 after 5001 ms: Connection timed out`. A colleague says "the certificate expired". Reply.
6. From chapter 1: `curl: (6) Could not resolve host`. Is it worth running `openssl s_client`?

<details><summary>Answers</summary>

1. Refused: a reset came back quickly, so the host is reachable and the port is not accepting. Timeout: no reply, so think firewall drop, dead host or route.
2. Dates, name, untrusted or self-signed issuer, missing intermediate. Read the curl message, then confirm with `openssl x509` or the chain list.
3. The server name sent in the ClientHello. Without it a shared server may return a default certificate, and the client reports a name mismatch.
4. The server may be sending an incomplete chain. Confirm with `s_client`, count the certificates, and ask for the intermediate to be added. A proxy or a different trust store is another cause.
5. TCP never connected, so no certificate was ever sent. Check the firewall, route and host first.
6. No. There is no address to connect to. Go back to the DNS section.

</details>
