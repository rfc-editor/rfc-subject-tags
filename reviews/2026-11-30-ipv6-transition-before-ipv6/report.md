# Review 2026-11-30-ipv6-transition-before-ipv6: IPv6 tags on documents written before IPv6 was chosen

Opened 2026-11-30 by Jay Daley. Run 2026-11-30 with claude-sonnet-5-5 (medium effort), one fresh context per RFC; instructions ae7552b195dd, prompt ebdd2606462e; index of 9869 RFCs; reported cost $9.07.

**Status: applied.** 102 RFCs reviewed: 8 with proposed changes, 94 kept.

## Feedback

> Feedback received by Jay Daley on RFC 1454, "Comparison of Proposals for Next Version of IP" (1993),
> which carries IPng and "IPv6 transition": the "IPv6 transition" tag is incorrect, because IPv6 had
> not been decided upon when the document was written, so the tag misleads the reader into thinking
> the document covers IPv6. The IPng tag is both correct and sufficient.

## Instructions

> "IPv6 transition" sits under "IPv6" in the taxonomy, so a document carrying it is also listed under
> IPv6. "IPng" covers the historic candidates for the next version of IP (TUBA, PIP, SIPP, TP/IX,
> CATNIP) and the process of requirements, comparison and selection that chose among them. That
> process ended with the IPng recommendation, published as RFC 1752 (January 1995), which chose a
> protocol based on SIPP and named it IPv6; IPv6 itself was first specified in RFC 1883 (December 1995).
> 
> Decide whether this document is about IPv6 as chosen and specified, or about the next-generation
> IP before IPv6 was chosen.
> 
> - If it was written before IPv6 was chosen, or is about the IPng candidates, their requirements or
>   the selection among them, then its discussion of transition is about moving from IPv4 to a
>   next-generation protocol not yet decided, or to one of the candidates: remove "IPv6 transition".
>   The document should carry "IPng"; add it if it does not.
> - Apply the same test to any other tag it carries from the IPv6 subtree ("IPv6" itself,
>   "neighbor discovery", "SLAAC", or a transition mechanism under "IPv6 transition" such as "SIIT"):
>   remove such a tag if the document is about it only because a candidate later became IPv6.
> - A document that makes or announces the choice of IPv6, or that is about IPv6 as chosen
>   (including its transition and coexistence with IPv4), keeps its IPv6 tags.
> - A document written after IPv6 was chosen keeps "IPv6 transition". Whether such a document is
>   really about transition is not this review's question; do not revisit it.
> - Change no other tag.

## Scope

tags: IPv6 transition

## Proposed changes

### RFC1454 (1993) Comparison of Proposals for Next Version of IP

Before: IPng, IPv6 transition  
After: IPng

RFC 1454 (May 1993) compares the IPng candidates PIP, SIP and TUBA, long before IPv6 was chosen (RFC 1752, 1995). Its transition section is about moving from IPv4 to an undecided next-generation protocol, so "IPv6 transition" (and the IPv6 ancestor) misleads. IPng is already carried.

- remove **IPv6 transition**: Written in 1993 before IPv6 was chosen; the transition discussion concerns IPv4 to an undecided IPng candidate (PIP, SIP or TUBA), which the IPng tag covers.

### RFC1621 (1994) Pip Near-term Architecture

Before: IPng, addressing, routing architecture, IPv6 transition, IP mobility  
After: IPng, addressing, routing architecture, IP mobility

RFC 1621 (May 1994) records Pip, one of the IPng candidates, before IPv6 was chosen (RFC 1752, 1995). Its Transition section covers IP-to-Pip translation and tunnelling, not IPv6, so "IPv6 transition" misleads. IPng is already carried.

- remove **IPv6 transition**: The document predates the choice of IPv6 and describes transition from IP to the Pip candidate, so the IPv6 subtree tag is misleading.

### RFC1671 (1994) IPng White Paper on Transition and Other Considerations

Before: IPv6 transition  
After: IPng

RFC 1671 (August 1994) is an IPng white paper submitted in response to RFC 1550, before IPv6 was chosen. Its transition requirements are about moving from IPv4 to an undecided "IPng", so "IPv6 transition" is wrong and "IPng" is the right tag.

- remove **IPv6 transition**: Written in 1994 before IPv6 was chosen; the transition discussed is IPv4 to an undecided IPng, not IPv6 as specified.
- add **IPng** (primary): The document is a white paper submitted to the IPng area in response to RFC 1550. It sets out requirements for the next-generation IP, including transition, before any protocol was selected. Quote (Summary): "This white paper outlines some general requirements for IPng in selected areas."

### RFC1676 (1994) INFN Requirements for an IPng

Before: IPng, CLNP, IPv6 transition  
After: IPng, CLNP

RFC 1676 (August 1994) is a white paper submitted to the IPng area in response to RFC 1550. It predates the IPng recommendation (RFC 1752) and IPv6 (RFC 1883). Its transition section is about moving from IPv4 to an undecided IPng, which it proposes should be CLNS/NSAP-based.

- remove **IPv6 transition**: The document was written before IPv6 was chosen. Its dual-stack, translation and tunnelling discussion concerns moving from IPv4 to an undecided IPng, not IPv6 as specified. IPng is already carried.

### RFC1678 (1994) IPng Requirements of Large Corporate Networks

Before: IPng, IPv6 transition, QoS  
After: IPng, QoS

RFC 1678 (August 1994) is an IBM requirements submission to the IPng area in response to RFC 1550. It was written before IPv6 was chosen, so its migration and coexistence discussion is about moving from IPv4 to a next-generation protocol that had not been decided. It already carries IPng, which is correct.

- remove **IPv6 transition**: The document predates the IPng recommendation (RFC 1752) and RFC 1883. Its migration and coexistence text concerns an undecided 'IPng', not IPv6 as chosen.

### RFC1682 (1994) IPng BSD Host Implementation Analysis

Before: IPng, sockets API, IPv6 transition  
After: IPng, sockets API

RFC 1682 (August 1994) is an IPng white paper written during the selection process, before IPv6 was chosen. It says it does not promote any specific IPng, and its transition discussion concerns moving from IPv4 to an undecided IPng. It already carries IPng.

- remove **IPv6 transition**: Written in 1994 before IPv6 was chosen. Its transition section covers IPv4 to an undecided next-generation IP, not IPv6 as specified. IPng already covers the document.

### RFC1710 (1994) Simple Internet Protocol Plus White Paper

Before: IPng, IPv6, IPv6 transition  
After: IPng

RFC 1710 (October 1994) is a SIPP white paper submitted to the IPng area in response to RFC 1550. It presents SIPP as "one of the candidates" for the next IP, before IPv6 was chosen (RFC 1752, 1995) or specified (RFC 1883). Its transition discussion (IPAE) concerns moving from IPv4 to a candidate, not to IPv6 as chosen. IPv6 and IPv6 transition are therefore only retroactive tags; IPng already covers it.

- remove **IPv6 transition**: Written in 1994 before IPv6 was chosen; the IPAE transition is about moving from IPv4 to the SIPP candidate for IPng, not IPv6 as specified.
- remove **IPv6**: The document is about SIPP as one IPng candidate, not IPv6 as chosen and specified. It is listed under IPv6 only because SIPP later became its basis.

### RFC1726 (1994) Technical Criteria for Choosing IP The Next Generation (IPng)

Before: IPng, IPv6 transition  
After: IPng

RFC 1726 (December 1994) sets criteria for evaluating candidate next-generation IP protocols, before IPng was recommended (RFC 1752, January 1995) or IPv6 was specified. Its transition criterion concerns moving from IPv4 to an undecided "IPng", so the IPv6 subtree tag misleads. IPng is already carried.

- remove **IPv6 transition**: Written before IPv6 was chosen; the transition criterion (Section 5.5) concerns moving from IPv4 to an as-yet-undecided IPng, not IPv6 as specified. The IPng tag covers it.

## Kept

| RFC | Year | Tags | Why |
|---|---|---|---|
| RFC1752 | 1995 | IPv6, IPng, IPv6 transition, IPsec, SLAAC, CIDR | RFC 1752 (January 1995) is the document that makes and announces the choice of IPv6 ("The protocol itself will be called IPv6") and then overviews IPv6 and recommends IPv4-to-IPv6 transition and autoconfiguration work. Under the instructions, a document that makes the choice or is about IPv6 as chosen keeps its IPv6 tags, and IPng is already carried. |
| RFC1933 | 1996 | IPv6 transition, tunneling | RFC 1933 was published in April 1996, after IPv6 was specified in RFC 1883 (December 1995). It specifies IPv4 compatibility and transition mechanisms for IPv6 hosts and routers, so it is about IPv6 as chosen and keeps "IPv6 transition". |
| RFC2185 | 1997 | IPv6 transition, tunneling | RFC 2185 (September 1997) postdates the IPv6 choice (RFC 1752, 1995) and its specification (RFC 1883, 1995). It is about routing for transition to IPv6 as specified, building on RFC 1933's IPv6 transition mechanisms. "IPv6 transition" is therefore correct and stays; the tunneling tag is outside this review. |
| RFC2529 | 1999 | IPv6 transition, neighbor discovery | RFC 2529 was published in March 1999, after IPv6 was chosen (RFC 1752) and specified (RFC 2460, RFC 1883). It specifies IPv6 as chosen, over IPv4 multicast domains, and presents 6over4 as a transition mechanism, so its IPv6 tags are correct. |
| RFC2766 | 2000 | NAT64, IPv6 transition, SIIT, DNS | RFC 2766 was published in February 2000, years after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It specifies NAT-PT as a transition mechanism between IPv6 and IPv4, citing IPv6 addressing (RFC 2373) and SIIT (RFC 2765), so the IPv6 transition and SIIT tags apply and nothing needs to be removed. |
| RFC2767 | 2000 | IPv6 transition, SIIT | RFC 2767 was published in February 2000, after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 2460, which it cites). It is about IPv6 as chosen: a dual-stack host mechanism that lets IPv4 applications talk to IPv6 hosts. Its IPv6 tags are therefore correct, and nothing in it concerns the IPng candidates. |
| RFC2775 | 2000 | internet architecture, NAT, firewall, IPv6 transition | RFC 2775 is dated February 2000, years after IPv6 was chosen (RFC 1752) and specified (RFC 1883). Its section 5 analyses migration to, failure of and partial deployment of IPv6 as an existing protocol. The instructions say a document written after IPv6 was chosen keeps "IPv6 transition", so nothing changes. |
| RFC2893 | 2000 | IPv6 transition, tunneling | RFC 2893 was published in August 2000, after IPv6 was chosen (RFC 1752) and specified (RFC 1883, RFC 2460). It specifies IPv6/IPv4 transition mechanisms (dual stack, configured and automatic tunneling) for IPv6 hosts and routers, so it keeps "IPv6 transition". |
| RFC2956 | 2000 | workshop reports, NAT, IPv6 transition, renumbering, internet architecture, routing architecture, IPsec | RFC 2956 (October 2000) was written after IPv6 was specified (RFC 1883, 1995; RFC 2460, 1998). It assesses IPv6 deployment and transition from IPv4 to IPv6, including NAT-PT, SIIT and 6to4, so "IPv6 transition" is about IPv6 as chosen and stays. |
| RFC3053 | 2001 | IPv6 transition | RFC 3053 was published in January 2001, after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It describes the IPv6 Tunnel Broker, which gives IPv4-connected hosts IPv6 connectivity, so it is about IPv6 as chosen and keeps "IPv6 transition". |
| RFC3089 | 2001 | SOCKS, IPv6 transition | RFC 3089 (April 2001) was written after IPv6 was chosen (RFC 1752) and specified (RFC 1883, RFC 2460, which it cites). It describes an IPv6/IPv4 gateway between IPv6 and IPv4 nodes, so "IPv6 transition" is correct and stays. |
| RFC3142 | 2001 | IPv6 transition | RFC 3142 was published in June 2001, years after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It describes a translator that lets IPv6-only hosts reach IPv4-only hosts, so it is about IPv6 coexistence with IPv4 and keeps "IPv6 transition". |
| RFC3338 | 2002 | IPv6 transition, sockets API | RFC 3338 (October 2002) was written after IPv6 was specified (RFC 2460, RFC 2893 are cited). It specifies a dual-stack mechanism for IPv4 applications to reach IPv6 hosts, so "IPv6 transition" is correct and the pre-IPv6 concern doesn't apply. |
| RFC3574 | 2003 | IPv6 transition, cellular | RFC 3574 is dated August 2003, years after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It lists IPv4/IPv6 transition scenarios for 3GPP networks for the v6ops working group, so it is about IPv6 as chosen and keeps "IPv6 transition". The IPng rule does not apply, and the review leaves "cellular" alone. |
| RFC3701 | 2004 | IPv6 transition, IANA | RFC 3701 (March 2004) was written long after IPv6 was chosen and specified. It plans the phaseout of the 6bone IPv6 testbed and the 3FFE::/16 allocation, and says nothing about the IPng candidates or their selection. Under the instructions a post-IPv6 document keeps "IPv6 transition", and the IANA tag is outside the IPv6 subtree. |
| RFC3750 | 2004 | IPv6 transition, home networking | RFC 3750 was published in April 2004, long after IPv6 was chosen and specified. It cites RFC 2460 and defines scenarios for migrating from IPv4 to IPv6, so "IPv6 transition" stays. The home networking tag is outside this review. |
| RFC3789 | 2004 | IPv4, IPv6 transition | RFC 3789 was published in June 2004, after IPv6 was specified (RFC 1883, 1995, and later RFC 2460). It is about IPv6 readiness, meaning IPv4 dependencies in specifications, and the text says the outcome of the IPng process "was IPv6". This review only removes IPv6 tags from documents written before IPv6 was chosen, so it does not apply, and "IPv6 transition" stays. |
| RFC3790 | 2004 | IPv6 transition, IPv4 | RFC 3790 was published in June 2004, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883/2460). It audits IPv4 dependencies in existing protocols for IPv6 readiness, so it is about IPv6 as chosen and keeps "IPv6 transition". This review does not concern the IPv4 tag. |
| RFC3791 | 2004 | IPv6 transition, BGP, OSPF, RIP | RFC 3791 was published in June 2004, after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 2460). It surveys IPv4 dependencies in routing protocols to assess IPv6 readiness, and it cites the finished IPv6 protocols (RIPng, OSPFv3, RFC 2545). So this is not a pre-IPv6 IPng document, and "IPv6 transition" stays. |
| RFC3792 | 2004 | IPv6 transition, RADIUS, IPsec | RFC 3792 was published in June 2004, years after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It surveys IPv4 dependencies in Security Area specifications for the move to IPv6 as chosen. It is not about the IPng candidates or the selection among them, so the IPv6 transition tag stays. |
| RFC3794 | 2004 | IPv6 transition | RFC 3794 was published in June 2004, after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 2460). It surveys transport-area RFCs for IPv4 address dependencies as IPv6 readiness work, so the "IPv6 transition" tag is about IPv6 as chosen and stays. |
| RFC3795 | 2004 | IPv6 transition, IPv4 | RFC 3795 was published in June 2004, after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It surveys IPv4 dependencies in application specifications to make them IPv6-capable, so it is about IPv6 as chosen and keeps "IPv6 transition". The pre-IPv6 test does not apply, and it is not about the IPng candidates. |
| RFC3901 | 2004 | DNS, IPv6 transition | RFC 3901 was published in September 2004, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, then RFC 2460). It is about IPv6 as chosen, with DNS operation over mixed IPv4/IPv6 transport, so "IPv6 transition" stays. |
| RFC3904 | 2004 | IPv6 transition, 6to4, Teredo, home networking, DHCPv6 | RFC 3904 is dated September 2004, well after IPv6 was chosen (RFC 1752, 1995) and specified (RFC 1883/2460). It evaluates transition from IPv4 to IPv6 using 6to4, Teredo and tunnel brokers, so its IPv6 tags are correct and the pre-IPv6 concern does not apply. |
| RFC3974 | 2005 | SMTP, IPv6 transition, DNS | RFC 3974 was published in January 2005, after RFC 1752 (January 1995) chose IPv6 and RFC 1883 specified it in 1995. It is about IPv6 as chosen, with AAAA records, 2001:db8 addresses and IPv4/IPv6 dual-stack SMTP, so "IPv6 transition" is correct and the review does not apply. |
| RFC4029 | 2005 | IPv6 transition, 6to4, Teredo | RFC 4029 was published in March 2005, after the IPng recommendation (RFC 1752, January 1995) chose IPv6 and after IPv6 was specified (RFC 1883, December 1995). It is about introducing IPv6 as chosen into ISP networks, so its IPv6 transition, 6to4 and Teredo tags are correct and the pre-selection concern does not apply. |
| RFC4038 | 2005 | IPv6 transition, sockets API | RFC 4038 was published in March 2005, after IPv6 was specified (RFC 2460, 1998) and chosen. It is about IPv6 as specified, covering IPv4-mapped addresses, IPV6_V6ONLY and dual-stack applications, so "IPv6 transition" stays. |
| RFC4057 | 2005 | IPv6 transition | RFC 4057 was published in June 2005, after IPv6 was chosen (RFC 1752, 1995) and specified (RFC 1883, 1995). It is about enterprise IPv6 deployment and coexistence with IPv4, so "IPv6 transition" stays. |
| RFC4213 | 2005 | IPv6 transition, tunneling | RFC 4213 was published in October 2005, well after IPv6 was specified (RFC 1883/2460), and it specifies transition for IPv6 as chosen: dual stack and configured IPv6-over-IPv4 tunnels. The IPng-era exclusion does not apply, so "IPv6 transition" stays, and the tunneling tag is outside this review. |
| RFC4215 | 2005 | IPv6 transition, cellular, SIP | RFC 4215 was published in October 2005, ten years after IPv6 was chosen and specified. It analyses transition from IPv4 to IPv6 as specified, using dual stack, tunnelling and NAT-PT/SIIT, so "IPv6 transition" is correct and the review's concern does not apply. |
| RFC4241 | 2005 | DHCPv6, PPPoE, IPv6 transition, DSL | RFC 4241 was published in December 2005, after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It describes a deployed IPv6/IPv4 dual stack service, so "IPv6 transition" stays. The instructions say not to revisit whether a post-choice document is really about transition. |
| RFC4294 | 2006 | IPv6, neighbor discovery, SLAAC, DHCPv6, IPsec, MLD, Mobile IPv6, IPv6 transition, DNS, PMTUD | RFC 4294 was published in April 2006, after IPv6 was chosen (RFC 1752) and specified (RFC 1883, RFC 2460). It is about IPv6 as specified, so the IPv6 tags are correct. Its transition section covers IPv6 dual-stack and tunneling (RFC 4213), so "IPv6 transition" stays. |
| RFC4554 | 2006 | IPv6 transition, Ethernet | RFC 4554 was published in June 2006, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883 onward). It is about deploying IPv6 as specified alongside IPv4, so "IPv6 transition" stays. |
| RFC4779 | 2007 | IPv6 transition, DOCSIS, DSL, WiFi, Ethernet, DHCPv6, multicast, L2TP | RFC 4779 was published in January 2007, after IPv6 was specified (RFC 1883/2460) and widely deployed. It describes deploying IPv6 alongside IPv4 in broadband access networks, so it is about IPv6 as chosen and its transition. This review's concern does not apply, so "IPv6 transition" stays. |
| RFC4798 | 2007 | IPv6 transition, MPLS, BGP | RFC 4798 was published in February 2007, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883, then RFC 2460). It specifies 6PE for carrying IPv6 across an IPv4 MPLS core, so it is about IPv6 as chosen and its coexistence with IPv4. The "IPv6 transition" tag stays. |
| RFC4852 | 2007 | IPv6 transition, IPv6 | RFC 4852 was published in April 2007, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 2460). It analyses transition to IPv6 as specified, using mechanisms such as ISATAP, Teredo and 6to4. The IPv6 and IPv6 transition tags are correct, and the IPng-era concern doesn't apply. |
| RFC4891 | 2007 | IPsec, IPv6 transition, IKE | RFC 4891 was published in May 2007, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883 and later). It is about securing IPv6-in-IPv4 tunnels, which is a transition mechanism for IPv6 as specified, so "IPv6 transition" is correct. This review's concern, IPv6 tags on pre-IPv6 documents, does not apply. |
| RFC4942 | 2007 | IPv6 transition, IPv6, operational security, firewall | RFC 4942 was published in September 2007, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883, then RFC 2460). It is about security of IPv6 and IPv4/IPv6 coexistence, so the IPv6 and IPv6 transition tags are correct and this concern does not apply. |
| RFC4966 | 2007 | IPv6 transition, NAT, SIIT, DNS | RFC 4966 is dated July 2007, long after IPv6 was chosen and specified. It analyses NAT-PT, an IPv6/IPv4 transition mechanism for IPv6 as specified, and recommends moving RFC 2766 to Historic. "IPv6 transition" and "SIIT" are correct, and this review's concern does not apply. |
| RFC5181 | 2008 | WiMAX, IPv6 transition, Mobile IPv6 | RFC 5181 was published in May 2008, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv6 as specified, deployed over IEEE 802.16 alongside IPv4, so the review's rule keeps "IPv6 transition" and the other tags. |
| RFC5211 | 2008 | IPv6 transition | RFC 5211 (July 2008) was written well after IPv6 was chosen (RFC 1752) and specified (RFC 1883 and later). It is a plan for moving from IPv4 to IPv6, so "IPv6 transition" is correct and this review does not apply. |
| RFC5454 | 2009 | Mobile IPv4, IPv6 transition | RFC 5454 was published in March 2009, long after IPv6 was chosen (RFC 1752) and specified (RFC 2460). It is about IPv6 as specified, tunnelled over IPv4 for dual-stack mobile nodes. The pre-IPv6 exemption does not apply, and a post-IPv6 document keeps "IPv6 transition". |
| RFC5555 | 2009 | Mobile IPv6, NEMO, NAT, IPv6 transition | RFC 5555 was published in June 2009, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883 and successors). It is about IPv6 as chosen: Mobile IPv6 extended for dual-stack IPv4/IPv6 coexistence. The pre-IPv6 rule does not apply, so "IPv6 transition" stays. |
| RFC5572 | 2010 | IPv6 transition, tunneling, NAT | RFC 5572 was published in February 2010, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It specifies a tunnel broker mechanism for IPv6/IPv4 coexistence, so the "IPv6 transition" tag is about IPv6 as chosen and stays. |
| RFC5720 | 2010 | routing architecture, IPv6 transition, tunneling, IP mobility, multihoming | RFC 5720 was published in February 2010, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 2460). It is about IPv6/IPv4 coexistence using IPv6 as an overlay over IPv4, not about the IPng candidates. The "IPv6 transition" tag stays. |
| RFC5747 | 2010 | BGP, IPv6 transition, softwire | RFC 5747 was published in March 2010, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv4-over-IPv6 transit on an IPv6 backbone, so its transition tags concern IPv6 as chosen and the review does not apply. |
| RFC6036 | 2010 | IPv6 transition, IPv6 | RFC 6036 was published in October 2010, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It reports a 2010 survey of ISP IPv6 deployment, so it is about IPv6 as chosen and keeps its IPv6 and IPv6 transition tags. |
| RFC6052 | 2010 | IPv6 transition, addressing | RFC 6052 was published in October 2010, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It specifies IPv4/IPv6 translator addressing for IPv6 as chosen, so the "IPv6 transition" tag stays. |
| RFC6127 | 2011 | IPv6 transition, CGN, DS-Lite, NAT64 | RFC 6127 was published in May 2011, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv4/IPv6 co-existence and transition as IPv4 runs out, so its IPv6 transition tags are correct. The IPng-era rule does not apply. |
| RFC6139 | 2011 | routing architecture, IPv6 transition, tunneling, IP mobility | RFC 6139 was published in February 2011, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, then RFC 2460). It is not about the IPng candidates or their selection. Its Section 4.4 covers IPv4/IPv6 coexistence and translation, so "IPv6 transition" stays. Whether that tag is the right depth is outside this review. |
| RFC6144 | 2011 | IPv6 transition, NAT64, SIIT, DNS64 | RFC 6144 was published in April 2011, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv4/IPv6 translation as a coexistence and transition tool for IPv6 as specified, not about the IPng candidates, so the IPv6 transition tag and its SIIT and NAT64 children stay. |
| RFC6156 | 2011 | TURN, IPv6 transition | RFC 6156 was published in April 2011, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It specifies IPv4/IPv6 relaying for TURN, so it is about IPv6 as chosen and its coexistence with IPv4. The pre-IPv6 concern does not apply, and the instructions say not to revisit whether it is really about transition. |
| RFC6157 | 2011 | SIP, IPv6 transition, SDP, ICE | RFC 6157 was published in April 2011, long after IPv6 was chosen (RFC 1752, 1995) and specified (RFC 1883, 1995). It is about IPv4/IPv6 coexistence in SIP, so it keeps "IPv6 transition", and the pre-selection concern does not apply. |
| RFC6169 | 2011 | tunneling, NAT, IPv6 transition | RFC 6169 was published in April 2011, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883). Under the review's rule, a document written after IPv6 was chosen keeps "IPv6 transition", and whether it is really about transition is not this review's question. |
| RFC6180 | 2011 | IPv6 transition, DS-Lite, 6rd, NAT64 | RFC 6180 was published in May 2011, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It gives guidance on deploying IPv6 alongside IPv4, so its IPv6 transition tags are about IPv6 as chosen and stay. |
| RFC6219 | 2011 | SIIT, IPv6 transition, DNS64 | RFC 6219 was published in May 2011, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It describes an IPv4/IPv6 translation deployment between CERNET (IPv4) and CERNET2 (IPv6), so its IPv6 transition and SIIT tags apply to IPv6 as chosen. This review does not apply. |
| RFC6264 | 2011 | CGN, IPv6 transition, 6rd, DS-Lite | RFC 6264 was published in June 2011, well after IPv6 was chosen (RFC 1752, 1995) and specified (RFC 1883, 1995). It is about IPv4-to-IPv6 transition with 6rd and DS-Lite, so the IPv6 tags are correct and this review's concern does not apply. |
| RFC6272 | 2011 | internet architecture, IoT, security, IPv6 transition, routing | RFC 6272 was published in June 2011, long after IPv6 was specified (RFC 1883/2460) and chosen. It advises on IPv4/IPv6 coexistence using RFC 6180, 6rd, and NAT64/SIIT, so "IPv6 transition" is about IPv6 as chosen and stays. The concern does not apply. |
| RFC6312 | 2011 | IPv6 transition, NAT, cellular, CGN | RFC 6312 was published in July 2011, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about deploying IPv6 as specified in mobile networks, including dual-stack and IPv6-IPv4 translation. The IPv6 transition tag is correct and stays. |
| RFC6324 | 2011 | IPv6 transition, ISATAP, 6rd, 6to4, operational security | RFC 6324 was published in August 2011, long after IPv6 was chosen (RFC 1752, 1995) and specified (RFC 1883). It is about attacks on IPv6-in-IPv4 tunnels (ISATAP, 6to4, 6rd), not the IPng candidates or the selection process, so its IPv6 tags are correct and the pre-selection concern does not apply. |
| RFC6342 | 2011 | IPv6 transition, CGN, cellular | RFC 6342 was published in August 2011, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about deploying IPv6 and IPv4 coexistence in mobile networks, so "IPv6 transition" is correct. The pre-IPv6 concern does not apply. |
| RFC6384 | 2011 | FTP, IPv6 transition | RFC 6384 was published in October 2011, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv6-to-IPv4 translation as deployed, citing RFC 6145 and RFC 6146, so the "IPv6 transition" tag stays. The pre-IPv6 rule does not apply. |
| RFC6434 | 2011 | IPv6, neighbor discovery, SLAAC, DHCPv6, MLD, IPsec, IPv6 transition, IP mobility | RFC 6434 was published in December 2011, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883, then RFC 2460). It is about IPv6 as specified, and it states requirements for IPv6 nodes, including dual stack and tunneling transition (RFC 4213). The pre-IPv6 concern does not apply, so all IPv6-subtree tags stay. |
| RFC6535 | 2012 | IPv6 transition, sockets API, DNS64 | RFC 6535 was published in February 2012, long after IPv6 was specified (RFC 1883/2460). It is about IPv6 as chosen: translation between IPv4-only applications and IPv6-only peers. The "IPv6 transition" tag is therefore correct and stays, and no IPng candidate material is involved. |
| RFC6586 | 2012 | IPv6 transition, NAT64, DNS64 | RFC 6586 was published in April 2012, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It reports on running an IPv6-only network with NAT64/DNS64 access to IPv4, so its IPv6 tags describe IPv6 as chosen and are correct. |
| RFC6589 | 2012 | IPv6 transition, DNS | RFC 6589 was published in April 2012, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about transitioning content to IPv6 as chosen, including dual stack and World IPv6 Day, so "IPv6 transition" is correct and this review does not apply. |
| RFC6732 | 2012 | 6to4, CGN, IPv6 transition | RFC 6732 was published in September 2012, long after IPv6 was specified (RFC 1883/2460). It is about IPv6 transition via 6to4 relays with prefix translation. The pre-IPv6 rule does not apply, so the IPv6 transition and 6to4 tags stay. |
| RFC6751 | 2012 | IPv6 transition, NAT | RFC 6751 was published in October 2012, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883, RFC 2460). It specifies 6a44, an IPv6-over-UDP/IPv4 tunnelling mechanism, so "IPv6 transition" is correct and the review does not apply. |
| RFC6782 | 2012 | IPv6 transition, 6rd, DS-Lite, NAT64, CGN | RFC 6782 was published in November 2012, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 2460). It is a deployment framework for IPv6 transition, so its IPv6 tags describe IPv6 as chosen, and the pre-IPv6 rule does not apply. |
| RFC6883 | 2013 | IPv6, IPv6 transition | RFC 6883 was published in March 2013, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883/2460). It is guidance on deploying IPv6 and dual-stack service and on coping with transition technologies, so it is about IPv6 as chosen. The IPv6 and IPv6 transition tags stay. |
| RFC6947 | 2013 | SDP, IPv6 transition | RFC 6947 was published in May 2013, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv4/IPv6 coexistence in SDP, so "IPv6 transition" stays. This review does not apply to it. |
| RFC6992 | 2013 | OSPFv3, IPv6 transition | RFC 6992 was published in July 2013, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv4/IPv6 coexistence over an IPv6-only core, so the review's pre-IPv6 concern does not apply and "IPv6 transition" stays. |
| RFC7059 | 2013 | IPv6 transition, tunneling, 6to4, Teredo, 6rd, ISATAP, GRE, LISP | RFC 7059 was published in November 2013, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It compares IPv6-over-IPv4 tunnel mechanisms such as 6to4, 6rd, ISATAP and Teredo, so its IPv6 tags are about IPv6 as chosen and the review does not apply. |
| RFC7123 | 2014 | IPv6 transition, operational security, 6to4, Teredo, ISATAP, 6rd | RFC 7123 was published in February 2014, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 2460). It discusses filtering of native IPv6 and of transition mechanisms such as 6to4, Teredo, ISATAP and 6rd, so its IPv6 tags describe IPv6 as chosen and should stay. |
| RFC7269 | 2014 | NAT64, DNS64, IPv6 transition | RFC 7269 was published in June 2014, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, RFC 2460). It is about deploying NAT64 for IPv6/IPv4 coexistence, not about the IPng candidates, so "IPv6 transition" stays. |
| RFC7341 | 2014 | DHCPv6, DHCP, IPv6 transition | RFC 7341 was published in August 2014, well after IPv6 was specified (RFC 1883/2460) and deployed. It is about IPv6 as chosen, a DHCPv6 transport carrying DHCPv4 for IPv4 service over IPv6-only networks. The "IPv6 transition" tag stays, and the IPng pre-selection concern does not apply. |
| RFC7381 | 2014 | IPv6, IPv6 transition, addressing | RFC 7381 was published in October 2014, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is guidance for deploying IPv6 as specified, including transition and translation (NAT64, DNS64, dual-stack), so its IPv6 tags are correct and this review does not apply. |
| RFC7445 | 2015 | cellular, IPv6 transition | RFC 7445 was published in March 2015, long after IPv6 was chosen and specified. It analyses failure cases for IPv6 roaming in 3GPP networks, so it is about IPv6 as chosen, and its IPv6 transition tag stays. |
| RFC7849 | 2016 | cellular, 464XLAT, DHCPv6, PCP, ROHC, IPv6 transition | RFC 7849 was published in May 2016, long after IPv6 was specified (RFC 1883/2460) and chosen. It is a profile of IPv6 as specified, so the "IPv6 transition" tag stays. |
| RFC7949 | 2016 | OSPFv3, IPv6 transition | RFC 7949 was published in August 2016, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, then RFC 2460). It is about moving from an IPv4-only OSPFv2 domain to dual-stack or IPv6, so "IPv6 transition" stays. |
| RFC8114 | 2017 | multicast, IPv6 transition, DS-Lite, IGMP, MLD, PIM-SM, SSM | RFC 8114 was published in March 2017, well after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is about IPv4/IPv6 coexistence for DS-Lite multicast, not about the IPng candidates, so "IPv6 transition" and "DS-Lite" stay. |
| RFC8115 | 2017 | DHCPv6, IPv6 transition | RFC 8115 was published in March 2017, after IPv6 was chosen (RFC 1752) and specified (RFC 1883). The instructions say a document written after IPv6 was chosen keeps "IPv6 transition", and whether it is really about transition is not this review's question. |
| RFC8215 | 2017 | IPv6 transition, addressing | RFC 8215 was published in August 2017, after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It reserves an IPv6 prefix for IPv4/IPv6 translation, so it is about IPv6 as chosen and keeps "IPv6 transition". The pre-IPv6 rule does not apply. |
| RFC8219 | 2017 | benchmarking, IPv6 transition, DNS64 | RFC 8219 was published in August 2017, well after IPv6 was chosen (RFC 1752, 1995) and specified (RFC 1883, 1995). It benchmarks IPv6 transition technologies such as NAT64, 464XLAT and MAP, so its IPv6 tags are correct and it is not about the IPng candidates. |
| RFC8468 | 2018 | performance measurement, IPv6, IPv6 transition | RFC 8468 is dated November 2018 and cites RFC 8200 for IPv6, so it was written well after IPv6 was chosen and specified. The pre-IPv6 concern does not apply, and the instructions say such documents keep "IPv6 transition" without revisiting whether it fits. |
| RFC8483 | 2018 | DNS, DNSSEC, IPv6 transition | RFC 8483 was published in October 2018, after the IPng selection (RFC 1752, 1995) and IPv6's specification (RFC 1883, 1995). It describes IPv6-only operation of a DNS root testbed, so the "IPv6 transition" tag does not fall under this review's concern about pre-IPv6 documents. |
| RFC8585 | 2019 | IPv6 transition, 464XLAT, DS-Lite, MAP, DHCPv6, softwire | RFC 8585 was published in May 2019, well after IPv6 was specified (RFC 1883 in 1995, later RFC 8200). It sets requirements for IPv6 CE routers to deliver IPv4-as-a-Service over IPv6-only access, so its transition content concerns IPv6 as chosen. The IPv6 tags stay, and none of them is there because a candidate later became IPv6. |
| RFC8925 | 2020 | DHCP, IPv6 transition | RFC 8925 was published in October 2020, well after IPv6 was chosen and specified. It is about IPv6-only operation with NAT64 on IPv6-mostly networks, so the IPv6 transition tag is not a pre-IPv6 tag. Per the instructions, a post-choice document keeps it. |
| RFC8950 | 2020 | BGP, L3VPN, MVPN, IPv6 transition | RFC 8950 is dated November 2020, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It deals with IPv6 as it exists, advertising IPv4 NLRI with an IPv6 next hop. The instructions say a document written after IPv6 was chosen keeps "IPv6 transition", so no tag changes. |
| RFC8983 | 2021 | IKE, IPv6 transition | RFC 8983 was published in February 2021, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It is not about the IPng candidates, so the review's rule keeps "IPv6 transition" and does not ask whether it fits. |
| RFC9099 | 2021 | operational security, IPv6, neighbor discovery, IPv6 transition, SAVI | RFC 9099 was published in August 2021, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 8200). It is about operating IPv6 as specified, including its transition and coexistence mechanisms, so the IPv6 tags are correct and the pre-IPv6 concern does not apply. |
| RFC9313 | 2022 | 464XLAT, DS-Lite, MAP, softwire, IPv6 transition | RFC 9313 was published in October 2022, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883). It compares IPv4aaS transition technologies (464XLAT, DS-Lite, lw4o6, MAP-E, MAP-T) for IPv6-only networks, so it is about IPv6 as chosen. The pre-IPv6 rule does not apply, and every IPv6-subtree tag stays. |
| RFC9386 | 2023 | IPv6, IPv6 transition | RFC 9386 was published in April 2023, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, RFC 8200). It is about IPv6 as deployed, including dual-stack and IPv4aaS transition, so its IPv6 tags are correct and this concern does not apply. |
| RFC10001 | 2026 | DNS, IPv6 transition | RFC 10001 was published in August 2026, long after IPv6 was chosen (RFC 1752) and specified (RFC 1883, later RFC 8200). It is about IPv6 as deployed, namely DNS in mixed IPv4/IPv6 networks with NAT64 and PREF64. The pre-IPv6 rule does not apply, so "IPv6 transition" stays. |

## Decision

- 2026-11-30 **applied** by Jay Daley: RFC1454, RFC1621, RFC1671, RFC1676, RFC1678, RFC1682, RFC1710, RFC1726. All eight proposed changes accepted.
