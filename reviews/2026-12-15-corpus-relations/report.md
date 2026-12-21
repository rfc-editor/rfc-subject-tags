# Review 2026-12-15-corpus-relations: Every tag judged about, uses or mentions, across the corpus

Opened 2026-12-15 by Jay Daley. Relations review run 2026-12-17 with claude-sonnet-5-5 (medium effort), one fresh context per RFC; instructions 23bc9817e339, prompt 93239a750872; index of 9871 RFCs; reported cost $929.36.

**Status: applied.** 9786 of 9786 RFCs in scope reviewed: 2138 (21.8%) with proposed changes, 1688 (17.2%) losing a tag and 608 (6.2%) gaining one. Every change is in changes.md.

## Relations

| Relation | Carried tags | Rejected tags |
|---|---|---|
| about | 15466 (86.9%) | 648 (1.5%) |
| uses | 1711 (9.6%) | 11933 (26.8%) |
| mentions | 408 (2.3%) | 26630 (59.8%) |
| wrong-meaning | 20 (0.1%) | 449 (1.0%) |
| implied | 192 (1.1%) | 4835 (10.9%) |
| all | 17797 | 44495 |

A carried tag judged uses, mentions or wrong-meaning is removed; a rejected tag judged about is added.

## Most often changed

- Removed as uses (1706): SDP 103, media types 66, XML 49, SIP 42, TLS 38, DNS 35, ASN.1 31, HMAC 31, AES 27, IPv6 24, BGP 23, CMS 22, ICMP 21, TCP 19, X.509 19, YANG 19, RSA 17, MIME 16, URI 16, SHA 16, Diffserv 16, DHCPv6 16, Telnet 15, IPsec 15, JSON 15.
- Removed as mentions or wrong-meaning (424): Telnet 10, ARPANET 9, RJE 8, MIB 8, IP fast reroute 8, QoS 7, Ethernet 6, ENUM 6, cellular 6, ATM 5, performance measurement 5, Diffserv 5, NAT 5, AQM 5, MRCP 5, service discovery 4, CIDR 4, IANA 4, RPSL 4, COPS 4, traffic engineering 4, TFRC 4, MPLS 4, ECMP 4, DNS 4.
- Added (648): transport mapping 50, IANA 37, addressing 28, IPv4 27, IPv6 24, key management 18, authorization 16, service discovery 15, routing security 14, neighbor discovery 14, authentication 13, performance measurement 12, cryptography 11, NCP 10, RTP payload format 9, OSPFv3 9, OAM 9, multicast 8, workshop reports 8, DTLS 8, RSVP-TE 7, MPLS 6, RFC series 5, ARPANET 5, hostnames 5.
- Uses recorded (uses judgements and further uses, 17890): IANA 906, ABNF 835, IPv6 679, ASN.1 668, TCP 611, UDP 605, media types 459, TLS 459, XML 434, SHA 408, UTF-8 392, HTTP 381, URI 381, IPv4 359, DNS 335, HMAC 334, X.509 324, SDP 295, Base64 270, JSON 256, ICMP 219, MIME 201, SNMP 196, MPLS 165, RSA 164.

## Second opinion

2130 of 2130 proposed removals have a second opinion: 1141 agreed, 989 would be kept (uses 816 of 1706; mentions or wrong-meaning 173 of 424). A removal the second opinion would keep is marked in changes.md.

- Kept by the second opinion, by tag: DNS 28, SIP 24, SDP 24, IPv6 23, TLS 22, BGP 19, AES 17, TCP 15, Diffserv 14, MIME 14, RSA 14, ICMP 13, CMS 13, media types 12, SHA 12, Telnet 11, tunneling 10, IPsec 10, MPLS 10, HMAC 10, YANG 10, URI 9, EAP 9, XML 9, CoAP 9.

## If applied

Applying every relation (only removals the second opinion agreed with; not the 1055 RFCs a later review supersedes): 908 tags removed from 797 RFCs (uses 700, mentions 196, wrong-meaning 12); 536 tags added to 502 RFCs; uses recorded for 5267 RFCs (not IANA). apply --relations takes one set of relations at a time.

## Flagged for a closer look

- R7: a tag kept so that one remains (9): RFC194, RFC1807, RFC2083, RFC2334, RFC3259, RFC4404, RFC6231, RFC8743, RFC9485
- primary tag removed (144): RFC355, RFC831, RFC838, RFC1089, RFC1090, RFC1221, RFC1298, RFC1349, RFC1411, RFC1419, RFC1420, RFC1598, RFC1619, RFC1937, RFC1953, RFC1993, RFC2405, RFC2419, RFC2469, RFC2491, RFC2519, RFC2817, RFC2839, RFC2888, RFC2942, RFC2959, RFC2967, RFC3070, RFC3104, RFC3105, RFC3125, RFC3156, RFC3355, RFC3436, RFC3554, RFC3562, RFC3579, RFC3645, RFC3822, RFC3826, RFC3881, RFC3962, RFC3983, RFC4023, RFC4072, RFC4168, RFC4241, RFC4324, RFC4557, RFC4722, RFC4744, RFC4817, RFC5043, RFC5044, RFC5081, RFC5164, RFC5186, RFC5202, RFC5238, RFC5265, RFC5269, RFC5275, RFC5437, RFC5624, RFC5667, RFC5762, RFC5817, RFC5845, RFC5857, RFC5926, RFC6008, RFC6019, RFC6022, RFC6084, RFC6137, RFC6161, RFC6219, RFC6230, RFC6242, RFC6281, RFC6302, RFC6791, RFC6992, RFC7019, RFC7118, RFC7135, RFC7145, RFC7156, RFC7289, RFC7345, RFC7350, RFC7533, RFC7714, RFC8009, RFC8031, RFC8035, RFC8037, RFC8094, RFC8097, RFC8267, RFC8392, RFC8403, RFC8418, RFC8427, RFC8463, RFC8556, RFC8596, RFC8611, RFC8657, RFC8709, RFC8731, RFC8740, RFC8769, RFC8778, RFC8794, RFC8824, RFC8857, RFC8887, RFC8968, RFC9085, RFC9092, RFC9125, RFC9148, RFC9176, RFC9185, RFC9254, RFC9289, RFC9296, RFC9337, RFC9355, RFC9360, RFC9393, RFC9459, RFC9482, RFC9487, RFC9521, RFC9645, RFC9646, RFC9762, RFC9802, RFC9819, RFC9820, RFC9932, RFC9953
- tag added on a possible quote error (4): RFC68, RFC2753, RFC8335, RFC8634
- tags not judged (2): RFC1206, RFC5962

## Feedback

> Feedback received by Jay Daley (15 Dec 2026) listing eight RFCs that each lack a tag for a
> technology their title names: RFC 10087 should have QUIC; RFC 10028 IPv6; RFC 10003 CMS;
> RFC 9995 CBOR; RFC 9934 PEM; RFC 9921 CBOR; RFC 9804 SPKI; RFC 9755 UTF-8. In each case the
> tagger had considered the tag and rejected it as substrate.
> 
> A review of the RFCs whose titles name those technologies (not applied; superseded by this one)
> first proposed 234 additions. Jay Daley on that run: too broad. RFC 10087 (EPP over QUIC) should
> not have QUIC, because QUIC is simply used and nothing is added to it; the ALPN registration is an
> expected part of using it and changes nothing in QUIC. RFC 9804 (SPKI S-expressions) should have
> SPKI, because it extends SPKI. Rather than asking whether something new is added, ask the reverse:
> a technology that is simply being used as intended probably does not need a tag.
> 
> Two samples of 200 RFCs each, judged by that test (15 Dec 2026), found: about 4% of RFCs have a
> rejected tag the document is in fact about; about 16.5% carry a tag for a technology the document
> only uses or only mentions in passing, and about a quarter of those are passing mentions, which
> are wrong under any test. Jay Daley asked for one review of the whole corpus covering all three,
> recording for every tag not assigned whether the document uses it, so that a later pass can
> create a separate class of "uses" tags from that record.

## Instructions

> The test between about and uses: is the document simply using X as X was designed to be used? If
> so, X is uses, however prominent X is in the title or the text. Using X as intended includes:
>   - carrying a protocol over X, or mapping an application onto X as a transport or substrate;
>   - encoding data in X, or defining data structures, messages or parameters expressed in X;
>   - running a protocol over X, or defining a protocol's variant that uses X in the ordinary way
>     (an IPv6 variant using IPv6's addresses, multicast and usual headers);
>   - the registrations such use ordinarily requires (an ALPN identifier, a port, a media type, a
>     code point in a registry the using protocol owns);
>   - building on X as a component: a COSE document uses CBOR, an IPv6-specific protocol (DHCPv6,
>     Mobile IPv6, MLD and the like) uses IPv6, unless it is also about X itself by the test below.
> 
> The document is about X when it is about X itself rather than a user of it:
>   - it changes, extends or updates X: new behaviour, fields, options, header formats, address
>     architecture, allocations in X's own registries or address space, an update to X's
>     specifications;
>   - it profiles or constrains X, or specifies X's own formats or components;
>   - it is about deploying, operating, transitioning to, measuring, analysing or securing X itself;
>   - it defines X, or is X's specification, applicability statement, requirements or framework.
> For a topic (a subject area rather than a technology): about when the subject is what the
> document is about, not merely a property it has or an area it touches. A topic is rarely uses;
> a topic the document only touches is mentions.
> 
> Examples from the feedback: RFC 10087 (EPP over QUIC) uses QUIC: QUIC is uses, EPP is about.
> RFC 9804 (SPKI S-expressions) specifies and extends SPKI's own format: SPKI is about.
> 
> Judge against the tag's meaning in the taxonomy, not just the word:
>   - PEM is Privacy Enhanced Mail, the historic secure email system. A document that only uses the
>     PEM textual encoding of keys or certificates (RFC 7468's "-----BEGIN") is not about it, and
>     does not use it either: PEM is wrong-meaning there.
>   - SPKI is the historic Simple Public Key Infrastructure. A document that specifies part of it
>     (its certificate or S-expression formats) is about SPKI.
> 
> Humor (April 1) documents are not in scope. Change no tag except by the relations.

## Scope

all: True; exclude_tags: humor

## Decision

- 2026-12-21 **applied** by Jay Daley (about): 502 RFCs
- 2026-12-21 **applied** by Jay Daley (mentions, wrong-meaning): 197 RFCs
- 2026-12-21 **applied** by Jay Daley (uses): 606 RFCs; uses recorded for 5267
