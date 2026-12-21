# Review 2026-12-17-relations-rulings: Relations under three rulings, for the RFCs they touch

Opened 2026-12-17 by Jay Daley. Relations review run 2026-12-17 with claude-sonnet-5-5 (medium effort), one fresh context per RFC; instructions fcb13201d1e8, prompt ceb4c6dcde8a; index of 9871 RFCs; reported cost $112.47.

**Status: applied.** 1055 of 1055 RFCs in scope reviewed: 600 (56.9%) with proposed changes, 493 (46.7%) losing a tag and 159 (15.1%) gaining one. Every change is in changes.md.

## Relations

| Relation | Carried tags | Rejected tags |
|---|---|---|
| about | 2135 (71.8%) | 225 (4.4%) |
| uses | 366 (12.3%) | 1047 (20.7%) |
| mentions | 451 (15.2%) | 3232 (63.9%) |
| wrong-meaning | 7 (0.2%) | 36 (0.7%) |
| implied | 16 (0.5%) | 517 (10.2%) |
| all | 2975 | 5057 |

A carried tag judged uses, mentions or wrong-meaning is removed; a rejected tag judged about is added.

## Most often changed

- Removed as uses (364): SDP 24, SIP 15, DNS 13, XML 12, BGP 11, media types 11, URI 9, TLS 8, IPv6 7, JSON 7, Kerberos 6, ASN.1 6, Diffserv 6, RTP 5, ECN 5, CMS 5, MIME 4, DNSSEC 4, RSVP-TE 4, MPLS 4, DNS-SD 4, segment routing 4, CoAP 4, OTP 3, RTCP 3.
- Removed as mentions or wrong-meaning (455): ARPANET 15, Telnet 15, FTP 13, QoS 9, DNS 8, RFC series 8, WHOIS 8, NAT 8, SMTP 7, traceroute 7, MIB 7, AQM 6, Diffserv 6, ICMP 5, SNMP 5, Gopher 5, WAIS 5, MPLS 5, addressing 4, directory services 4, congestion control 4, ECN 4, Netnews 4, mailing lists 4, IPv6 4.
- Added (225): SHA 46, HMAC 20, MD5 14, RSA 13, transport mapping 10, workshop reports 9, ECDSA 8, AES 8, authentication 7, key management 6, routing security 6, IANA 5, DES 3, RC4 3, PBKDF2 3, addressing 3, checksum 3, Curve25519 3, ARPANET 2, TCP 2, authorization 2, ESP 2, RSVP-TE 2, neighbor discovery 2, security 2.
- Uses recorded (uses judgements and further uses, 1753): IANA 112, ABNF 77, ASN.1 67, TLS 51, media types 50, X.509 48, UDP 48, IPv6 48, DNS 45, HTTP 44, SDP 43, URI 42, TCP 41, XML 41, Base64 34, SHA 29, UTF-8 29, JSON 29, SIP 24, BGP 23, MIME 22, IPv4 20, HMAC 19, DTLS 18, CDDL 18.

## Second opinion

819 of 819 proposed removals have a second opinion: 566 agreed, 253 would be kept (uses 167 of 364; mentions or wrong-meaning 86 of 455). A removal the second opinion would keep is marked in changes.md.

- Kept by the second opinion, by tag: BGP 10, DNS 9, SIP 9, SDP 7, Diffserv 6, IPv6 6, URI 5, segment routing 5, ARPANET 4, MPLS 4, TLS 4, ECN 4, TCP 3, MIB 3, NAT 3, PIM-SM 3, MLD 3, EAP 3, RTP 3, RSVP-TE 3, GMPLS 3, CMS 3, NCP 2, Telnet 2, email 2.

## If applied

Applying every relation (only removals the second opinion agreed with): 566 tags removed from 341 RFCs (uses 197, mentions 364, wrong-meaning 5); 225 tags added to 159 RFCs; uses recorded for 573 RFCs (not IANA). apply --relations takes one set of relations at a time.

## Flagged for a closer look

- R7: a tag kept so that one remains (5): RFC243, RFC290, RFC1689, RFC1807, RFC2839
- primary tag removed (35): RFC295, RFC770, RFC844, RFC1152, RFC1210, RFC1298, RFC1349, RFC1614, RFC1689, RFC1937, RFC2888, RFC2956, RFC3002, RFC3104, RFC3436, RFC3796, RFC4557, RFC4722, RFC5164, RFC5269, RFC5275, RFC5594, RFC5817, RFC5845, RFC6219, RFC8392, RFC8403, RFC8794, RFC9176, RFC9185, RFC9296, RFC9521, RFC9932, RFC9969, RFC9998

## Feedback

> A follow-up to 2026-12-15-corpus-relations (every tag judged about, uses or mentions, over all
> 9,786 RFCs, with a second opinion on each removal). The second opinion disagreed with 989 of the
> 2,130 removals. Reading the disagreements found three classes where the test was unclear, and
> Jay Daley ruled on them (17 Dec 2026):
>   1. Cryptographic algorithm choice: "these do count as subjects as the choice of an algorithm is
>      a significant thing and changes how people use the technology."
>   2. Analysis of an interaction with X: "these are also kept though the link is only there if it
>      really is an analysis and therefore something new is learnt about X, not if it is simply a
>      use of it."
>   3. Surveys, catalogues and workshop reports: "these are just mentions."
> This review asks again, under the amended instructions, about the RFCs those rulings touch: every
> RFC with a removal the second opinion disagreed with (817); every RFC whose carried tag, or a
> rejected tag its title names, is a cryptographic algorithm judged uses (122); and every survey,
> catalogue, status report, workshop report and user guide (201). For these RFCs its results
> replace those of 2026-12-15-corpus-relations; for every other RFC the earlier results stand.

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
> Three rulings by Jay Daley on classes the test left unclear (17 Dec 2026):
>   - Choosing a cryptographic algorithm for a protocol is about that algorithm: a cipher suite,
>     "Using HMAC-SHA-256 with IPsec", or a document that moves a protocol from SHA-1 to SHA-256 is
>     about the algorithms it chooses, as well as the protocol. The choice changes how the
>     technology is used. A document that only uses an algorithm another document chose for it
>     (computes an HMAC as its protocol requires) still uses it.
>   - A document that analyses its own protocol's interaction with X is about X only if it is a
>     real analysis from which something new is learnt about X (where X works and fails, what X
>     lacks, how X behaves in that setting). A section that only says how X is used, or that X is
>     used, is uses.
>   - In a survey, catalogue, status report, workshop report, user guide or registry listing (such
>     as Assigned Numbers), the subjects it lists or reports on are mentions, even when one has its
>     own section or is a recurring theme; only the subject of the document as a whole (the
>     workshop's own subject, the registry itself) is about.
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

rfcs: RFC3, RFC33, RFC66, RFC78, RFC98, RFC100, RFC111, RFC138, RFC152, RFC162, RFC218, RFC221, RFC222, RFC243, RFC290, RFC295, RFC309, RFC320, RFC327, RFC355, RFC357, RFC460, RFC471, RFC504, RFC523, RFC543, RFC565, RFC644, RFC666, RFC669, RFC678, RFC679, RFC701, RFC702, RFC703, RFC720, RFC739, RFC750, RFC751, RFC755, RFC758, RFC762, RFC770, RFC776, RFC787, RFC790, RFC820, RFC828, RFC831, RFC834, RFC837, RFC838, RFC842, RFC843, RFC844, RFC845, RFC846, RFC847, RFC870, RFC876, RFC883, RFC896, RFC900, RFC923, RFC939, RFC943, RFC945, RFC948, RFC960, RFC971, RFC989, RFC990, RFC1010, RFC1012, RFC1016, RFC1017, RFC1018, RFC1019, RFC1040, RFC1053, RFC1060, RFC1090, RFC1113, RFC1117, RFC1118, RFC1144, RFC1147, RFC1150, RFC1152, RFC1175, RFC1177, RFC1178, RFC1183, RFC1206, RFC1207, RFC1210, RFC1222, RFC1237, RFC1241, RFC1251, RFC1254, RFC1277, RFC1290, RFC1292, RFC1296, RFC1298, RFC1302, RFC1309, RFC1322, RFC1325, RFC1336, RFC1340, RFC1349, RFC1355, RFC1357, RFC1359, RFC1391, RFC1392, RFC1402, RFC1405, RFC1411, RFC1419, RFC1423, RFC1426, RFC1432, RFC1435, RFC1446, RFC1462, RFC1463, RFC1470, RFC1482, RFC1486, RFC1491, RFC1496, RFC1520, RFC1528, RFC1530, RFC1539, RFC1544, RFC1555, RFC1557, RFC1569, RFC1576, RFC1578, RFC1580, RFC1592, RFC1594, RFC1598, RFC1614, RFC1619, RFC1630, RFC1632, RFC1635, RFC1636, RFC1642, RFC1689, RFC1700, RFC1709, RFC1718, RFC1731, RFC1739, RFC1746, RFC1751, RFC1760, RFC1790, RFC1791, RFC1807, RFC1810, RFC1830, RFC1853, RFC1855, RFC1862, RFC1864, RFC1865, RFC1886, RFC1937, RFC1941, RFC1948, RFC1983, RFC1986, RFC1993, RFC2003, RFC2007, RFC2023, RFC2032, RFC2035, RFC2072, RFC2076, RFC2079, RFC2082, RFC2085, RFC2095, RFC2096, RFC2110, RFC2116, RFC2130, RFC2150, RFC2151, RFC2158, RFC2160, RFC2162, RFC2166, RFC2172, RFC2185, RFC2195, RFC2196, RFC2202, RFC2222, RFC2230, RFC2231, RFC2247, RFC2253, RFC2260, RFC2280, RFC2288, RFC2292, RFC2303, RFC2316, RFC2317, RFC2353, RFC2354, RFC2381, RFC2385, RFC2398, RFC2404, RFC2405, RFC2419, RFC2422, RFC2424, RFC2428, RFC2464, RFC2469, RFC2487, RFC2488, RFC2491, RFC2504, RFC2517, RFC2519, RFC2546, RFC2547, RFC2556, RFC2590, RFC2623, RFC2637, RFC2640, RFC2654, RFC2664, RFC2686, RFC2688, RFC2689, RFC2690, RFC2695, RFC2708, RFC2716, RFC2724, RFC2726, RFC2732, RFC2747, RFC2768, RFC2785, RFC2791, RFC2792, RFC2814, RFC2817, RFC2828, RFC2830, RFC2839, RFC2850, RFC2857, RFC2860, RFC2868, RFC2869, RFC2874, RFC2877, RFC2880, RFC2888, RFC2892, RFC2901, RFC2902, RFC2905, RFC2913, RFC2915, RFC2942, RFC2955, RFC2956, RFC2959, RFC2967, RFC2981, RFC2985, RFC2995, RFC3002, RFC3006, RFC3016, RFC3027, RFC3030, RFC3075, RFC3078, RFC3088, RFC3102, RFC3104, RFC3105, RFC3110, RFC3125, RFC3141, RFC3145, RFC3156, RFC3160, RFC3168, RFC3175, RFC3188, RFC3190, RFC3191, RFC3216, RFC3232, RFC3234, RFC3236, RFC3250, RFC3263, RFC3266, RFC3272, RFC3287, RFC3288, RFC3290, RFC3308, RFC3353, RFC3370, RFC3383, RFC3389, RFC3398, RFC3404, RFC3405, RFC3414, RFC3436, RFC3438, RFC3444, RFC3449, RFC3457, RFC3458, RFC3482, RFC3507, RFC3529, RFC3535, RFC3537, RFC3549, RFC3554, RFC3555, RFC3562, RFC3567, RFC3568, RFC3569, RFC3579, RFC3580, RFC3595, RFC3634, RFC3642, RFC3645, RFC3647, RFC3681, RFC3682, RFC3687, RFC3717, RFC3770, RFC3789, RFC3790, RFC3791, RFC3792, RFC3793, RFC3794, RFC3795, RFC3796, RFC3819, RFC3822, RFC3826, RFC3832, RFC3846, RFC3853, RFC3862, RFC3875, RFC3890, RFC3919, RFC3927, RFC3944, RFC3945, RFC3961, RFC3962, RFC3974, RFC3976, RFC4014, RFC4023, RFC4029, RFC4049, RFC4051, RFC4058, RFC4072, RFC4075, RFC4114, RFC4116, RFC4124, RFC4128, RFC4163, RFC4170, RFC4173, RFC4182, RFC4185, RFC4186, RFC4190, RFC4192, RFC4201, RFC4217, RFC4241, RFC4250, RFC4275, RFC4280, RFC4287, RFC4304, RFC4322, RFC4340, RFC4342, RFC4344, RFC4356, RFC4359, RFC4368, RFC4385, RFC4386, RFC4417, RFC4420, RFC4423, RFC4432, RFC4441, RFC4468, RFC4473, RFC4509, RFC4513, RFC4520, RFC4552, RFC4557, RFC4559, RFC4560, RFC4570, RFC4571, RFC4585, RFC4588, RFC4610, RFC4611, RFC4634, RFC4635, RFC4642, RFC4659, RFC4661, RFC4677, RFC4689, RFC4695, RFC4702, RFC4715, RFC4722, RFC4738, RFC4740, RFC4758, RFC4765, RFC4766, RFC4771, RFC4784, RFC4804, RFC4809, RFC4818, RFC4822, RFC4823, RFC4843, RFC4854, RFC4868, RFC4869, RFC4890, RFC4903, RFC4904, RFC4914, RFC4924, RFC4939, RFC4948, RFC4967, RFC4968, RFC4972, RFC4976, RFC4979, RFC4981, RFC4984, RFC4985, RFC4990, RFC4993, RFC4998, RFC5019, RFC5022, RFC5026, RFC5038, RFC5043, RFC5044, RFC5058, RFC5066, RFC5081, RFC5105, RFC5110, RFC5112, RFC5118, RFC5124, RFC5126, RFC5129, RFC5132, RFC5156, RFC5164, RFC5172, RFC5186, RFC5188, RFC5190, RFC5198, RFC5202, RFC5208, RFC5221, RFC5245, RFC5251, RFC5253, RFC5263, RFC5265, RFC5269, RFC5274, RFC5275, RFC5289, RFC5304, RFC5310, RFC5317, RFC5351, RFC5382, RFC5398, RFC5415, RFC5423, RFC5487, RFC5504, RFC5509, RFC5516, RFC5518, RFC5544, RFC5547, RFC5551, RFC5553, RFC5559, RFC5565, RFC5566, RFC5567, RFC5594, RFC5624, RFC5635, RFC5638, RFC5642, RFC5685, RFC5689, RFC5696, RFC5702, RFC5704, RFC5707, RFC5709, RFC5710, RFC5721, RFC5749, RFC5751, RFC5754, RFC5757, RFC5760, RFC5761, RFC5762, RFC5763, RFC5765, RFC5783, RFC5784, RFC5811, RFC5814, RFC5817, RFC5843, RFC5845, RFC5857, RFC5869, RFC5874, RFC5877, RFC5912, RFC5924, RFC5926, RFC5928, RFC5934, RFC5948, RFC5954, RFC5958, RFC5959, RFC5967, RFC6008, RFC6019, RFC6020, RFC6022, RFC6029, RFC6033, RFC6054, RFC6057, RFC6064, RFC6084, RFC6087, RFC6091, RFC6106, RFC6109, RFC6110, RFC6112, RFC6119, RFC6123, RFC6127, RFC6135, RFC6138, RFC6139, RFC6160, RFC6161, RFC6179, RFC6193, RFC6209, RFC6212, RFC6216, RFC6219, RFC6224, RFC6230, RFC6234, RFC6239, RFC6240, RFC6241, RFC6245, RFC6253, RFC6281, RFC6283, RFC6285, RFC6294, RFC6295, RFC6297, RFC6301, RFC6302, RFC6303, RFC6308, RFC6314, RFC6320, RFC6321, RFC6335, RFC6346, RFC6355, RFC6360, RFC6365, RFC6368, RFC6379, RFC6382, RFC6392, RFC6402, RFC6403, RFC6411, RFC6416, RFC6418, RFC6426, RFC6436, RFC6438, RFC6449, RFC6454, RFC6462, RFC6471, RFC6476, RFC6488, RFC6501, RFC6502, RFC6506, RFC6526, RFC6536, RFC6539, RFC6574, RFC6584, RFC6594, RFC6611, RFC6627, RFC6632, RFC6642, RFC6643, RFC6659, RFC6664, RFC6668, RFC6669, RFC6678, RFC6679, RFC6682, RFC6695, RFC6713, RFC6723, RFC6743, RFC6751, RFC6764, RFC6782, RFC6786, RFC6791, RFC6796, RFC6805, RFC6836, RFC6876, RFC6901, RFC6910, RFC6911, RFC6914, RFC6935, RFC6936, RFC6940, RFC6951, RFC6955, RFC6967, RFC6992, RFC7019, RFC7049, RFC7050, RFC7055, RFC7063, RFC7079, RFC7082, RFC7094, RFC7111, RFC7115, RFC7118, RFC7132, RFC7135, RFC7145, RFC7156, RFC7163, RFC7183, RFC7192, RFC7201, RFC7209, RFC7212, RFC7213, RFC7246, RFC7251, RFC7259, RFC7266, RFC7268, RFC7276, RFC7295, RFC7298, RFC7305, RFC7308, RFC7318, RFC7319, RFC7325, RFC7328, RFC7345, RFC7349, RFC7350, RFC7393, RFC7397, RFC7426, RFC7431, RFC7455, RFC7468, RFC7479, RFC7487, RFC7500, RFC7510, RFC7518, RFC7543, RFC7551, RFC7552, RFC7560, RFC7564, RFC7573, RFC7585, RFC7589, RFC7593, RFC7609, RFC7620, RFC7622, RFC7630, RFC7657, RFC7660, RFC7663, RFC7677, RFC7687, RFC7712, RFC7714, RFC7721, RFC7725, RFC7728, RFC7745, RFC7749, RFC7759, RFC7786, RFC7788, RFC7798, RFC7826, RFC7831, RFC7843, RFC7850, RFC7852, RFC7859, RFC7860, RFC7866, RFC7912, RFC7933, RFC7935, RFC7952, RFC7957, RFC7982, RFC8009, RFC8021, RFC8023, RFC8031, RFC8035, RFC8037, RFC8043, RFC8054, RFC8064, RFC8073, RFC8080, RFC8085, RFC8088, RFC8090, RFC8091, RFC8094, RFC8097, RFC8106, RFC8114, RFC8117, RFC8122, RFC8124, RFC8133, RFC8143, RFC8146, RFC8148, RFC8152, RFC8155, RFC8157, RFC8206, RFC8208, RFC8240, RFC8255, RFC8267, RFC8284, RFC8291, RFC8323, RFC8331, RFC8332, RFC8337, RFC8341, RFC8348, RFC8351, RFC8352, RFC8365, RFC8366, RFC8382, RFC8385, RFC8390, RFC8392, RFC8403, RFC8404, RFC8418, RFC8424, RFC8432, RFC8433, RFC8442, RFC8443, RFC8445, RFC8458, RFC8460, RFC8461, RFC8462, RFC8463, RFC8465, RFC8470, RFC8477, RFC8484, RFC8511, RFC8517, RFC8518, RFC8522, RFC8529, RFC8549, RFC8556, RFC8572, RFC8573, RFC8578, RFC8601, RFC8608, RFC8611, RFC8615, RFC8618, RFC8634, RFC8643, RFC8657, RFC8662, RFC8675, RFC8686, RFC8691, RFC8702, RFC8705, RFC8709, RFC8720, RFC8723, RFC8731, RFC8732, RFC8737, RFC8740, RFC8752, RFC8754, RFC8755, RFC8756, RFC8772, RFC8776, RFC8778, RFC8780, RFC8790, RFC8794, RFC8796, RFC8803, RFC8821, RFC8824, RFC8835, RFC8836, RFC8850, RFC8851, RFC8857, RFC8873, RFC8882, RFC8883, RFC8887, RFC8888, RFC8921, RFC8922, RFC8949, RFC8953, RFC8957, RFC8967, RFC8973, RFC8980, RFC9014, RFC9022, RFC9025, RFC9026, RFC9030, RFC9031, RFC9045, RFC9047, RFC9050, RFC9053, RFC9065, RFC9071, RFC9075, RFC9079, RFC9086, RFC9092, RFC9095, RFC9101, RFC9103, RFC9117, RFC9125, RFC9148, RFC9155, RFC9164, RFC9173, RFC9176, RFC9180, RFC9185, RFC9210, RFC9231, RFC9246, RFC9254, RFC9277, RFC9289, RFC9294, RFC9296, RFC9307, RFC9310, RFC9317, RFC9318, RFC9319, RFC9321, RFC9337, RFC9355, RFC9362, RFC9373, RFC9381, RFC9393, RFC9432, RFC9434, RFC9449, RFC9456, RFC9459, RFC9477, RFC9487, RFC9490, RFC9491, RFC9494, RFC9495, RFC9497, RFC9505, RFC9512, RFC9521, RFC9522, RFC9528, RFC9532, RFC9547, RFC9573, RFC9592, RFC9598, RFC9625, RFC9645, RFC9646, RFC9653, RFC9655, RFC9659, RFC9666, RFC9688, RFC9689, RFC9707, RFC9709, RFC9711, RFC9715, RFC9727, RFC9730, RFC9732, RFC9733, RFC9743, RFC9761, RFC9762, RFC9781, RFC9783, RFC9802, RFC9819, RFC9820, RFC9829, RFC9832, RFC9835, RFC9858, RFC9871, RFC9874, RFC9879, RFC9910, RFC9922, RFC9932, RFC9941, RFC9942, RFC9946, RFC9953, RFC9957, RFC9962, RFC9963, RFC9966, RFC9968, RFC9969, RFC9985, RFC9998, RFC9999, RFC10002, RFC10004, RFC10006, RFC10079

## Decision

- 2026-12-21 **applied** by Jay Daley (about): 159 RFCs
- 2026-12-21 **applied** by Jay Daley (mentions, wrong-meaning): 172 RFCs
- 2026-12-21 **applied** by Jay Daley (uses): 174 RFCs; uses recorded for 573
