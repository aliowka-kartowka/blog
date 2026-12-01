---
title: "How Runet Became an Appendage of the Great Firewall of China: The Story of a Digital Footprint"
date: 2026-06-03 12:00:00 +0300
categories: [Networking, Security]
description: "A FreeNet investigation into Chinese-language block pages, network filtering, and what a digital fingerprint can actually prove."
---

*Adapted from my [FreeNet Monster article](https://freenet.monster/china-unicom.html?lang=en), originally published on June 3, 2026.*

A blocked website usually gives you something predictable: an access-denied message, a connection reset, or a timeout. The FreeNet article started with something less expected: reports of users on Russian networks receiving a Chinese-language block page.

> 该URL已被列入黑名单
>
> This URL has been blacklisted.

The article describes similar reports across different providers and mentions a China Unicom signature in HTTP responses. It asks whether these fingerprints point to Chinese filtering technology inside Russia's internet infrastructure, or to traffic passing through filtering infrastructure elsewhere.

That is an interesting lead. It is also where we need to separate a recognizable fingerprint from proof of how an entire network is built.

## A fingerprint is a starting point

A response body can tell us what software appears to be saying. It cannot, by itself, tell us who manufactured the hardware, who operates it, or where the response was injected.

The same HTML template can be copied. A server header can be configured. A response can come from a proxy, an upstream provider, or a filtering device somewhere along the path. Even a consistent signature across several providers needs context before we attribute it to one vendor or operator.

To make the investigation reproducible, I would want to publish:

- The timestamp, destination, and network used for each test.
- The raw response headers and body, with personal information removed.
- Whether the request used HTTP or HTTPS, and any certificate errors.
- Results from control networks, including a connection outside the affected region.
- Repeated measurements that distinguish a persistent pattern from a temporary routing problem.

For HTTPS, the distinction is especially important. A Chinese-language page delivered over plain HTTP is a different observation from a page delivered over a successfully validated TLS connection. A reset before the handshake completes is different again.

## What the China Unicom connection does—and does not—establish

There is a documented security context here. On January 27, 2022, the US Federal Communications Commission revoked China Unicom Americas' authority to provide domestic interstate and international telecommunications services. The FCC cited risks associated with Chinese government ownership and control, including the potential for access to or disruption of US communications.

That decision concerns China Unicom Americas and the record examined by the FCC. It does not establish who supplied a particular filtering appliance in Russia, or prove that a specific user's traffic was inspected in China.

Likewise, a long round-trip time is not enough to locate a filtering system. Congestion, indirect routing, retransmissions, and an overloaded destination can all increase latency. Locating an interception point needs multiple independent observations, not just a slow response.

## Why I built FreeNet

[FreeNet Monster](https://freenet.monster/) brings together a VPN service and a public availability-monitoring page. The monitoring view compares direct access with access through FreeNet, making connectivity differences visible instead of reducing everything to a single “connected” indicator.

The source article also discusses VLESS with REALITY. In the [Xray documentation](https://github.com/XTLS/Xray-docs-next/blob/main/docs/en/config/transports/reality.md), REALITY is described as a modified form of TLS that uses a target site's handshake characteristics as camouflage.

Camouflage is a design goal, not a guarantee of anonymity or permanent resistance to blocking. The practical engineering question is whether a particular configuration works on a particular network today—and whether monitoring detects when that changes.

That is the part of this project I find most useful: turn an unusual failure into a measurable observation, compare it against controls, and keep the conclusion proportional to the evidence.

## Sources and further reading

- [The original FreeNet investigation](https://freenet.monster/china-unicom.html?lang=en).
- [FCC announcement: China Unicom Americas revocation, January 27, 2022](https://docs.fcc.gov/public/attachments/DOC-379680A1.pdf).
- [Xray documentation: REALITY](https://github.com/XTLS/Xray-docs-next/blob/main/docs/en/config/transports/reality.md).
- [FreeNet Monster: service and availability monitoring](https://freenet.monster/).
