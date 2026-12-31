# Chapter 1: Find out whether the name resolves

After this chapter you can take a "site will not load" ticket and say in a few minutes whether DNS is the problem. You can tell a missing name from a missing record from a broken lookup, and you can show what the owner of the domain is really publishing.

## The whole picture

```mermaid
sequenceDiagram
  participant B as Your program
  participant R as Recursive resolver
  participant T as Root and .com servers
  participant A as example.com servers
  B->>R: 1. Address of example.com?
  R->>T: 2. Who handles example.com?
  T-->>R: 3. Ask these name servers
  R->>A: 4. Address of example.com?
  A-->>R: 5. Addresses, keep for 300 s
  R-->>B: 6. Addresses
```

*Your program asks one server, and that server does the walking.*

In words: your program asks a recursive resolver, which follows referrals from the top of the DNS tree down to the servers that own the domain, then hands the answer back and keeps a copy for a while.

And this is the order you will triage in, for the whole course:

```mermaid
flowchart TD
  S["Ticket: site will not load"] --> D{"Name gives an address?"}
  D -- no --> D1["DNS: chapter 1"]
  D -- yes --> T{"TCP connects?"}
  T -- no --> T1["Network or port: chapter 2"]
  T -- yes --> C{"TLS completes?"}
  C -- no --> C1["Certificate or protocol: chapter 2"]
  C -- yes --> H{"HTTP status is good?"}
  H -- no --> H1["Server or app: chapter 3"]
  H -- yes --> P["Browser only: chapter 3"]
```

*Stop at the first layer that fails; the layers below it cannot be judged yet.*

In words: check the name, then the connection, then the TLS handshake, then the HTTP answer, and look inside the browser only when all of those pass.

## The project

You build a triage runbook, a text file your team could use on a night shift. This chapter adds the DNS section. It is done when a colleague can follow it on `example.com` and on `nosuchhost.invalid` and reach the right verdict for both.

## Guess first

1. A lookup returns "no error" and zero addresses. Does the name exist?

<details><summary>Answer</summary>

Usually yes. The name is there, but it has no record of the type you asked for. This is called NODATA. A name that does not exist gets a different code, NXDOMAIN.

</details>

## Part 1: Ask the question your user's machine asks

**The ticket:** "The order portal is down. It says the site can't be reached." Before you look at any server, find out whether the user's machine can turn the name into an address.

Poke at it first:

```text
$ curl -sS -o /dev/null --max-time 8 https://nosuchhost.invalid/
curl: (6) Could not resolve host: nosuchhost.invalid
```

Exit code 6 means curl never got an address, so it never contacted any web server. Nothing on the web server can cause this. Names ending in `.invalid` are reserved to fail, which makes them a safe thing to practise on.

Now the good case, asking the way programs on your machine ask:

```text
$ getent ahosts example.com
172.66.147.243  STREAM example.com     <- IPv4, first choice
104.20.23.154   STREAM                 <- IPv4
2606:4700:10::6814:179a STREAM         <- IPv6
2606:4700:10::ac42:93f3 STREAM         <- IPv6
(DGRAM and RAW lines cut)
```

<details><summary>Long walk-through: why getent and host can disagree</summary>

On Linux, `/etc/nsswitch.conf` has a `hosts` line that lists where names are looked up and in what order. A common pair of sources is `files`, which is `/etc/hosts`, and `dns`. `getent` asks the system's lookup, so it can see entries from `/etc/hosts`. `host` and `dig` send DNS queries to a server, so they skip that file.

This gives you a quick test. If `getent` returns an address that `host` does not, look in `/etc/hosts`. Someone may have pinned the name during a migration and forgotten it.

On machines that run systemd-resolved, `resolvectl status` shows which DNS servers each network link uses, and `resolvectl query example.com` looks a name up through that service. A user on a VPN may be asking a different server than you are.

</details>

**Where it fails:** you test from your own laptop and say "works for me". Your laptop has its own resolver, cache and hosts file. Ask the user to run the lookup, or run it on the affected machine.

**Check:** `getent` shows 203.0.113.7 for the portal, and `host` shows 198.51.100.7. What do you look at first?

<details><summary>Answer</summary>

`/etc/hosts` on that machine (the addresses here are made up). `getent` reads it and `host` does not, so an old pinned line explains the difference. A stale DNS cache is the tempting answer, but look at the file first because it takes five seconds.

</details>

## Part 2: Read the three kinds of bad answer

**The ticket:** "DNS is broken." That can mean three different faults, owned by different people. The response code tells you which.

```text
$ host -v -t A example.com
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 37077   <- result code
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 0       <- 2 answers
;; ANSWER SECTION:
example.com.      300  IN  A  172.66.147.243                <- 300 is the TTL
example.com.      300  IN  A  104.20.23.154
Received 61 bytes from 192.0.2.53#53 in 20 ms               <- who answered
```

The flags say this is a response (`qr`), you asked the server to do the full lookup (`rd`), and it offers to (`ra`). The TTL, or time to live, is how many seconds a cache may keep the record.

| What you see | Meaning | Who to tell |
|---|---|---|
| `NXDOMAIN` | The name does not exist | Check spelling, then the zone owner |
| `NOERROR`, `ANSWER: 0` | The name exists, no record of this type | Zone owner |
| `SERVFAIL` | The resolver could not finish the lookup | Resolver or zone operator |

The empty answer is the one people misread. You get it when a name exists and lacks the type you asked for, and here it is for a name I made up:

```text
$ host -v -t A nosuchname.example.com
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 51511
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1
;; AUTHORITY SECTION:
example.com.  1800 IN SOA elliott.ns.cloudflare.com. dns.cloudflare.com.
                          2422151317 10000 2400 604800 1800
```

I expected NXDOMAIN for that made-up name and got NOERROR with no answer. Some DNS providers answer this way, so read the code you got and do not assume it.

<details><summary>Long walk-through: a SERVFAIL caused by DNSSEC</summary>

DNSSEC lets a resolver check signatures on DNS data. When the check fails, a checking resolver returns SERVFAIL. `dnssec-failed.org` is broken on purpose:

```text
$ host -t A dnssec-failed.org 9.9.9.9
Host dnssec-failed.org not found: 2(SERVFAIL)
```

Google's resolver has a web interface that shows the reason. `Status` 2 is SERVFAIL, and `cd=1` means "checking disabled":

```text
$ curl -s 'https://dns.google/resolve?name=dnssec-failed.org&type=A'
{"Status":2, ... "Comment":"DNSSEC validation failure. ..."}
$ curl -s 'https://dns.google/resolve?name=dnssec-failed.org&type=A&cd=1'
{"Status":0, ... "Answer":[{"name":"dnssec-failed.org.","TTL":300,"data":"96.99.227.255"}]}
```

Failing with checking on and working with it off points at the domain's signatures. With `dig` you would add `+cdflag` for the same test. Send it to whoever runs the zone, and do not tell the user to turn checking off.

</details>

**Where it fails:** you see SERVFAIL and tell the customer their record is missing. SERVFAIL says nothing about whether the record exists.

**Check:** a user gets NXDOMAIN for `protal.example.com`. What is your first move?

<details><summary>Answer</summary>

Read the name letter by letter: it says "protal". Check the link the user clicked before you open a ticket with the zone owner.

</details>

## Part 3: Go past the cache and ask the owner

**The ticket:** "We changed the record an hour ago and Sam still gets the old address." Your resolver is answering from its copy. To see what is published now, ask the authoritative servers, the ones that hold the zone itself.

Find them, then ask one directly. With `dig` that is `dig @hera.ns.cloudflare.com example.com`. You can also walk down from the top yourself with non-recursive queries (`-r`):

```text
$ host -v -r -t NS com. a.root-servers.net
;; flags: qr; QUERY: 1, ANSWER: 0, AUTHORITY: 13       <- a referral
com.          172800 IN NS l.gtld-servers.net.

$ host -v -r -t NS example.com a.gtld-servers.net
;; flags: qr; QUERY: 1, ANSWER: 0, AUTHORITY: 2
example.com.  172800 IN NS hera.ns.cloudflare.com.
example.com.  172800 IN NS elliott.ns.cloudflare.com.
```

A referral is a reply with no answer and a list of servers to ask next. `dig +trace example.com` does this whole walk in one command.

<details><summary>Long walk-through: how long will the old answer last?</summary>

Caches keep a record for up to its TTL. If the old record had a TTL of 3600 (a made-up number) and a resolver fetched it one minute before your change, that resolver can serve the old value for 59 more minutes. Lowering the TTL after the change does not shorten copies already held.

"No such name" answers are cached too. The time is the smaller of two numbers in the SOA record: its own TTL and its last field. In the block in Part 2 both are 1800, so a resolver may remember that "nothing there" for 1800 ÷ 60 = 30 minutes. If someone tested the new hostname before creating it, they can keep getting the old "no" for that long.

On systemd-resolved, `resolvectl flush-caches` empties the local cache. It cannot empty the company resolver's cache or the browser's own.

</details>

**Where it fails:** `dig +trace` from inside a company network may be blocked, because it talks to outside servers directly. A timeout there says something about your firewall and nothing about the domain.

**Check:** the authoritative server gives the new address, your resolver gives the old one. Is anything broken?

<details><summary>Answer</summary>

No. The publisher is correct and a cache is still inside its TTL. Tell the user when it will expire, or flush a cache you control.

</details>

## The whole again

A browser needs `example.com`. It asks the system, which may answer from `/etc/hosts`. Otherwise a query goes to the recursive resolver. If the resolver has a copy inside its TTL, it replies at once. If not, it gets a referral from the root to `.com`, another from `.com` to the domain's name servers, and then the addresses from one of those. Your tools let you break in at each point: `getent` for the system's view, `host` or `dig` for the resolver's, and a direct query for the owner's.

## Project finish

Without scrolling up, write the DNS section of your runbook: the commands in order, the three bad answers with who to tell, and the cache test. Then run it on `example.com` and `nosuchhost.invalid`. Done means you wrote "resolves" for one and "does not resolve" for the other, with the output line that proves it.

## Chapter quiz

1. Interview: walk me through how a name becomes an IP address.
2. Interview: compare NXDOMAIN, an empty NOERROR answer and SERVFAIL.
3. Interview: a record was fixed but one user still sees the old address. Why?
4. Debug: `host -t A shop.example.com 192.0.2.53` says `not found: 2(SERVFAIL)`. The same query to a second resolver succeeds. Where is the fault likely to be?
5. Predict: you added `203.0.113.9 example.com` to `/etc/hosts`. What do `getent ahosts` and `host` show?
6. Interview: how do you see what the domain owner publishes right now?

<details><summary>Answers</summary>

1. A good answer has: system lookup and hosts file, recursive resolver and its cache, referrals from root and top-level servers, authoritative answer, TTL. Common wrong turn: saying your laptop asks the root servers itself.
2. NXDOMAIN: no such name. Empty NOERROR: name exists, no record of that type. SERVFAIL: the lookup could not be completed, so you learn nothing about the record.
3. A cache is still inside the TTL, on the resolver, the machine or the browser. A negative answer may also be cached. Or a hosts file line pins the old address.
4. The first resolver (or its path to the zone), because another one can finish the same lookup. If both checked DNSSEC and one still succeeds, the signatures are less likely to be the cause.
5. `getent` shows 203.0.113.9 if `files` comes first on the `hosts` line. `host` still shows the public addresses.
6. Find the name servers with `host -t NS`, then query one of them directly, or use `dig +trace`. A plain lookup may return a cached copy.

</details>
