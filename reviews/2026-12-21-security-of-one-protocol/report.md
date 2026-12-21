# Review 2026-12-21-security-of-one-protocol: Documents about the security of one protocol that are not listed under security

Opened 2026-12-21 by Jay Daley. Run 2026-12-21 with claude-sonnet-5-5 (medium effort), one fresh context per RFC; instructions 3f0c157336f2, prompt c376df3205ad; index of 9871 RFCs; reported cost $42.07.

**Status: applied.** 480 RFCs reviewed: 203 with proposed changes, 277 kept.

## Feedback

> An adversarial review of PR #49 (18 Dec 2026) found that many documents about the security of one
> protocol reach no security topic: RFC 8915 (Network Time Security) carries only NTP, RFC 5925
> (TCP-AO) only TCP, RFC 9172 (BPSec) only DTN, RFC 7166 (the OSPFv3 authentication trailer) only
> OSPFv3. In each the tagger considered "security" and rejected it as covered by, or less specific
> than, the protocol's own tag, when that tag places the document under no security topic. A review
> of those rejections (21 Dec 2026) traced most of them to the description of "security", which
> read "Security in general: threat models, guidance and handbooks not specific to one mechanism".
> Jay Daley ruled on 21 Dec 2026: "not specific to one mechanism" is clearly wrong and is removed.
> A document about the security of one protocol belongs under security.

## Instructions

> The question: is this document about security, so that a reader browsing the security subject
> would expect to find it there and be glad they did? Being about the security of one protocol or
> mechanism counts in full. The tag of the protocol being secured (NTP, TCP, SNMP, OSPFv3) says
> nothing about security by itself, so "the protocol's tag is more specific" is not a reason to
> leave security off.
> 
> The document is about security when its main subject, or a substantial part of its main body, is:
>   - a security mechanism, extension or option for a protocol: authentication, integrity or
>     confidentiality added to it (a TCP authentication option, an authentication trailer for a
>     routing protocol, an encryption option for Telnet, a security model for SNMP, a security
>     protocol for bundles);
>   - a threat model, threat analysis, vulnerability or attack analysis, or security requirements,
>     for a protocol or an architecture;
>   - a defence against an attack on a protocol (hardening sequence numbers, mitigating spoofed
>     segments, amplification or flooding), or guidance on operating it securely.
> 
> It is not about security when:
>   - security appears only in its Security Considerations section, however long;
>   - it only uses a security protocol as designed (runs over TLS, authenticates with SASL or
>     HTTP authentication, signs with an algorithm another document chose) without defining
>     anything about that security;
>   - it specifies a whole protocol of which security is one ordinary part among many, and no
>     substantial part of the body is given to a security mechanism of its own;
>   - the word is part of a name, or the title's security term is not what the body is about.
> When in doubt, keep the tags as they are.
> 
> If the document is about security and no tag it carries already places it under security, add
> one tag: "security", or in its place the one narrower topic beneath security that names its
> subject exactly ("authentication", "authorization", "privacy", "DDoS", "intrusion detection",
> "incident response"), read without any restriction to documents that span several protocols.
> If more than one narrower topic fits equally, add "security". Give it the role the document
> warrants: primary when the document exists to secure or analyse the security of the protocol,
> secondary when a substantial part does. Do not add a tag the document already carries, and do
> not add a technology tag.
> 
> Remove nothing, and change no other tag, even one you would have chosen differently.

## Scope

rfcs: RFC98, RFC129, RFC167, RFC180, RFC290, RFC350, RFC426, RFC431, RFC487, RFC491, RFC504, RFC505, RFC518, RFC521, RFC532, RFC555, RFC666, RFC697, RFC706, RFC789, RFC1017, RFC1028, RFC1057, RFC1067, RFC1077, RFC1102, RFC1157, RFC1172, RFC1194, RFC1196, RFC1204, RFC1246, RFC1258, RFC1259, RFC1262, RFC1282, RFC1339, RFC1351, RFC1352, RFC1353, RFC1388, RFC1445, RFC1447, RFC1460, RFC1472, RFC1503, RFC1529, RFC1535, RFC1548, RFC1661, RFC1677, RFC1717, RFC1723, RFC1725, RFC1746, RFC1758, RFC1813, RFC1831, RFC1855, RFC1856, RFC1862, RFC1909, RFC1910, RFC1915, RFC1943, RFC1958, RFC1968, RFC2057, RFC2069, RFC2086, RFC2124, RFC2148, RFC2187, RFC2217, RFC2218, RFC2227, RFC2229, RFC2244, RFC2255, RFC2261, RFC2262, RFC2263, RFC2271, RFC2276, RFC2329, RFC2360, RFC2364, RFC2378, RFC2447, RFC2453, RFC2480, RFC2485, RFC2520, RFC2570, RFC2571, RFC2572, RFC2573, RFC2574, RFC2576, RFC2577, RFC2592, RFC2617, RFC2643, RFC2645, RFC2649, RFC2703, RFC2706, RFC2729, RFC2749, RFC2755, RFC2779, RFC2946, RFC2950, RFC2971, RFC2980, RFC3004, RFC3012, RFC3046, RFC3059, RFC3062, RFC3083, RFC3097, RFC3098, RFC3154, RFC3165, RFC3203, RFC3206, RFC3207, RFC3238, RFC3254, RFC3271, RFC3310, RFC3313, RFC3324, RFC3329, RFC3335, RFC3341, RFC3377, RFC3380, RFC3411, RFC3412, RFC3413, RFC3465, RFC3487, RFC3520, RFC3530, RFC3538, RFC3584, RFC3594, RFC3617, RFC3651, RFC3652, RFC3689, RFC3724, RFC3726, RFC3750, RFC3792, RFC3825, RFC3829, RFC3835, RFC3837, RFC3856, RFC3869, RFC3888, RFC3891, RFC3892, RFC3893, RFC3911, RFC3914, RFC3917, RFC3930, RFC3964, RFC4030, RFC4074, RFC4079, RFC4081, RFC4083, RFC4119, RFC4130, RFC4131, RFC4154, RFC4161, RFC4169, RFC4225, RFC4244, RFC4248, RFC4261, RFC4283, RFC4285, RFC4314, RFC4320, RFC4376, RFC4417, RFC4449, RFC4497, RFC4532, RFC4581, RFC4651, RFC4690, RFC4721, RFC4742, RFC4776, RFC4777, RFC4831, RFC4843, RFC4857, RFC4866, RFC4889, RFC4895, RFC4898, RFC4902, RFC4916, RFC4969, RFC4991, RFC5010, RFC5025, RFC5027, RFC5039, RFC5042, RFC5050, RFC5062, RFC5079, RFC5164, RFC5206, RFC5343, RFC5344, RFC5345, RFC5360, RFC5361, RFC5363, RFC5373, RFC5379, RFC5390, RFC5397, RFC5413, RFC5418, RFC5419, RFC5425, RFC5458, RFC5470, RFC5482, RFC5502, RFC5505, RFC5517, RFC5520, RFC5539, RFC5591, RFC5592, RFC5618, RFC5619, RFC5627, RFC5632, RFC5667, RFC5693, RFC5713, RFC5722, RFC5808, RFC5848, RFC5853, RFC5870, RFC5876, RFC5880, RFC5902, RFC5925, RFC5927, RFC5951, RFC5953, RFC5961, RFC5962, RFC5982, RFC5991, RFC6013, RFC6026, RFC6029, RFC6050, RFC6056, RFC6065, RFC6093, RFC6169, RFC6175, RFC6181, RFC6191, RFC6222, RFC6233, RFC6242, RFC6257, RFC6258, RFC6259, RFC6260, RFC6261, RFC6305, RFC6341, RFC6353, RFC6357, RFC6397, RFC6404, RFC6429, RFC6442, RFC6444, RFC6528, RFC6567, RFC6574, RFC6583, RFC6618, RFC6622, RFC6644, RFC6704, RFC6708, RFC6720, RFC6730, RFC6748, RFC6753, RFC6834, RFC6903, RFC6946, RFC6953, RFC6978, RFC6983, RFC7015, RFC7016, RFC7022, RFC7043, RFC7044, RFC7090, RFC7094, RFC7105, RFC7131, RFC7166, RFC7182, RFC7199, RFC7220, RFC7235, RFC7236, RFC7254, RFC7255, RFC7283, RFC7293, RFC7325, RFC7339, RFC7343, RFC7376, RFC7378, RFC7384, RFC7397, RFC7406, RFC7407, RFC7413, RFC7421, RFC7430, RFC7452, RFC7459, RFC7486, RFC7536, RFC7544, RFC7589, RFC7615, RFC7616, RFC7617, RFC7620, RFC7652, RFC7704, RFC7739, RFC7744, RFC7766, RFC7776, RFC7804, RFC7822, RFC7852, RFC7858, RFC7871, RFC7873, RFC7937, RFC7943, RFC7989, RFC8000, RFC8030, RFC8046, RFC8053, RFC8061, RFC8076, RFC8116, RFC8241, RFC8265, RFC8273, RFC8275, RFC8292, RFC8315, RFC8322, RFC8324, RFC8411, RFC8434, RFC8437, RFC8455, RFC8456, RFC8464, RFC8465, RFC8467, RFC8482, RFC8495, RFC8497, RFC8498, RFC8517, RFC8539, RFC8547, RFC8558, RFC8572, RFC8600, RFC8602, RFC8605, RFC8618, RFC8674, RFC8747, RFC8767, RFC8768, RFC8793, RFC8805, RFC8807, RFC8817, RFC8833, RFC8841, RFC8890, RFC8915, RFC8932, RFC8942, RFC8945, RFC8948, RFC8955, RFC8959, RFC8979, RFC8990, RFC8991, RFC8995, RFC9000, RFC9003, RFC9039, RFC9076, RFC9109, RFC9117, RFC9145, RFC9154, RFC9156, RFC9171, RFC9172, RFC9175, RFC9177, RFC9202, RFC9217, RFC9235, RFC9303, RFC9312, RFC9322, RFC9327, RFC9340, RFC9353, RFC9365, RFC9389, RFC9430, RFC9431, RFC9458, RFC9518, RFC9523, RFC9536, RFC9537, RFC9539, RFC9556, RFC9575, RFC9607, RFC9663, RFC9669, RFC9670, RFC9672, RFC9686, RFC9729, RFC9770, RFC9775, RFC9931, RFC9969, RFC9978, RFC9985, RFC10040

## Proposed changes

### RFC487 (1973) Free file transfer

Before: FTP  
After: FTP, security

RFC 487's whole proposal is an access-control and authentication change to FTP. A server would let unauthenticated users fetch files marked accessible to everyone, and would use append-only stores so no file-creation privilege is granted. The body works through the access levels (user, group, everyone) and the accounting consequences, so it is about the security of FTP. The FTP tag places it under no security topic. Authentication and authorization fit equally well, so I chose "security".

- add **security** (secondary): The document defines an unauthenticated access class for FTP and an append-only store mechanism to withhold file-creation privileges. That is an authentication and access-control change. Authentication and authorization fit equally, so the general tag is used. Quote (Body (proposal)): "If the file is listed as accessible to anyone, then the transfer should be allowed to proceed."

### RFC521 (1973) Restricted use of IMP DDT

Before: ARPANET  
After: ARPANET, security

RFC 521 was prompted by workshop concern over "network security" and describes an access-control mechanism (sense switch 4 or a BBN-only override flag) that protects IMP DDT from tampering and "hackers". Its main subject is securing a mechanism, and the ARPANET tag places it under no security topic.

- add **security** (primary): The document exists to restrict DDT access in response to security concerns. It describes the protective mechanism and its limits against a determined attack, so it is about the security of an ARPANET mechanism. Quote (Body, first paragraph): "uncontrolled use of IMP DDT made access control mechanisms quite vulnerable to interception or tampering"

### RFC706 (1975) On the junk mail problem

Before: ARPANET  
After: ARPANET, security

The whole note proposes a Host/IMP mechanism for refusing messages from a named source. Its stated purpose is to counter denial of service from malfunctioning Hosts, which is a defence against flooding. The ARPANET tag places it under no security topic.

- add **security** (primary): The document exists to defend a Host against denial of service by letting it tell its IMP to refuse messages from a misbehaving source. No narrower security topic fits exactly, since the problem is not distributed and the document is not about attack mitigation signalling. Quote (body (first paragraph)): "This would constitute a denial of service to the normal users of this Host."

### RFC1028 (1987) Simple Gateway Monitoring Protocol

Before: network management, EGP  
After: network management, EGP, authentication

RFC 1028 defines a layered authentication protocol (Section 4, the session-layer "Authentication Protocol") as one of the two protocols that make up SGMP. It also defines an Authentication Failure trap and an access-control model. That is a substantial part of the core protocol definition, not just a Security Considerations section, and no carried tag places it under security.

- add **authentication** (secondary): The document defines an authentication layer (the authentication function, message interpretation and representation functions, and the Data Request message) beneath the monitoring protocol. It also defines an Authentication Failure trap. This is a substantial part of the body, so it is secondary rather than primary. Quote (4. The Authentication Protocol): "The authentication protocol is a session-layer protocol by which messages specified by a protocol user are selectively delivered to other protocol users."

### RFC1057 (1988) RPC: Remote Procedure Call Protocol specification: Version 2

Before: ONC RPC  
After: ONC RPC, authentication

Section 9 of RFC 1057 defines RPC authentication flavors (AUTH_UNIX and AUTH_DES). AUTH_DES is a full mechanism with netnames, encrypted timestamp verifiers, nicknames and Diffie-Hellman key exchange, and it takes roughly a quarter of the body. The document is mainly the RPC message protocol, so authentication is a substantial secondary part. The only tag it carries, ONC RPC, places it under no security topic.

- add **authentication** (secondary): Section 9 defines the RPC authentication flavors, including a DES scheme with encrypted timestamp verifiers and Diffie-Hellman conversation keys. That is an authentication mechanism for the protocol and a substantial part of the body. Quote (9.3 DES Authentication): "DES authentication attempts to address these problems."

### RFC1172 (1990) Point-to-Point Protocol (PPP) initial configuration options

Before: PPP  
After: PPP, authentication

RFC 1172 gives a whole section (4) to the Password Authentication Protocol, a security mechanism for PPP. It also gives section 2.3 to the Authentication-Type option, which negotiates that authentication. The rest of the document is ordinary PPP options, so security is a substantial part but not the main subject. The PPP tag places the document under no security topic.

- add **authentication** (secondary): Section 4 specifies PAP packets and procedures for authenticating a PPP peer, and section 2.3 defines the option that negotiates authentication. Authentication is the narrowest security topic that names this subject exactly. Quote (1. Introduction): "defines a simple Password Authentication Protocol"

### RFC1194 (1990) Finger User Information Protocol

Before: Finger  
After: Finger, security

RFC 1194 gives a whole numbered section (3) to Finger security. It covers implementation hardening, refusing forwarded queries, limiting disclosed information, audit trails and client filtering of control characters. That is guidance on operating Finger securely and defending against attack, and it goes well beyond the Security Considerations pointer. The Finger tag alone places it under no security topic.

- add **security** (secondary): Section 3 (implementation, RUIP and client security) is a substantial part of the body. It contains security recommendations for hardening and operating Finger. The main subject is still the protocol itself, so the role is secondary. Quote (3.1 Implementation security): "Finger is one of the avenues for direct penetration, as the Morris worm pointed out quite vividly."

### RFC1196 (1990) Finger User Information Protocol

Before: Finger  
After: Finger, security

RFC 1196 gives a full body section (Section 3, with Implementation, RUIP and Client security subsections) to securing Finger. It covers penetration risk, refusing forwarded queries, limiting disclosure, and filtering escape codes. This is guidance on operating the protocol securely, not only a Security Considerations section. The Finger tag places it under no security topic.

- add **security** (secondary): Section 3 is a substantial part of the body. It recommends defences against attack on Finger and gives guidance on running it securely. The protocol definition is still the primary subject, so the role is secondary. Quote (1.1 Intent): "Therefore, this memo makes a number of important security comments and recommendations."

### RFC1204 (1991) Message Posting Protocol (MPP)

Before: email  
After: email, authentication

RFC 1204 is a mail submission protocol, but it exists to authenticate the sender. The Introduction gives preventing mail forgery as the reason for the protocol. USER and PASS are two of its five commands, and section 3.1 covers running the server securely. The email tag places it under no security topic.

- add **authentication** (secondary): The protocol's purpose is to authenticate PC users with USER/PASS before mail is submitted, and section 3.1 covers the server's secure operation. Authentication is a substantial part of the body but not all of it, so the role is secondary. Quote (1. INTRODUCTION): "authenticating message sender's identity is important in preventing mail forgery"

### RFC1258 (1991) BSD Rlogin

Before: rlogin  
After: rlogin, security

Beyond specifying rlogin, the body has a separate "A Cautionary Tale" section, about a fifth of the text. It analyses attacks on trusted-host password bypass (host masquerading, a compromised host exposing all the others) and advises how to operate rlogin safely. That is more than a Security Considerations pointer, and the rlogin tag places the document under no security topic.

- add **security** (secondary): A substantial body section analyses the attack exposure of rlogin's trusted-host password bypass and gives guidance on using it safely. Security is not the document's main subject, so the role is secondary. Quote (A Cautionary Tale): "this represents a weakening of security that has been successfully exploited in previous attacks on the internet"

### RFC1282 (1991) BSD Rlogin

Before: rlogin  
After: rlogin, security

RFC 1282 mainly specifies the rlogin protocol. Its "A Cautionary Tale" section is also a substantial part of the body, about a fifth of the text. That section analyses the attacks that trusted-host password bypass allows, including host masquerading and writable trust files, and gives guidance on using it safely. The rlogin tag does not place the document under security.

- add **security** (secondary): The section analyses attacks on rlogin's trusted-host password bypass, covering masquerading and compromise of one host exposing all. It also advises how to operate the protocol more safely. This is a substantial part of the body, not just the Security Considerations section. Quote (A Cautionary Tale): "this represents a weakening of security that has been successfully exploited in previous attacks on the internet"

### RFC1339 (1992) Remote Mail Checking Protocol

Before: email  
After: email, authentication

RFC 1339 has a dedicated "Authenticated Protocol" section defining an authentication exchange (cleartext password, a server-side authenticated address/port/maildrop triple). Its Security Considerations also discuss privacy. This is an authentication option for the protocol, a substantial part of the body, and the carried email tag places it under no security topic.

- add **authentication** (secondary): The document defines an optional authentication mechanism, with a negotiated mask and cleartext password and a server-side authenticated triple. This is a substantial part of the body, but the document is mainly a mail-checking protocol, so the role is secondary. Quote (Authenticated Protocol): "Each bit in the mask represents a type of authentication that the server accepts."

### RFC1351 (1992) SNMP Administrative Model

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 1351 defines the SNMP party-based administrative model, whose stated purpose is authentication and integrity, privacy and access control for SNMP. Its body is largely given to authentication and privacy protocols per party and to an access control policy. The SNMP and MIB tags place it under no security topic.

- add **security** (primary): The document exists to define the administrative model for secure SNMP: per-party authentication and privacy protocols, authenticated and private communications, and access control policy. Several narrower topics (authentication, privacy, authorization) fit equally, so the general tag is used. Quote (1. Abstract): "This model provides a unified conceptual basis for administering SNMP protocol entities to support authentication and integrity, privacy, access control"

### RFC1352 (1992) SNMP Security Protocols

Before: SNMP  
After: SNMP, security

RFC 1352 defines SNMP security protocols (Digest Authentication, Symmetric Privacy), with threat analysis and goals. The SNMP tag does not place it under security, so a security-topic tag is needed. Authentication and privacy both fit, so the general tag applies.

- add **security** (primary): The whole document specifies authentication, integrity and confidentiality protocols for SNMP, with a threat analysis. Authentication and privacy fit equally, so the general security tag is used. Quote (1. Abstract): "this memo defines protocols to support the following three security services"

### RFC1353 (1992) Definitions of Managed Objects for Administration of SNMP Parties

Before: MIB, SNMP  
After: MIB, SNMP, security

RFC 1353 is the MIB for administering SNMP parties under the SNMP security framework. Its tables hold authentication and privacy protocols, secret keys, access control and MIB views, so a substantial part of its body is a security mechanism for SNMP. Neither MIB nor SNMP places it under a security topic.

- add **security** (secondary): The MIB defines the party authentication and privacy protocols, secret keys, access privileges and views of the SNMP security framework. A substantial part of the document is therefore SNMP security. Its main form is a MIB module, so the role is secondary. Quote (3.1. Structure): "the SNMP Party Secrets database contains secret information, for which security demands that access to it be limited to parties which use both authentication and privacy"

### RFC1388 (1993) RIP Version 2 Carrying Additional Information

Before: RIP  
After: RIP, authentication

RFC 1388's abstract says the extension is meant "to add a measure of security". Section 3.1 defines a packet authentication entry with a simple-password type, and section 4.2 covers how it interacts with RIP-1. That is a substantial authentication mechanism added to RIP, though it is one of several extensions. The RIP tag places the document under no security topic.

- add **authentication** (secondary): The document defines an authentication entry format and a simple-password authentication type for RIP-2, and discusses its compatibility with RIP-1. This is a substantial security mechanism, but only one of several extensions the document defines, so the role is secondary. Quote (3.1 Authentication): "the authentication scheme for RIP version 2 will use the space of an entire RIP entry"

### RFC1445 (1993) Administrative Model for version 2 of the Simple Network Management Protocol (SNMPv2)

Before: SNMP  
After: SNMP, security

A large part of RFC 1445 defines SNMPv2's security machinery. Each party has an authentication protocol and a privacy protocol, and the RFC defines authenticated and private management communications and an access control policy. Section 3 gives procedures for authenticating and decrypting messages, and Section 4 gives secure and public-key configurations. The SNMP tag places the document under no security topic, so security is added.

- add **security** (secondary): The administrative model defines SNMPv2 authentication, privacy and access control for parties, a substantial part of the body. Authentication and authorization fit equally, so the general security tag is used. The model also covers non-security matters such as MIB views and proxies, so the role is secondary. Quote (1. Introduction): "Operations of the protocol are carried out under an administrative framework which defines both authentication and authorization policies."

### RFC1447 (1993) Party MIB for version 2 of the Simple Network Management Protocol (SNMPv2)

Before: MIB, SNMP  
After: MIB, SNMP, security

A large part of RFC 1447's body defines the security configuration of SNMPv2: party authentication and privacy protocols, private keys and clocks, and the access control (ACL) and MIB view tables. The Security Considerations section says nothing, but the objects themselves carry the security content. Neither MIB nor SNMP places the document under a security topic.

- add **security** (secondary): The Party MIB defines the objects that configure SNMPv2 authentication and privacy protocols, keys, and access control policy. Authentication, privacy and authorization all apply, so the general security tag fits best. It is secondary because the document is also a general MIB module. Quote (3.4 The SNMPv2 Party Database Group): "The authentication protocol by which all messages generated by the party are authenticated as to origin and integrity."

### RFC1472 (1993) The Definitions of Managed Objects for the Security Protocols of the Point-to-Point Protocol

Before: MIB, PPP  
After: MIB, PPP, authentication

RFC 1472 defines PPP-SEC-MIB, whose whole subject is managed objects for configuring PPP authentication protocols (PAP, CHAP), their preference order and ID/secret pairs. That is a security mechanism for one protocol. Neither MIB nor PPP places it under security.

- add **authentication** (primary): The MIB exists to configure PPP authentication protocols (PAP, CHAP) and the identity/secret pairs used to authenticate peers. Authentication is the one narrower security topic that names its subject exactly. Quote (3.3. MIB Groups): "The PPP Security Group contains all configuration and control variables that apply to PPP security."

### RFC1503 (1993) Algorithms for Automating Administration in SNMPv2 Managers

Before: SNMP  
After: SNMP, security

Section 5 (5.1–5.4, about a third of the body) specifies how an SNMPv2 manager automatically maintains authentication clock synchronization and secret updates for authenticated communication. Sections 4.2 and the party/ACL material also select by authentication and privacy requirements. This is security for one protocol, and the SNMP tag places it under no security topic.

- add **security** (secondary): A substantial part of the body defines algorithms for maintaining the authentication clock and secrets of SNMPv2 parties. Authentication, access control and key update all appear, so no single narrower topic fits better than security. Quote (5. Determining and Using Maintenance Knowledge): "clock synchronization and secret update"

### RFC1535 (1993) A Security Problem and Proposed Correction With Widely Deployed DNS Software

Before: DNS  
After: DNS, security

The RFC's title and abstract say it describes a security flaw in DNS resolvers' search-list heuristic, with a spoofing example (edu.com) and a proposed defence. That is an attack analysis and a defence for one protocol, and the only tag it carries, DNS, places it under no security topic.

- add **security** (primary): The document analyses a spoofing vulnerability in DNS resolver search lists and recommends a fix. It exists to describe and correct a security problem. No narrower security topic fits it exactly, so the tag is security. Quote (Security Issue): "specific hostnames registered in this private subdomain, or any similarly named subdomain may be used to spoof a host."

### RFC1677 (1994) Tactical Radio Frequency Communication Requirements for IPng

Before: IPng, QoS, multicast, IP mobility  
After: IPng, QoS, multicast, IP mobility, security

RFC 1677 is a requirements input for IPng. It gives a whole section to network-layer security requirements: authentication, confidentiality, denial of service, traffic analysis and key management. The executive summary lists security first among the critical requirements. That is a substantial part of the body, though not the whole document, and no carried tag places it under security.

- add **security** (secondary): The Security section sets out what security IPng must provide for tactical RF networks: network-layer authentication, confidentiality, resistance to denial of service and traffic analysis, and key management. This is a substantial security-requirements part of the document, but it is one requirement among several, so the role is secondary. Quote (Security): "information security, including confidentiality and authenticity of data, is of paramount importance"

### RFC1723 (1994) RIP Version 2 - Carrying Additional Information

Before: RIP  
After: RIP, authentication

RFC 1723's abstract gives two purposes: more information in RIP messages "and to add a measure of security". The body has its own authentication mechanism (Section 3.1, simple-password entry with AFI 0xFFFF) and processing rules for it (Section 4.2). The rest of the document covers other RIP-2 extensions, so authentication is a substantial part and the document is not mainly about it.

- add **authentication** (secondary): The document defines an authentication mechanism for RIP-2 messages (Sections 3.1 and 4.2) and says it was added to improve security. That is a substantial part of the body, and RIP alone places the document under no security topic. Quote (3.1 Authentication): "the authentication scheme for RIP version 2 will use the space of an entire RIP entry"

### RFC1909 (1996) An Administrative Infrastructure for SNMPv2

Before: SNMP  
After: SNMP, security

RFC 1909 defines the SNMPv2 administrative framework, and a large part of its body is access control: MIB views, access control policy, authentication and privacy levels, and security models (sections 2.2-2.5, 3.9). The SNMP tag places it under no security topic. The Security Considerations section is empty, but the body itself is substantial.

- add **security** (secondary): Much of the framework is security machinery: MIB views, access control policy, authentication and privacy levels, and security models. Authorization, authentication and privacy all apply about equally, so the general "security" tag is used. Contexts, proxy and Inform-Request material is not security, so the role is secondary. Quote (1. Introduction): "Operations of the protocol are carried out under an administrative framework which defines authentication, authorization, access control, and privacy policies."

### RFC1910 (1996) User-based Security Model for SNMPv2

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 1910 defines the User-based Security Model for SNMPv2. It covers a threat analysis, goals, digest authentication, DES privacy and replay protection, which is a security mechanism for one protocol. Its tags SNMP and MIB place it under network management, not under any security topic.

- add **security** (primary): The document exists to define a security model for SNMPv2. It has a threats section, authentication, privacy and replay protection. No narrower topic names this exactly, since it covers authentication, privacy and replay defence together. Quote (1. Introduction): "it is the purpose of this document, User-based Security Model for SNMPv2, to define the first, and, as of this writing, only, security model"

### RFC1968 (1996) The PPP Encryption Control Protocol (ECP)

Before: PPP  
After: PPP, security

RFC 1968 defines how to negotiate and enable data encryption on PPP links, so it is a confidentiality mechanism for PPP. The current PPP tag places it under no security topic, so security should be added.

- add **security** (primary): The whole document specifies a confidentiality mechanism for PPP: negotiating encryption algorithms and encapsulating encrypted datagrams. No narrower security topic fits it exactly, so the general tag is used. Quote (Abstract): "This document defines a method for negotiating data encryption over PPP links."

### RFC2069 (1997) An Extension to HTTP : Digest Access Authentication

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 2069 specifies Digest Access Authentication, a challenge-response mechanism to replace Basic's cleartext passwords, and a large part of the body analyses replay, man-in-the-middle and spoofing attacks. The HTTP authentication tag sits under web > HTTP and so places the document under no security topic.

- add **authentication** (primary): The whole document defines an authentication mechanism for HTTP and analyses its security. Authentication is the narrower security topic that names its subject exactly. Quote (Abstract): "This document provides specification for such a scheme, referred to as "Digest Access Authentication"."

### RFC2086 (1997) IMAP4 ACL extension

Before: IMAP  
After: IMAP, authorization

RFC 2086 is a 1997 IMAP4 extension whose whole body defines access control lists: rights, identifiers, and the SETACL, GETACL, LISTRIGHTS and MYRIGHTS commands. That is an access-control (authorization) mechanism for one protocol. The IMAP tag places it under messaging > email, not under any security topic.

- add **authorization** (primary): The document exists to define access control for IMAP mailboxes: who may look up, read, write, insert or administer a mailbox. That is authorization, and it is the single narrower security topic that fits. Quote (1. Abstract): "permits access control lists to be manipulated through the IMAP protocol"

### RFC2261 (1998) An Architecture for Describing SNMP Management Frameworks

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 2261 is the SNMPv3 architecture, and a substantial part of it is security. It has a threat analysis (Section 1.4), a Security Subsystem with security models and levels, and Appendix A security model design requirements. Its stated goals include secure SET support. Neither SNMP nor MIB places it under security, so it needs a security tag.

- add **security** (secondary): The document sets out a threat model for SNMP (modification, masquerade, message stream modification, disclosure). It also defines the Security Subsystem, securityLevel and security model design requirements. This is a substantial part of the body, though the main subject is the architecture as a whole. Quote (1.4 Security Requirements of this Architecture): "The principal threats against which any Security Model used within this architecture SHOULD provide protection are:"

### RFC2271 (1998) An Architecture for Describing SNMP Management Frameworks

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 2271 is mainly the SNMPv3 architecture, but a substantial part of its body is security. Section 1.4 sets out the threats a Security Model must counter, Section 3.1.1.4 defines the Security Subsystem and securityLevel, and Appendix A.1 gives Security Model design requirements. Neither SNMP nor MIB places it under security.

- add **security** (secondary): The document gives a threat model (modification, masquerade, message stream modification, disclosure) and security requirements for SNMP. It also defines the Security Subsystem and Appendix A.1 design requirements for Security Models. That is a substantial part of the body, though not the whole document. Quote (1.4 Security Requirements of this Architecture): "The principal threats against which any Security Model used within this architecture SHOULD provide protection are:"

### RFC2276 (1998) Architectural Principles of Uniform Resource Name Resolution

Before: URN  
After: URN, security

Security and privacy is one of the three guideline principles named in the abstract. Section 3.3 (about pages 14-18) enumerates threats and sets out security guidelines for URN resolver discovery: access control on hints, server authenticity and server distribution against denial of service. That is a substantial part of the body, and the URN tag places the document under no security topic.

- add **security** (secondary): Section 3.3 gives a threat analysis and security guidelines (access control on hints, server authenticity, server distribution against denial of service) for resolver discovery services. It covers several security topics, so the general tag fits, and it is a substantial part rather than the whole document. Quote (3.3 Security and Privacy): "Voydock and Kent [5] provide a useful catalog of potential threats."

### RFC2329 (1998) OSPF Standardization Report

Before: OSPF  
After: OSPF, security

RFC 2329 gives a whole section (4, "Protocol Security") and one of its two major post-Draft Standard features (2.2, Cryptographic Authentication) to OSPF's authentication mechanisms and their strengths and limits. That is a substantial part of the body, not just Security Considerations. The OSPF tag places it under no security topic.

- add **security** (secondary): Section 4 assesses OSPF's authentication types: what Cryptographic authentication protects against, and that there is no confidentiality, traffic-analysis protection or key management. Section 2.2 covers the cryptographic authentication feature. Both cover more than authentication alone, so the general tag fits best. It is secondary because the report is mainly a standardization report. Quote (4. Protocol Security): "OSPF supports multiple types of authentication"

### RFC2447 (1998) iCalendar Message-Based Interoperability Protocol (iMIP)

Before: iCalendar, email, MIME  
After: iCalendar, email, MIME, security

RFC 2447 has its own Section 2.2 "Security", with Authorization, Authentication and Confidentiality subsections, in the body of the binding. Section 3 requires signing and encrypting of text/calendar parts to counter Organizer and Attendee spoofing. That is a substantial part of the document, and none of the current tags places it under security.

- add **security** (secondary): The binding defines how iMIP messages are authorized, authenticated and kept confidential, and Section 3 makes signing and encryption mandatory against spoofing threats. Authorization, authentication and confidentiality all apply, so the general tag fits better than a narrower one. This is a substantial part of the document, not its whole purpose, so the role is secondary. Quote (2.2 Security): "Authentication and confidentiality can be achieved using [RFC-1847] that specifies the Security Multiparts for MIME."

### RFC2480 (1999) Gateways and MIME Security Multiparts

Before: MIME, email  
After: MIME, email, security

RFC 2480 sets requirements for gateways so that security multiparts (integrity and confidentiality for MIME) are not broken. Its problem statement covers security exposures, end-to-end security and key distribution. Neither MIME nor email places it under a security topic.

- add **security** (primary): The whole document concerns keeping MIME integrity and confidentiality services (multipart/signed, multipart/encrypted) intact across gateways. This is the security of one mechanism and its deployment, so it belongs under security. Quote (1. Abstract): "A set of requirements for gateway behavior are defined which provide facilities necessary to properly accomodate the transfer of security multiparts through gateways."

### RFC2520 (1999) NHRP with Mobile NHCs

Before: NHRP  
After: NHRP, authentication

RFC 2520's whole purpose is an end-to-end authentication extension for NHRP registration requests (keyed-hash HMAC-MD5, SPI-based keying). That is a security mechanism for one protocol, and the NHRP tag (under link layer > ATM) places it under no security topic. The narrower topic "authentication" names its subject exactly.

- add **authentication** (primary): The document defines the NHRP Mobile NHC Authentication Extension, which gives end-to-end keyed-hash authentication of registration requests. Authentication is the narrower security topic that fits exactly. Quote (Abstract): "This document describes an authentication extension for NHRP which has such end to end only semantics."

### RFC2570 (1999) Introduction to Version 3 of the Internet-standard Network Management Framework

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 2570 is a roadmap to SNMPv3, and the document says SNMPv3's defining purpose is security: the Working Group's "single, most critical need" was security and administration. Substantial sections (3.4, 6.4, 7.8 on USM threats and mechanisms, 7.9 on VACM) summarise authentication, privacy and access control for SNMP. Neither current tag (SNMP, MIB) places it under security.

- add **security** (secondary): A substantial part of the roadmap covers SNMPv3 security: the USM threats and defences (authentication, privacy) and VACM access control. Several narrower topics fit equally (authentication, authorization, privacy), so the general tag is used. It is secondary because the document also covers SMI, MIBs and coexistence. Quote (5 The SNMPv3 Working Group): "The single, most critical need in the next generation is a definition of security and administration"

### RFC2571 (1999) An Architecture for Describing SNMP Management Frameworks

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 2571 is mainly a modular SNMP architecture, but a substantial part of the body is security. Section 1.4 sets out security requirements and a threat model, Section 3.1.1.4 defines the Security Subsystem and Security Models, and Appendix A.1 gives Security Model design requirements. No carried tag (SNMP, MIB) places it under security.

- add **security** (secondary): The document has a threat model and security requirements for the SNMP architecture. It also defines the Security Subsystem, securityLevel, and Appendix A.1 requirements for Security Models. Several narrower topics (authentication, privacy, authorization) fit equally, so the general tag is used. The role is secondary because the main subject is the overall architecture. Quote (1.4 Security Requirements of this Architecture): "The principal threats against which any Security Model used within this architecture SHOULD provide protection are:"

### RFC2574 (1999) User-based Security Model (USM) for version 3 of the Simple Network Management Protocol (SNMPv3)

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 2574 specifies the User-based Security Model for SNMPv3. It covers authentication, timeliness/replay protection and privacy, and includes a threat analysis (Section 1.1) and key management. The SNMP and MIB tags place it under no security topic, so a security tag is needed.

- add **security** (primary): The whole document is a security model for SNMP: threats, goals, authentication and privacy protocols, replay protection and key change. It exists to secure SNMP, so it is primary under security. Quote (Abstract): "It defines the Elements of Procedure for providing SNMP message level security."

### RFC2576 (2000) Coexistence between Version 1, Version 2, and Version 3 of the Internet-standard Network Management Framework

Before: SNMP, MIB  
After: SNMP, MIB, security

Section 5 and the SNMP-COMMUNITY-MIB define the SNMPv1 and SNMPv2c Community-Based Security Models. These map community strings to securityName for VACM access control and add source-address checks. That is a security model for SNMP and a substantial part of the body, though not the main subject. The SNMP and MIB tags place the RFC under no security topic.

- add **security** (secondary): The document defines the SNMPv1 and SNMPv2c community-based security models. It also defines the SNMP-COMMUNITY-MIB, which maps communities to securityName and validates source addresses. This is a substantial security part, but coexistence remains the main subject, so the role is secondary. Quote (5. Message Processing Models and Security Models): "The SNMPv1 Community-Based Security Model"

### RFC2577 (1999) FTP Security Considerations

Before: FTP  
After: FTP, security

RFC 2577 is entirely an analysis of FTP security: the bounce attack, brute-force password guessing, username probing and port stealing, with defences for each. It carries only FTP, which places it under no security topic. It spans several security subjects, so the general "security" tag fits.

- add **security** (primary): The whole document is an attack analysis of FTP with recommendations for hardening servers. Several narrower topics (authentication, privacy, DDoS) fit equally, so the general tag is used. Quote (Abstract): "contains a number of mechanisms that can be used to compromise network security"

### RFC2617 (1999) HTTP Authentication: Basic and Digest Access Authentication

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 2617 defines authentication mechanisms for HTTP (the Basic and Digest schemes) and has a long body analysing their weaknesses (replay, MITM, dictionary and chosen-plaintext attacks). The HTTP authentication tag sits under web > HTTP, so the document currently reaches no security topic. The narrower topic "authentication" names its subject exactly.

- add **authentication** (primary): The document exists to specify challenge-response authentication of users to HTTP servers and proxies, and it analyses the security of those schemes in depth. 'authentication' is the exact narrower security topic. Quote (Abstract): "Digest access authentication verifies that both parties to a communication know a shared secret"

### RFC2649 (1999) An LDAP Control and Schema for Holding Operation Signatures

Before: LDAP  
After: LDAP, security

The document's main subject is a security mechanism for LDAP: controls and schema for carrying S/MIME signatures of directory operations to give source and integrity of directory data. LDAP's tag places it under no security topic, so a security tag is needed.

- add **security** (primary): The document exists to add signing (integrity and source authentication) to LDAP operations and results, which is a security mechanism for one protocol. Several narrower topics fit (authentication, PKI-style signatures), so the general security tag is used. Quote (Abstract): "clients require the ability to validiate the source and integrity of information provided by the directory"

### RFC2729 (1999) Taxonomy of Communication Requirements for Large-scale Multicast Applications

Before: multicast  
After: multicast, security

The memo is a taxonomy of communication requirements for large-scale multicast applications. Section 3.2.8 and 3.2.8.1 give about seven of its roughly twenty body pages to security requirements: authentication, tamper-proofing, denial of service, privacy, confidentiality, collusion prevention and security dynamics. That is a substantial part of the body, though not its whole subject, and the multicast tag places it under no security topic.

- add **security** (secondary): A substantial part of the taxonomy defines security requirements for multicast sessions: authentication strength, tamper-proofing, denial of service, privacy, confidentiality, collusion prevention and compromise dynamics. Several narrower security topics fit equally, so the general tag is used. Quote (3.2.8 Security): "Security is an orthogonal requirement."

### RFC2755 (2000) Security Negotiation for WebNFS

Before: NFS  
After: NFS, security

The whole document defines a security negotiation protocol for WebNFS (title, abstract, and body): a client learns which security mechanisms the server requires via a modified LOOKUP and overloaded filehandles. That is a security mechanism for a protocol. The NFS tag does not place it under security, so I added "security".

- add **security** (primary): The document exists to specify security mechanism negotiation for WebNFS. It is about a security mechanism for one protocol. Several narrower topics could fit (authentication, authorization), so the general tag is used. Quote (Abstract): "a protocol for a WebNFS client [RFC2054] to negotiate the desired security mechanism with a WebNFS server [RFC2055]"

### RFC2779 (2000) Instant Messaging / Presence Protocol Requirements

Before: instant messaging  
After: instant messaging, security

RFC 2779 is a requirements document for an IM/presence protocol. A large part of it is security requirements: Section 2.3 (access control), Section 2.5 (message encryption and authentication), Section 5 (a list of derived security requirements, not just a considerations note) and a security-expectations appendix. Only the instant messaging tag is carried now, so the document sits under no security topic.

- add **security** (secondary): Security requirements (integrity, replay protection, confidentiality, authentication, access control, spoofing) make up a substantial part of the body, including Section 5 and the appendix. Authentication, authorization and privacy all fit, so the general tag is used. Quote (2.5. Message Encryption and Authentication): "The protocol MUST provide means to ensure confidence that a received message (NOTIFICATION or INSTANT MESSAGE) has not been corrupted or tampered with."

### RFC2946 (2000) Telnet Data Encryption Option

Before: Telnet  
After: Telnet, security

RFC 2946 defines the Telnet ENCRYPT option, which adds data confidentiality to the Telnet stream. Its Motivation section notes that clear-text passwords are exposed, and the instructions name an encryption option for Telnet as a security mechanism. The Telnet tag places it under no security topic, so a security tag is needed.

- add **security** (primary): The whole document specifies an encryption option that adds confidentiality to Telnet. It is a security mechanism for one protocol, and no narrower security topic (such as authentication or privacy) names its subject exactly. Quote (Abstract): "a generic method of providing data confidentiality services for the telnet data stream"

### RFC2950 (2000) Telnet Encryption: CAST-128 64 bit Cipher Feedback

Before: Telnet  
After: Telnet, security

RFC 2950 specifies a confidentiality mechanism for Telnet: CAST-128 cipher feedback encryption with IV suboptions, rekeying rules and key derivation from the AUTHENTICATION option. That is a security mechanism for one protocol, and the Telnet tag places it under no security topic.

- add **security** (primary): The whole document defines encryption (confidentiality) for Telnet sessions, including IV negotiation, rekeying and key use. No single narrower security topic fits exactly, so the general security tag applies. Quote (Abstract): "This document specifies how to use the CAST-128 encryption algorithm in cipher feedback mode with the telnet encryption option."

### RFC3012 (2000) Mobile IPv4 Challenge/Response Extensions

Before: Mobile IPv4  
After: Mobile IPv4, authentication

RFC 3012 exists to add a challenge/response authentication mechanism (Challenge, MN-FA Challenge and MN-AAA Authentication extensions) to Mobile IPv4, with replay protection and a CHAP/RADIUS-compatible authenticator. That is a security mechanism for one protocol, and Mobile IPv4 places the document under no security topic. Authentication is the narrower topic that names its subject exactly.

- add **authentication** (primary): The whole document defines extensions that let a foreign agent authenticate a mobile node and protect against replay. Authentication names this subject exactly, so it is used in place of the broader security. Quote (Abstract): "allow a foreign agent to use a challenge/response mechanism to authenticate the mobile node"

### RFC3046 (2001) DHCP Relay Agent Information Option

Before: DHCP  
After: DHCP, security

The abstract says the option addresses "security and scaling problems" of public DHCP use. Section 1.2 lists the attacks, and Section 4 ("Issues Resolved") is mostly defences against address exhaustion, IP spoofing, client-ID spoofing and MAC spoofing. A substantial part of the body is therefore a defence against attacks on DHCP, and the DHCP tag alone places the document under no security topic.

- add **security** (secondary): The option is meant to resist DHCP exhaustion, IP spoofing, client-ID spoofing and MAC spoofing, and Section 4 is largely about these defences. Scaling and broadcast forwarding are also part of its purpose, so security is a substantial part of the document but not its only subject, which makes the role secondary. Quote (1.2 DHCP Relay Agent in the Circuit Access Unit): "Many of these are security issues arising from DHCP client requests from untrusted sources."

### RFC3083 (2001) Baseline Privacy Interface Management Information Base for DOCSIS Compliant Cable Modems and Cable Modem Termination Systems

Before: MIB, DOCSIS  
After: MIB, DOCSIS, security

The MIB's whole body manages a security mechanism, the DOCSIS Baseline Privacy Interface: authorization and TEK state machines, key lifetimes and grace times, RSA public keys, and multicast SID authorization. Neither current tag places it under security, so a reader browsing security would miss it. It manages the mechanism and does not define the encryption itself, so it is secondary.

- add **security** (secondary): The managed objects cover the BPI authorization and traffic encryption key state machines, key lifetimes, and authorization of multicast traffic. This is substantial security content, not only a Security Considerations section. Quote (Abstract): "which provides data privacy for DOCSIS 1.0"

### RFC3154 (2001) Requirements and Functional Architecture for an IP Host Alerting Protocol

Before: IP mobility  
After: IP mobility, security

Section 3 is a threat analysis of IP paging (DoS amplification, queue overflow, bogus paging agents). Requirements 4.19-4.27 are security requirements (authentication of registration, area information and pages). Together these are a substantial part of the body, not just a Security Considerations section, and the IP mobility tag places the RFC under no security topic.

- add **security** (secondary): The document gives a threat analysis of IP paging and nine security requirements (4.19-4.27). Several narrower topics fit (DDoS, authentication), so the general tag is used. The main subject is paging requirements and architecture, so the role is secondary. Quote (3. Security Considerations): "An IP paging protocol introduces new security issues."

### RFC3207 (2002) SMTP Service Extension for Secure SMTP over Transport Layer Security

Before: SMTP, transport mapping  
After: SMTP, transport mapping, security

RFC 3207 defines STARTTLS, a mechanism adding TLS privacy and authentication to SMTP, and discusses man-in-the-middle attacks and defences. This is a security extension for one protocol, and neither SMTP nor transport mapping places it under security.

- add **security** (primary): The document exists to add confidentiality and authentication to SMTP, and it covers man-in-the-middle attacks and policy. Several narrower topics (privacy, authentication) fit equally, so the general tag applies. Quote (Abstract): "allows an SMTP server and client to use TLS (Transport Layer Security) to provide private, authenticated communication over the Internet."

### RFC3238 (2002) IAB Architectural and Policy Considerations for Open Pluggable Edge Services

Before: OPES  
After: OPES, security

RFC 3238 gives most of its body (Sections 2, 3 and 5) to end-to-end data integrity, consent and authorization, and privacy requirements. It also covers the threat of compromised OPES intermediaries. This is security requirements analysis for an architecture, and the OPES tag places it under no security topic.

- add **security** (secondary): Much of the document sets integrity, consent and privacy requirements, and addresses compromised intermediaries, for the OPES architecture. Several narrower topics fit (privacy, authorization), so the general tag is used. Security is a substantial part rather than the whole, so the role is secondary. Quote (1. Introduction): "protect end-to-end data integrity by supporting end-host detection and response to inappropriate behavior by OPES intermediaries"

### RFC3310 (2002) Hypertext Transfer Protocol (HTTP) Digest Authentication Using Authentication and Key Agreement (AKA)

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 3310 defines an authentication mechanism, AKA-based one-time passwords for HTTP Digest. It adds new algorithm, nonce and auts directives and has a long Security Considerations section. The HTTP authentication tag sits under web > HTTP, so no security topic covers it now.

- add **authentication** (primary): The document exists to specify a challenge-response user authentication mechanism (AKA) for HTTP Digest and SIP. Authentication is the narrower security topic that names its subject exactly. Quote (1. Introduction and Motivation): "This document specifies a mapping of AKA parameters onto HTTP Digest authentication."

### RFC3324 (2002) Short Term Requirements for Network Asserted Identity

Before: SIP  
After: SIP, security

RFC 3324 sets requirements for asserting authenticated identities in SIP within Trust Domains, covering secure connections, integrity and privacy of the identity. That is security of one protocol, and the SIP tag places it under no security topic. Authentication and privacy both fit, so the general tag applies.

- add **security** (primary): The whole document gives requirements for asserting authenticated identity among trusted SIP nodes, with secure connections, integrity and privacy of the identity. Authentication and privacy fit equally, so the general security tag is used. Quote (Abstract): "identity initially derived by a Session Initiation Protocol (SIP) network intermediary as a result of an authentication process"

### RFC3329 (2003) Security Mechanism Agreement for the Session Initiation Protocol (SIP)

Before: SIP  
After: SIP, security

RFC 3329 defines a security mechanism agreement for SIP (Security-Client/Server/Verify headers, 494 response) whose whole purpose is secure negotiation resistant to bidding-down and MitM attacks. That is a security mechanism for one protocol, and the SIP tag places it under no security topic.

- add **security** (primary): The document exists to secure SIP by providing a protected negotiation of security mechanisms and defending against bidding-down and man-in-the-middle attacks. No single narrower topic fits it exactly, so the general tag applies. Quote (Abstract): "This document defines new functionality for negotiating the security mechanisms used between a Session Initiation Protocol (SIP) user agent and its next-hop SIP entity."

### RFC3335 (2002) MIME-based Secure Peer-to-Peer Business Data Interchange over the Internet

Before: EDI, message format  
After: EDI, message format, security

RFC 3335 exists to secure EDI exchanged over SMTP. It specifies S/MIME and PGP/MIME signing and encryption of the payload, signed receipts and a Received-content-MIC field for non-repudiation of receipt. None of the current tags (EDI, message format) places it under security.

- add **security** (primary): The whole document defines privacy, integrity, authentication and non-repudiation mechanisms for business data exchange over mail. Several security topics fit (authentication, privacy, integrity), so the general "security" tag is used. Quote (Abstract): "Authentication and privacy are obtained by using Cryptographic Message Syntax (S/MIME) or OpenPGP security body parts."

### RFC3341 (2002) The Application Exchange (APEX) Access Service

Before: APEX  
After: APEX, authorization

RFC 3341 defines the APEX access service, whose whole purpose is access control: owner/actor/action entries that decide who may use the relaying mesh and other APEX services. That is an authorization mechanism for a protocol, not just a mention in Security Considerations. The APEX tag places it under no security topic.

- add **authorization** (primary): The document specifies access entries (owner, actor, actions) and query/get/set operations for deciding who may do what. That is authorization and access control, the narrowest security topic that fits. Quote (Abstract): "The access service is used to control use of both the APEX "relaying mesh" and other APEX services."

### RFC3411 (2002) An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 3411 is the SNMPv3 architecture. A substantial part of it is security: Section 1.4 is a threat model for any Security Model, there is a Security Subsystem with securityLevel (authentication and privacy), and Appendix A.1 gives security model design requirements. The SNMP and MIB tags place it under no security topic, so security is added as secondary.

- add **security** (secondary): The document sets out a threat model (modification, masquerade, stream modification, disclosure) and security requirements for the architecture, and defines the Security Subsystem and securityLevel. This is a substantial part of the body, though the main subject is the overall framework, so the role is secondary. Quote (1.4. Security Requirements of this Architecture): "The principal threats against which any Security Model used within this architecture SHOULD provide protection are:"

### RFC3487 (2003) Requirements for Resource Priority Mechanisms for the Session Initiation Protocol (SIP)

Before: SIP, emergency services, PSTN interop  
After: SIP, emergency services, PSTN interop, security

RFC 3487 gives a whole section (Section 10, "Security Requirements") to security requirements for the SIP resource-priority indication. It covers authentication and authorization, confidentiality and integrity, anonymity, and denial-of-service attacks, with twelve SEC-n requirements. That is a substantial part of the body, and none of the current tags places the document under security.

- add **security** (secondary): Section 10 sets out security requirements (SEC-1 to SEC-12) for SIP resource priority: authentication, authorization, confidentiality, anonymity and denial-of-service. Several narrower topics fit equally, so the general "security" tag is used. The role is secondary because the main subject is the priority indication requirements. Quote (10. Security Requirements): "Any resource priority mechanism can be abused to obtain resources and thus deny service to other users."

### RFC3520 (2003) Session Authorization Policy Element

Before: RSVP, QoS  
After: RSVP, QoS, authorization

RFC 3520 defines a session authorization policy element for RSVP. It exists to authorize resource reservations and "prevent theft of service", and Section 4 gives integrity and authentication options (shared key, Kerberos, public key). The carried tags (RSVP, QoS) place it under no security topic, so a security tag is needed.

- add **authorization** (primary): The document's main subject is authorizing a host's use of network resources through a signed session authorization policy element. Authorization is the narrower topic that names this subject exactly. Quote (Abstract): "supporting policy-based per-session authorization and admission control"

### RFC3651 (2003) Handle System Namespace and Service Definition

Before: handle system  
After: handle system, security

The Handle System authentication protocol (Section 5.2, about five pages) defines a challenge-response mechanism for the Handle System. It is named in the Abstract as one of the document's four main parts. Handle value permissions and HS_ADMIN administrator privileges add access control. The current tag, handle system, sits under naming and so places the document under no security topic.

- add **security** (secondary): A substantial part of the body defines the Handle System's own challenge-response authentication protocol, along with permissions and administrator access control. Authentication and authorization both fit, so the general security tag applies. Security is one part of a broader namespace and service definition, so the role is secondary. Quote (5.2 Handle System Authentication Protocol): "based on the Handle System authentication protocol"

### RFC3652 (2003) Handle System Protocol (ver 2.1) Specification

Before: handle system  
After: handle system, security

RFC 3652 is a whole protocol specification, but it defines its own security mechanisms: a signed or MAC'd Message Credential (2.2.4), a challenge-response client authentication protocol (3.5), and session key exchange for integrity and confidentiality (3.8). That is a substantial part of the body, and the only tag carried, handle system, places it under no security topic.

- add **security** (secondary): The document defines its own security mechanisms: message credentials (signatures and MACs), challenge-response administrator authentication, and session key exchange for encryption. Several narrower topics fit (authentication, privacy), so the general security tag applies. It is secondary because these mechanisms are only part of a larger protocol specification. Quote (1. Overview): "The Handle authentication protocol is a challenge-response protocol that supports both public-key and secret-key based authentication."

### RFC3689 (2004) General Requirements for Emergency Telecommunication Service (ETS)

Before: emergency services  
After: emergency services, security

RFC 3689 sets out general requirements for ETS, and a distinct section 3.1 is given to security requirements (authorization, integrity and authentication, confidentiality). Section 4 also covers a denial-of-service risk from label signature validation. That is a substantial part of the body, not only the Security Considerations section, and the current tag does not place it under security.

- add **security** (secondary): The document states security requirements for an emergency telecommunication architecture: authorization, integrity and authentication, and confidentiality. It also covers the DoS risk from signature validation. Several narrower topics fit equally, so the general tag is used. Quote (3.1 General Security Related Requirements): "The following are security related requirements that emerge given the requirements 1 through 4 above."

### RFC3835 (2004) An Architecture for Open Pluggable Edge Services (OPES)

Before: OPES  
After: OPES, security

RFC 3835 defines the OPES architecture, but its Section 3 is a substantial body section (about four pages) setting security requirements: trust domains, authorization, authenticated and encrypted callout channels, privacy, and end-to-end integrity. That is more than a Security Considerations section, and the OPES tag places the document under no security topic.

- add **security** (secondary): Section 3 sets security requirements for OPES: trust domains, service authorization, strong authentication and encryption for callout protocol channels, privacy and end-to-end integrity. Several narrower topics fit equally, so the general tag applies. It is secondary because the document is mainly the architecture. Quote (3. Security and Privacy Considerations): "Each data flow MUST be secured in accordance with several policies."

### RFC3837 (2004) Security Threats and Risks for Open Pluggable Edge Services (OPES)

Before: OPES  
After: OPES, security

RFC 3837 is a threat and risk analysis of the OPES architecture. Its abstract says its main goal is "threat discovery and analysis", and sections 2 and 3 cover network, application and out-of-band attacks. The OPES tag (web > OPES) sits under no security topic. Several narrower topics apply (DoS, authentication, privacy, authorization), so the general "security" tag fits best.

- add **security** (primary): The whole document is a threat analysis of OPES, covering data-flow threats, DoS, unauthorized entities and out-of-band data threats. It spans several security concerns, so the general security tag is the best fit. Quote (Abstract): "The main goal of this document is threat discovery and analysis."

### RFC3892 (2004) The Session Initiation Protocol (SIP) Referred-By Mechanism

Before: SIP  
After: SIP, security

A substantial part of RFC 3892 is a security mechanism for SIP. It defines an S/MIME-signed and optionally encrypted Referred-By token (an Authenticated Identity Body) so the refer target can detect tampering by the referee, who is an eavesdropper and man-in-the-middle. It also defines the 429 response that demands that token. The SIP tag places the document under no security topic.

- add **security** (secondary): Sections 4, 4.1, 5, 6 and 6.1 define a signed and encrypted identity token, its verification, and the attacks it addresses (falsified, replayed or cut-and-pasted tokens). Authentication, integrity, confidentiality and anonymity all matter here, so the broad security tag fits better than one narrower topic. The role is secondary because the document is also about the Referred-By header and REFER semantics. Quote (Abstract): "The mechanism utilizes S/MIME to help protect this information from a malicious intermediary."

### RFC3893 (2004) Session Initiation Protocol (SIP) Authenticated Identity Body (AIB) Format

Before: SIP  
After: SIP, authentication

RFC 3893 defines a signed, optionally encrypted body that gives SIP messages a verifiable sender identity, with rules for building and checking it. That is a security mechanism for one protocol, and the carried SIP tag sits under no security topic. "authentication" names the subject exactly (the abstract speaks of "integrity and authentication properties").

- add **authentication** (primary): The whole document defines an authenticated identity body and how recipients verify it, so it exists to provide sender authentication for SIP. Quote (Abstract): "derive integrity and authentication properties from an 'authenticated identity body', a digitally-signed SIP message, or message fragment"

### RFC3964 (2004) Security Considerations for 6to4

Before: 6to4  
After: 6to4, security

RFC 3964 is a threat analysis of 6to4 (DoS, reflection, spoofing, theft of service) and specifies security checks for 6to4 routers and relays. That is security of one protocol, and the 6to4 tag sits under internet layer > IPv6 > IPv6 transition, with no security ancestor. Several narrower topics fit (DDoS, authentication), so the general "security" tag applies.

- add **security** (primary): The whole document is a threat analysis of 6to4 (Section 4) plus recommended security checks (Section 5). It exists to analyse and mitigate 6to4's security problems, so the role is primary. No single narrower topic names it exactly. Quote (Abstract): "This characteristic enables a number of security threats, mainly Denial of Service."

### RFC4030 (2005) The Authentication Suboption for the Dynamic Host Configuration Protocol (DHCP) Relay Agent Option

Before: DHCP  
After: DHCP, authentication

RFC 4030 exists to add authentication, integrity and replay protection (HMAC-SHA1 keyed hash, replay counter) to relayed DHCP messages. That is a security mechanism for one protocol, and the DHCP tag places it under no security topic. Authentication is the narrower topic that names its subject.

- add **authentication** (primary): The whole document defines an authentication suboption giving source authentication, integrity and replay protection between DHCP relay agents and servers. Authentication names that subject exactly. Quote (Abstract): "This specification defines an authentication suboption for that option, containing a keyed hash in its payload."

### RFC4081 (2005) Security Threats for Next Steps in Signaling (NSIS)

Before: NSIS  
After: NSIS, security

RFC 4081 is a threat analysis of the NSIS protocol suite (MITM, replay, flooding, spoofing, DoS). The whole body covers threats, so it is about security. NSIS sits under transport > QoS and not under any security topic, so "security" is needed.

- add **security** (primary): The document exists to analyse security threats to NSIS signalling. Its generic and NSIS-specific threat sections make it a threat analysis, and its tags don't place it under any security topic. Several narrower topics (authentication, authorization, DDoS, privacy) fit part of it, so the general "security" tag is the right one. Quote (Abstract): "This threats document provides a detailed analysis of the security threats relevant to the Next Steps in Signaling (NSIS) protocol suite."

### RFC4083 (2005) Input 3rd-Generation Partnership Project (3GPP) Release 5 Requirements on the Session Initiation Protocol (SIP)

Before: SIP, cellular, SigComp  
After: SIP, cellular, SigComp, security

A substantial part of RFC 4083's body states security requirements on SIP for the 3GPP IMS. These are the security model (4.23), access domain security (4.24: authentication, message protection, negotiation) and network domain security (4.25). Sections 4.6-4.9 add requirements on theft of service, malicious usage and denial of service. None of its current tags (SIP, cellular, SigComp) places it under security.

- add **security** (secondary): Sections 4.23-4.25 set out authentication, integrity and confidentiality requirements for SIP in the access and network domains. Sections 4.6-4.9 add requirements on theft of service, malicious usage and denial of service. Several narrower topics fit equally, so the general tag is used. The requirements are only one part of a broader SIP requirements document, so the role is secondary. Quote (4.23. Security Model): "The scope for security of the 3GPP IMS is the SIP signaling between the various SIP entities."

### RFC4119 (2005) A Presence-based GEOPRIV Location Object Format

Before: geolocation, PIDF  
After: geolocation, PIDF, security

Section 4 "Securing PIDF" makes S/MIME (CMS EnvelopedData and SignedData, AES) mandatory for the location object, and the 'usage-rules' element carries privacy and retention controls. That is a substantial part of the body devoted to security mechanisms for the object. Neither current tag (geolocation, PIDF) places the document under security.

- add **security** (secondary): The document specifies mandatory end-to-end confidentiality, integrity and authentication for location objects, plus usage rules limiting retransmission and retention. Both privacy and security fit, so the general tag is used. Security is a substantial part but not the sole subject, so the role is secondary. Quote (4. Securing PIDF): "MUST support S/MIME; in particular, they MUST support the CMS [6] EnvelopedData and SignedData content types"

### RFC4130 (2005) MIME-Based Secure Peer-to-Peer Business Data Interchange Using HTTP, Applicability Statement 2 (AS2)

Before: EDI  
After: EDI, security

RFC 4130 (AS2) specifies confidentiality, integrity, authentication and non-repudiation of receipt for business data over HTTP. It does this through S/MIME signing and encryption, signed MDN receipts and certificate handling. Its only tag, EDI, sits under messaging and gives no security placement.

- add **security** (secondary): A substantial part of the document defines security mechanisms: S/MIME signing and encryption, signed MDN receipts for non-repudiation, and certificate handling. No single narrower security topic fits exactly, so the general tag is used. The document also covers MIME packaging and HTTP usage, so the role is secondary. Quote (1.1 Applicable RFCs): "specify a comprehensive set of data security features, specifically data confidentiality, data integrity/authenticity, non-repudiation of origin, and non-repudiation of receipt over HTTP"

### RFC4131 (2005) Management Information Base for Data Over Cable Service Interface Specification (DOCSIS) Cable Modems and Cable Modem Termination Systems for Baseline Privacy Plus

Before: DOCSIS, MIB  
After: DOCSIS, MIB, security

The MIB's whole body manages the DOCSIS Baseline Privacy Plus security mechanism: authorization key exchange, traffic encryption keys, X.509 certificate authentication, multicast encryption and authenticated software download. That is a security mechanism for a protocol, not just a mention in Security Considerations. Neither DOCSIS nor MIB places it under security.

- add **security** (primary): The document defines managed objects for BPI+, whose four areas are key exchange and encryption, modem authentication, multicast encryption and authenticated software download. Several narrower topics fit equally, so the general security tag is used. Quote (2. Overview): "Key exchange and data encryption"

### RFC4169 (2005) Hypertext Transfer Protocol (HTTP) Digest Authentication Using Authentication and Key Agreement (AKA) Version-2

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 4169 defines a new HTTP Digest AKA algorithm version whose purpose is to resist man-in-the-middle and interleaving attacks. Section 2 specifies the password and session-key derivation, and Section 4.3 analyses the attacks. The only tag it carries, HTTP authentication, sits under web > HTTP and not under security.

- add **authentication** (primary): The document specifies an authentication mechanism, AKAv2 password generation for Digest, designed to resist man-in-the-middle and interleaving attacks. Authentication names its subject exactly, and the tag places it under security. Quote (1. Introduction): "HTTP Digest is known to be vulnerable to man-in-the-middle attacks"

### RFC4225 (2005) Mobile IP Version 6 Route Optimization Security Design Background

Before: Mobile IPv6  
After: Mobile IPv6, security

RFC 4225 is a threat analysis and security design rationale for Mobile IPv6 route optimization. Sections 2 and 3 cover avenues of attack and threats, and Section 4 covers the return routability defence. The only tag it carries, Mobile IPv6, sits under no security topic.

- add **security** (primary): The whole document analyses threats to Mobile IPv6 route optimization (address stealing, flooding, reflection) and the return routability defence. Several narrower security topics fit (authentication, DDoS), so the general "security" tag is the right one. Quote (Abstract): "an account of the rationale behind the Mobile IPv6 (MIPv6) Route Optimization security design"

### RFC4244 (2005) An Extension to the Session Initiation Protocol (SIP) for Request History Information

Before: SIP  
After: SIP, security

RFC 4244 is mainly about request history, but a substantial part of its body is security and privacy. Section 2.1 gives a threat list and security requirements, 2.2 gives privacy requirements, and 3.2, 3.3 and 4.4 specify TLS protection and the new "history" priv-value. SIP places it under no security topic, and security and privacy fit equally well, so I add "security" as secondary.

- add **security** (secondary): Section 2.1 gives a threat analysis and security requirements for History-Info. Sections 3.2 and 4.4 mandate TLS protection and the "history" privacy value, which is a substantial part of the body, though the main subject is request history capture. Quote (2.1. Security Requirements): "A rogue application could insert a bogus Request History entry"

### RFC4261 (2005) Common Open Policy Service (COPS) Over Transport Layer Security (TLS)

Before: COPS  
After: COPS, security

RFC 4261 exists to add TLS-based confidentiality, integrity and authentication to COPS. It defines the Integrity-TLS object, error codes, endpoint identification and access control, and cipher suite requirements. The COPS tag sits under transport > QoS and no security topic, so the document needs a security tag.

- add **security** (primary): The whole document is a security mechanism for COPS: upward negotiation of TLS, certificate-based endpoint identification and access control, and a cipher suite requirement. Authentication, privacy and integrity all apply, so the general 'security' tag fits better than any one narrower topic. Quote (Abstract): "how to use Transport Layer Security (TLS) to secure Common Open Policy Service (COPS) connections over the Internet"

### RFC4285 (2006) Authentication Protocol for Mobile IPv6

Before: Mobile IPv6, cdma2000  
After: Mobile IPv6, cdma2000, authentication

RFC 4285 defines an authentication mechanism for Mobile IPv6 signaling. It adds MN-HA and MN-AAA authentication options and a timestamp replay-protection option, and its Abstract says it is "an alternate method for securing MIPv6 signaling messages". Neither current tag (Mobile IPv6, cdma2000) places it under security, and "authentication" names its subject exactly.

- add **authentication** (primary): The whole document defines authentication options for Binding Updates and Acknowledgements, plus replay protection. It exists to authenticate the Mobile Node, so the narrower topic 'authentication' fits exactly. Quote (Abstract): "This document proposes an alternate method for securing MIPv6 signaling messages between Mobile Nodes and Home Agents."

### RFC4314 (2005) IMAP4 Access Control List (ACL) Extension

Before: IMAP  
After: IMAP, authorization

RFC 4314 defines access control for IMAP mailboxes: ACLs, rights, the SETACL/GETACL/MYRIGHTS commands, and which rights each IMAP command requires. That is an authorization mechanism for one protocol. The IMAP tag places it under no security topic, so "authorization" is the narrower topic that names its subject.

- add **authorization** (primary): The whole document defines who may do what on IMAP mailboxes: rights, ACL management commands, and the rights each IMAP command requires. This is access control for the protocol, so it is authorization. Quote (2. Access Control): "An access control list is a set of <access identifier,rights> pairs."

### RFC4417 (2006) Report of the 2004 IAB Messaging Workshop

Before: messaging, workshop reports  
After: messaging, workshop reports, security

This 2004 IAB messaging workshop report gives two of its six topics to security: sender authorization (3.1/4.1) and identity hints and key distribution (3.6/4.6). It also has a package-security research item in 4.5. That is a substantial part of the body, not just the Security Considerations, and the current tags place it under no security topic.

- add **security** (secondary): Key distribution, message encryption and trust models for messaging, together with sender authorization and package security, take up a substantial part of the report. Several narrower topics (authorization, key management) fit, so the general security tag applies. Quote (4.6. Identity Hints and Key Distribution): "Internet-wide services to publish and retrieve keying material"

### RFC4449 (2006) Securing Mobile IPv6 Route Optimization Using a Static Shared Key

Before: Mobile IPv6  
After: Mobile IPv6, security

RFC 4449 specifies a security mechanism for Mobile IPv6. A preconfigured shared key is used to precompute the Binding Management Key that authenticates and authorizes Binding Updates, in place of return routability. It also covers replay protection and bidding-down attacks. The Mobile IPv6 tag places it under no security topic.

- add **security** (primary): The whole document defines a security mechanism for Mobile IPv6 route optimization signaling. It covers key preconfiguration, replay protection and bidding-down defence. Both authentication and authorization fit equally, so the general security tag is used. Quote (1. Introduction): "This specification introduces an alternative, low-latency security mechanism for protecting signaling related to the route optimization in Mobile IPv6."

### RFC4651 (2007) A Taxonomy and Analysis of Enhancements to Mobile IPv6 Route Optimization

Before: Mobile IPv6  
After: Mobile IPv6, security

RFC 4651 evaluates Mobile IPv6 Route Optimization enhancements against four objectives, one of them security. A substantial part of the body is security: the return-routability tests, Credit-Based Authorization against redirection flooding, CBIDs/CGAs, protected tunnels, delegation and location privacy. Its only tag, Mobile IPv6, sits under no security topic.

- add **security** (secondary): Large parts of the toolbox are security mechanisms for Route Optimization: IP address tests, Credit-Based Authorization against redirection flooding, CBIDs, pre-configuration and location privacy. Several narrower topics fit (authentication, privacy, DDoS), so the general tag is used. Security is one of four objectives, so the role is secondary. Quote (3.7. Credit-Based Authorization): "Credit-Based Authorization prevents any amplification that can be reached through it."

### RFC4721 (2007) Mobile IPv4 Challenge/Response Extensions (Revised)

Before: Mobile IPv4  
After: Mobile IPv4, authentication

The whole document defines authentication and replay-protection mechanisms for Mobile IPv4: a challenge/response extension so a foreign agent can authenticate a mobile node, and a Mobile-AAA Authentication extension. Its only current tag, Mobile IPv4, places it under no security topic.

- add **authentication** (primary): The document exists to add challenge/response authentication of the mobile node, with replay protection, and a generalized Mobile-AAA authentication extension. Authentication names its subject exactly. Quote (1. Introduction): "allow a foreign agent to use a challenge/ response mechanism to authenticate the mobile node"

### RFC4777 (2006) IBM's iSeries Telnet Enhancements

Before: Telnet  
After: Telnet, authentication

Sections 5, 5.1, 5.2 and 6 define auto-sign-on authentication for the Telnet server: DES and SHA-1 password substitutes and Kerberos service tokens. That is a substantial part of the body, and Telnet places the RFC under no security topic. The rest of the document (device names, printer pass-through, response records) is not security, so the role is secondary.

- add **authentication** (secondary): The document adds authentication to Telnet: encrypted password substitutes (DES, SHA-1) and Kerberos tokens let a client bypass the sign-on panel. That makes it a substantial authentication mechanism for the protocol, and authentication is the narrowest topic that names it. Quote (5. Enhanced Display Auto-Sign-On and Password Encryption): "To allow password encryption, new IBMRSEED and IBMSUBSPW USERVARs will be used to exchange seed and substitute passwords information."

### RFC4866 (2007) Enhanced Route Optimization for Mobile IPv6

Before: Mobile IPv6  
After: Mobile IPv6, security

RFC 4866 is largely about securing Mobile IPv6 route optimization. It defines CGA-based authentication, permanent home keygen tokens, and Credit-Based Authorization against redirection flooding, and a large part of its body is security analysis. Mobile IPv6 sits under internet layer, not security, so security is added.

- add **security** (primary): The document adds authentication (CGA-based home address proofs, keygen tokens) and flooding defences to Mobile IPv6 route optimization. Several of its stated objectives are security ones. Several narrower topics (authentication, DDoS) fit equally, so the general tag is used. Quote (3.6 Credit-Based Authorization): "Enhanced Route Optimization protects against redirection-based flooding attacks through the use of Credit-Based Authorization."

### RFC4889 (2007) Network Mobility Route Optimization Solution Space Analysis

Before: NEMO  
After: NEMO, security

RFC 4889 is mainly a route optimization solution-space analysis, but Section 5.8 (three subsections), Section 4.9 and Section 4.8 are a substantial threat analysis of NEMO route optimization. They cover binding-update spoofing, snooping and DoS, end-to-end integrity, and location privacy. The only tag carried, NEMO, places the document under no security topic.

- add **security** (secondary): Section 5.8 analyses attacks on NEMO route optimization (snooping, DoS, false prefix bindings) and integrity and privacy concerns. This is a substantial part of the body, though not the main subject, so the role is secondary. Quote (5.8.1 Security Considerations of Address Binding): "The most important security consideration in Route Optimization is certainly the security risks a Correspondent Entity is exposed to by creating a binding"

### RFC4895 (2007) Authenticated Chunks for the Stream Control Transmission Protocol (SCTP)

Before: SCTP  
After: SCTP, security

RFC 4895 defines an authentication mechanism for SCTP: the AUTH chunk, HMAC-based chunk authentication, and association shared key establishment. This is the main subject. The only tag carried, SCTP, places it under no security topic. Both "authentication" and "security" fit, so the general tag is used.

- add **security** (primary): The whole document specifies an authentication and integrity extension for SCTP so a receiver can verify chunks came from the peer and not a malicious attacker. It is a security mechanism for one protocol, so it belongs under security. Quote (Abstract): "This new chunk type can be used to authenticate SCTP chunks by using shared keys between the sender and receiver."

### RFC4902 (2007) Integrity, Privacy, and Security in Open Pluggable Edge Services (OPES) for SMTP

Before: OPES, SMTP  
After: OPES, SMTP, security

RFC 4902 is titled and written as an analysis of integrity, privacy and security issues in OPES/SMTP. Its body covers tracing, bypass and compatibility with cryptographic protection (Section 3), plus security requirements (Section 4). Neither OPES (under web) nor SMTP (under email) places it under security, so security is added.

- add **security** (primary): The document exists to analyse integrity, privacy and security issues of OPES/SMTP and to list security requirements. Several narrower topics (privacy, authentication) fit, so the general tag is used. Quote (Abstract): "This document analyzes aspects about the integrity of SMTP and mail message adaptation by OPES systems and about privacy and security issues"

### RFC4916 (2007) Connected Identity in the Session Initiation Protocol (SIP)

Before: SIP  
After: SIP, authentication

The abstract says the connected identity is to be "signed by an Authentication Service". A substantial part of the body (Sections 4.4-4.6 and Security Considerations) sets out RFC 4474 signing and verification of the identity in mid-dialog requests. The SIP tag alone places it under no security topic.

- add **authentication** (secondary): The document defines how a connected identity in mid-dialog requests is authenticated by an Authentication Service and checked by a Verifier. Identity conveyance is its main purpose, so authentication is a substantial part and gets a secondary role. Quote (3. Overview of Solution): "To provide authentication, the Identity header field (RFC 4474 [3]) is inserted by a suitable Authentication Service"

### RFC5025 (2007) Presence Authorization Rules

Before: SIMPLE  
After: SIMPLE, authorization

RFC 5025 exists to define presence authorization rules: conditions, actions and transformations that decide which watchers get which presence data. Its Security Considerations section calls these documents a "security function - privacy". SIMPLE places it under no security topic, so I'm adding the narrower topic "authorization".

- add **authorization** (primary): The whole document defines an access-control rule format: who may do what with presence data, covering subscription handling and privacy filtering. Authorization names that subject exactly; the document says nothing about privacy threat models, so the privacy topic fits less well. Quote (Abstract): "Authorization policies, also known as authorization rules, specify what presence information can be given to which watchers, and when."

### RFC5027 (2007) Security Preconditions for Session Description Protocol (SDP) Media Streams

Before: SDP, SIP  
After: SDP, SIP, security

RFC 5027's main body defines a "sec" precondition that holds session establishment until the cryptographic parameters (cipher, key) for a secure media stream are negotiated. It works through SDP Security Descriptions and MIKEY examples. That is a security-related mechanism for SDP/SIP, and neither SDP nor SIP places it under security.

- add **security** (secondary): The document's subject is a precondition tied to media stream security negotiation (SRTP keys via SDP Security Descriptions or MIKEY). Its purpose is clipping avoidance and signalling rather than a new authentication or encryption mechanism, so the role is secondary. Quote (Abstract): "A security precondition can be used to delay session establishment or modification until media stream security for a secure media stream has been negotiated successfully."

### RFC5039 (2008) The Session Initiation Protocol (SIP) and Spam

Before: SIP, spam  
After: SIP, spam, security

RFC 5039 analyses spam (SPIT, SPIM, presence spam) as an abuse threat to SIP and recommends defences. Those are strong SIP identity, white lists and consent, with Sections 4 and 5 given to authenticated identity. Neither current tag (SIP, spam under email) places it under security.

- add **security** (secondary): The document is a threat analysis of spam against SIP and a defence framework. Strong authenticated identity (SIP Identity, TLS) is a substantial part of the body. Spam remains the primary subject, so security is secondary. Quote (5. Authenticated Identity in SIP): "the ability to securely identify the sender of a SIP message"

### RFC5042 (2007) Direct Data Placement Protocol (DDP) / Remote Direct Memory Access Protocol (RDMAP) Security

Before: RDMA  
After: RDMA, security

RFC 5042 is a security analysis of DDP/RDMAP. Its abstract and body catalogue spoofing, tampering, disclosure and DoS attacks, with normative countermeasures including mandatory IPsec. The only tag, RDMA, places it under applications > storage and not under any security topic.

- add **security** (primary): The whole document is a threat analysis of DDP/RDMAP with normative countermeasures. No single narrower security topic fits it exactly, so the general "security" tag applies. Quote (Abstract): "This document analyzes security issues around implementation and use of the Direct Data Placement Protocol (DDP) and Remote Direct Memory Access Protocol (RDMAP)."

### RFC5062 (2007) Security Attacks Found Against the Stream Control Transmission Protocol (SCTP) and Current Countermeasures

Before: SCTP  
After: SCTP, security

RFC 5062 is entirely a threat and attack analysis of SCTP (address camping, association hijacking, bombing/amplification) with countermeasures. It carries only SCTP, which sits under no security topic, so "security" is needed.

- add **security** (primary): The whole document is a threat and attack analysis of one protocol with mitigations. Several narrower topics fit (DDoS, authentication), so the general 'security' tag is the right one. Quote (Abstract): "This document describes certain security threats to SCTP. It also describes ways to mitigate these threats"

### RFC5164 (2008) Mobility Services Transport: Problem Statement

Before: IP mobility, transport  
After: IP mobility, transport, security

The abstract says the signalling requirements "have both transport and security issues". Section 5.2 gives several requirements to security (trusted source, security association management, secure delivery, spoofing protection in discovery). Neither current tag places the RFC under security.

- add **security** (secondary): A substantial part of the requirements is security: trusted source, security association management, secure delivery, and protection against replay and DoS. The document gives no single narrower topic that fits all of them, so "security" is the tag. Quote (5.2. Requirements on the Mobility Service Transport Layer): "must be delivered securely (integrity and confidentiality) between trusted peers"

### RFC5360 (2008) A Framework for Consent-Based Communications in the Session Initiation Protocol (SIP)

Before: SIP  
After: SIP, security

RFC 5360 exists to defend SIP against amplification and DoS attacks by requiring recipient consent. Its body specifies credit-based amplification avoidance, authentication of permission grants and revocation, so it is about the security of SIP. The SIP tag places it under no security topic. Authorization, authentication and DDoS each fit only partly, so the general tag applies.

- add **security** (primary): The framework is a defence against amplification and DoS attacks on SIP. It specifies consent, credit-based amplification avoidance and authentication of permission grants, so its main subject is the security of SIP. Quote (Abstract): "Without such consent, it is possible for SIP to be used for malicious purposes, including amplification and DoS (Denial of Service) attacks."

### RFC5363 (2008) Framework and Security Considerations for Session Initiation Protocol (SIP) URI-List Services

Before: SIP  
After: SIP, security

The title and abstract name security considerations as part of the document's subject. About half the body (Section 5, plus requirement GEN 4) sets out defences against amplification and DoS attacks, covering authentication, authorization, opt-in consent and list integrity. This is more than a long Security Considerations section: it is a substantial part of the main content. No tag the document carries places it under security.

- add **security** (secondary): The document defines defences against amplification attacks on SIP URI-list services: authentication, authorization, opt-in lists and list integrity. Several narrower topics (DDoS, authentication, authorization) fit equally well, so the general "security" tag is used. Security is a substantial part of the body, not all of it, so the role is secondary. Quote (5.2. Amplification Attacks): "URI-list services MUST authenticate users and check whether they are authorized to request the service before performing any request fan-out."

### RFC5379 (2010) Guidelines for Using the Privacy Mechanism for SIP

Before: SIP  
After: SIP, privacy

The whole body is guidance on the SIP privacy mechanism (RFC 3323, 3325, 4244): which headers and SDP parameters a privacy service must delete or anonymize per priv-value. That is a security mechanism for one protocol, and the only tag carried (SIP) places it under no security topic.

- add **privacy** (primary): The document exists to clarify how a privacy service protects user-identifying information in SIP and SDP. "privacy" is the narrower security topic that names this subject exactly. Quote (1. Introduction): "This document clarifies the privacy mechanism for the Session"

### RFC5418 (2009) Control And Provisioning of Wireless Access Points (CAPWAP) Threat Analysis for IEEE 802.11 Deployments

Before: CAPWAP  
After: CAPWAP, security

RFC 5418 is a threat analysis of CAPWAP for IEEE 802.11. Its body covers adversary capabilities, vulnerabilities, adversary goals, countermeasures and the attacks DTLS leaves open. The CAPWAP tag places it under link layer and not under any security topic, so it needs a security tag.

- add **security** (primary): The whole document is a threat model and analysis of CAPWAP, with attacker capabilities, vulnerabilities, goals and countermeasures. It spans authentication, DoS and confidentiality, so no single narrower topic fits better than security. Quote (Abstract): "This document analyzes the security exposure resulting from the introduction of CAPWAP"

### RFC5419 (2009) Why the Authentication Data Suboption is Needed for Mobile IPv6 (MIPv6)

Before: Mobile IPv6, cdma2000  
After: Mobile IPv6, cdma2000, authentication

The whole document justifies an authentication option (RFC 4285) as an alternative to IPsec for securing MIPv6 Binding Update/Acknowledgement signaling between MN and HA. It also has a section on that option's security limitations. Neither carried tag (Mobile IPv6, cdma2000) sits under security.

- add **authentication** (primary): The document exists to justify an authentication mechanism for MN-to-HA signaling, and Section 7 analyses its security limitations. The narrower topic authentication names this subject exactly. Quote (1. Introduction): "An alternate mechanism that does not rely on the existence of the IPsec SA between the MN and HA for authenticating the MN is needed"

### RFC5425 (2009) Transport Layer Security (TLS) Transport Mapping for Syslog

Before: syslog, transport mapping  
After: syslog, transport mapping, security

RFC 5425 exists to secure syslog transport. Its abstract and Section 2 give a threat analysis (masquerade, modification, disclosure), and Sections 4.2.1 and 5 define authentication and authorization policies. None of its current tags (syslog, transport mapping) places it under security.

- add **security** (primary): The document's main subject is securing syslog, with a threat analysis (Section 2), certificate authentication and authorization policies (Sections 4.2.1 and 5), and confidentiality and integrity via TLS. Several narrower security topics fit (authentication, authorization), so the general tag is used. Quote (Abstract): "This document describes the security threats to syslog and how TLS can be used to counter such threats."

### RFC5458 (2009) Security Requirements for the Unidirectional Lightweight Encapsulation (ULE) Protocol

Before: DVB  
After: DVB, security

RFC 5458 is a threat analysis and security requirements document for ULE (title, abstract, Sections 3-4), with a security framework in Appendix A. It is about the security of one protocol, and the DVB tag places it under no security topic, so "security" is added.

- add **security** (primary): The whole document is a threat analysis and security requirements for ULE, with a security framework and a motivation for link-layer security. Several narrower topics fit (privacy, authentication), so the general tag is used. Quote (Abstract): "This document provides a threat analysis and derives the security requirements when using the Transport Stream, TS, to support an Internet network-layer using Unidirectional Lightweight Encapsulation (ULE)"

### RFC5517 (2010) Cisco Systems' Private VLANs: Scalable Security in a Multi-Client Environment

Before: Ethernet  
After: Ethernet, security

RFC 5517 specifies a Layer 2 isolation mechanism (primary/isolated/community VLANs and port types) to stop customers on a shared VLAN attacking or sniffing each other. Its title and Section 1.1 frame it as security, and no current tag places it under security.

- add **security** (primary): The whole mechanism exists to isolate untrusted devices at Layer 2 and contain attacks such as ARP poisoning and port scans. No narrower security topic fits it exactly, so the tag is security. Quote (1.1. Security Concerns with Sharing a VLAN): "It is therefore very important to offer Layer 2 traffic isolation among customers."

### RFC5539 (2009) NETCONF over Transport Layer Security (TLS)

Before: NETCONF, transport mapping  
After: NETCONF, transport mapping, security

RFC 5539 exists to secure NETCONF exchanges with TLS. It specifies certificate-based mutual authentication, server identity matching against certificate names to prevent man-in-the-middle attacks, and client identity verification (Section 3). Neither current tag (NETCONF, transport mapping) places it under security, and several narrower security topics fit equally, so "security" is the right tag.

- add **security** (primary): The document is a security mechanism for NETCONF: TLS-based confidentiality, integrity, and mutual certificate authentication, with server and client identity checks defined in Section 3. Authentication, privacy and other narrower topics apply equally, so the general tag is used. Quote (Abstract): "This document describes how to use the Transport Layer Security (TLS) protocol to secure NETCONF exchanges."

### RFC5591 (2009) Transport Security Model for the Simple Network Management Protocol (SNMP)

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 5591 specifies a Security Model for SNMP (the Transport Security Model), with elements of procedure for security processing of incoming and outgoing messages, security levels and authenticated principal identity. That is a security mechanism for one protocol. The SNMP and MIB tags place it under network management, not under any security topic.

- add **security** (primary): The document defines a security model for SNMP, covering security levels, securityName creation and security checks on messages. This is a security mechanism for one protocol, and no narrower security topic fits it exactly. Quote (Abstract): "This memo describes a Transport Security Model for the Simple Network Management Protocol (SNMP)."

### RFC5592 (2009) Secure Shell Transport Model for the Simple Network Management Protocol (SNMP)

Before: SNMP, MIB  
After: SNMP, MIB, security

RFC 5592 defines a security mechanism for SNMP: a transport model that adds SSH authentication, integrity and confidentiality. Section 3.1 covers threats and message authentication, and the document maps SSH identities to SNMP securityNames. SNMP and MIB place it under no security topic, so I'm adding "security".

- add **security** (primary): The Secure Shell Transport Model exists to add authentication, encryption and integrity to SNMP. It also has a threats section (3.1.1) and covers authentication protocol support, so it is about SNMP security. No existing tag places it under security. Quote (1.3. Modularity): "to provide authentication, encryption, and integrity checking of SNMP messages"

### RFC5618 (2009) Mixed Security Mode for the Two-Way Active Measurement Protocol (TWAMP)

Before: TWAMP  
After: TWAMP, security

RFC 5618's whole purpose is a security-mode extension to TWAMP: a new Modes bit that lets an encrypted Control session run with an unauthenticated Test session. The TWAMP tag places it under no security topic, so "security" is added.

- add **security** (primary): The document defines a security mode extension for TWAMP, mixing stronger Control integrity protection with an unauthenticated Test protocol. That is a security mechanism for one protocol, so it belongs under security. Quote (Abstract): "The extension adds the option to use different security modes in the TWAMP-Control and TWAMP-Test protocols simultaneously."

### RFC5619 (2009) Softwire Security Analysis and Requirements

Before: softwire  
After: softwire, security

RFC 5619 is a threat analysis and set of security requirements for softwire Hubs-and-Spokes and Mesh deployments. It specifies IPsec/IKEv2, authentication and BGP protection, and the whole body is about security. The softwire tag places it under no security topic, and several narrower topics fit equally, so the general "security" tag applies.

- add **security** (primary): The document exists to analyse softwire threats and specify protections (authentication, integrity, confidentiality via IPsec/IKEv2). Authentication, DDoS and others fit equally, so the general security tag is used. Quote (Abstract): "This document describes security guidelines for the softwire "Hubs and Spokes" and "Mesh" solutions."

### RFC5713 (2010) Security Threats and Security Requirements for the Access Node Control Protocol (ANCP)

Before: ANCP  
After: ANCP, security

RFC 5713 is a threat analysis and security requirements document for ANCP (title, abstract, Sections 5-8). It carries only ANCP, which sits under link layer > DSL and not under any security topic. Several narrower topics fit (DDoS, authentication, authorization, privacy), so "security" is the right tag.

- add **security** (primary): The whole document is a threat model and security requirements for ANCP. No single narrower security topic names its subject exactly, so the general security tag applies. Quote (Abstract): "This document develops a threat model for ANCP security, with the aim of deciding which security functions are required."

### RFC5722 (2009) Handling of Overlapping IPv6 Fragments

Before: IPv6  
After: IPv6, security

RFC 5722 explains a firewall-bypass attack using overlapping IPv6 fragments (Section 3, "The Attack") and defines a defence: nodes must not create overlapping fragments and must silently discard datagrams that contain them (Section 4). That is attack analysis and a defence for one protocol, so it is about security. The IPv6 tag places it under no security topic.

- add **security** (primary): The document analyses an attack on IPv6 fragmentation and mandates a defence (discarding overlapping fragments). Several narrower topics could fit, so the general "security" tag is used. Quote (3. The Attack): "This attack describes how a malicious node can bypass a firewall using overlapping fragments."

### RFC5848 (2010) Signed Syslog Messages

Before: syslog  
After: syslog, security

RFC 5848 defines syslog-sign, a security mechanism adding origin authentication, integrity, replay resistance and signatures to syslog, with key management and attack discussion. The only tag it carries, syslog, sits under network management and not under any security topic.

- add **security** (primary): The whole document specifies a signing mechanism that secures syslog. Authentication, integrity and replay resistance are several security properties, so the general 'security' tag fits better than the narrower 'authentication'. Quote (1. Introduction): "adds origin authentication, message integrity, replay resistance, message sequencing, and detection of missing messages"

### RFC5876 (2010) Updates to Asserted Identity in the Session Initiation Protocol (SIP)

Before: SIP  
After: SIP, authentication

RFC 5876 extends the SIP asserted-identity mechanism (RFC 3325), which conveys an authenticated identity within a Trust Domain. Its body covers when a UAC or proxy may assert identity, the requirement to authenticate the source first, and why ACK and CANCEL are excluded. The SIP tag places it under no security topic.

- add **authentication** (primary): The document extends a mechanism for asserting authenticated identity inside a Trust Domain. It limits where the assertion may be used according to whether the source can be challenged for digest authentication. Authentication is the narrower security topic that names this subject. Quote (1. Introduction): "Since authenticating the source of a message is a prerequisite for asserting an identity"

### RFC5880 (2010) Bidirectional Forwarding Detection (BFD)

Before: BFD  
After: BFD, authentication

RFC 5880 is the base BFD spec, but a substantial part of its body defines BFD's own authentication mechanisms. These are the packet formats for Simple Password, Keyed MD5/SHA1 and Meticulous variants (4.2-4.4), plus the full procedures in 6.7 with sequence-number replay protection. The BFD tag places it under no security topic.

- add **authentication** (secondary): The document defines several BFD packet authentication types, with their formats and transmit/receive rules in 4.2-4.4 and 6.7. That is a substantial authentication mechanism within a protocol specification, so it is secondary rather than primary. Quote (6.7 Authentication): "An optional Authentication Section MAY be present in the BFD Control packet."

### RFC5925 (2010) The TCP Authentication Option

Before: TCP  
After: TCP, authentication

RFC 5925 defines TCP-AO, an authentication option for TCP. It adds MACs, key derivation, replay protection and ICMP hardening, so it is about the security of one protocol. The only tag it carries is TCP, which places it under no security topic.

- add **authentication** (primary): The document's main subject is authenticating TCP segments with MACs, derived traffic keys and replay protection. 'authentication' names that subject exactly, and the protocol's TCP tag does not place it under security. Quote (Abstract): "TCP-AO specifies the use of stronger Message Authentication Codes (MACs), protects against replays even for long-lived TCP connections"

### RFC5927 (2010) ICMP Attacks against TCP

Before: TCP, ICMP, PMTUD  
After: TCP, ICMP, PMTUD, security

RFC 5927 is an attack analysis of ICMP-based blind attacks on TCP (reset, throughput reduction, PMTUD degradation) with counter-measures. Its main body, not just Security Considerations, is about attacks and defences. TCP, ICMP and PMTUD sit under no security topic, so "security" is needed.

- add **security** (primary): The document exists to analyse ICMP-based attacks on TCP and to describe widely implemented counter-measures. This is attack analysis and defence, so security is a primary subject. Quote (Abstract): "discusses the use of the Internet Control Message Protocol (ICMP) to perform a variety of attacks against the Transmission Control Protocol (TCP)"

### RFC5953 (2010) Transport Layer Security (TLS) Transport Model for the Simple Network Management Protocol (SNMP)

Before: SNMP, MIB, transport mapping  
After: SNMP, MIB, transport mapping, security

RFC 5953 is a security mechanism for SNMP. It defines a transport model that adds authentication, integrity and privacy using X.509 certificates, and it includes a threats section (Section 3.1.1) covering modification, masquerade, replay, disclosure and DoS. Its tags (SNMP, MIB, transport mapping) place it under no security topic.

- add **security** (primary): The model exists to add authentication, integrity and confidentiality to SNMP, and it analyses the RFC 3411 threats it counters. Authentication, privacy and others fit about equally well, so the broader 'security' tag is used. Quote (Abstract): "The TLS and DTLS protocols provide authentication and privacy services for SNMP applications."

### RFC5961 (2010) Improving TCP's Robustness to Blind In-Window Attacks

Before: TCP  
After: TCP, security

RFC 5961 is entirely about defending TCP against blind in-window spoofing attacks (RST, SYN, data injection), with attack analysis, mitigations and ACK throttling. TCP's tag places it under no security topic, so "security" is added as primary.

- add **security** (primary): The document is an attack analysis and set of defences for TCP against blind spoofed injection. It exists to harden TCP security, and no narrower security topic names that subject exactly. Quote (Abstract): "This document specifies small modifications to the way TCP handles inbound segments that can reduce the chances of a successful attack."

### RFC5991 (2010) Teredo Security Updates

Before: Teredo  
After: Teredo, security

RFC 5991 is titled "Teredo Security Updates" and its body (Sections 3.1 and 3.2) specifies randomised address flags to resist address scanning and deprecates the cone bit so the NAT's security posture isn't revealed. That is a defence against attack on one protocol. The Teredo tag places it under no security topic.

- add **security** (primary): The document exists to harden Teredo against address scanning and profiling attacks. No narrower security topic fits exactly, so the general tag applies. Quote (1. Introduction): "To guard against address-scanning risks [RFC5157] from malicious users, this update randomizes 12 of the 13 unused bits"

### RFC6013 (2011) TCP Cookie Transactions (TCPCT)

Before: TCP  
After: TCP, security

RFC 6013 is a TCP option mechanism whose main purpose, per its abstract and Section 2.3, is to deter spoofing, SYN flooding and reflection/amplification attacks, which makes it a defence against attacks on a protocol. Its only tag, TCP, places it under no security topic. The goal is wider than DDoS (spoofing, replay and reset protection too), so the general tag fits best.

- add **security** (primary): The document exists to defend TCP connection setup against spoofing, flooding and reflection attacks using a cryptographic cookie exchange. It covers more than DDoS, including replay and reset protection, so the general security tag fits. Quote (Abstract): "deter spoofing of connections and prevent resource exhaustion, eliminating Responder (server) state during the initial handshake"

### RFC6056 (2011) Recommendations for Transport-Protocol Port Randomization

Before: transport, NAT  
After: transport, NAT, security

The whole document is a defence against blind off-path attacks on TCP and similar protocols. It gives port-selection algorithms, secret-key guidance and a threat discussion. Neither current tag (transport, NAT) places it under security.

- add **security** (primary): The document exists to harden transport protocols against blind off-path attacks by obfuscating ephemeral port selection. That is a defence against an attack, and it spans several protocols, so the general security tag fits. Quote (Abstract): "the possibility of an attacker guessing the exact value is reduced"

### RFC6065 (2010) Using Authentication, Authorization, and Accounting Services to Dynamically Provision View-Based Access Control Model User-to-Group Mappings

Before: MIB  
After: MIB, authorization

RFC 6065 specifies a mechanism that uses AAA information to set VACM user-to-group mappings, which decide who may access which SNMP management data (Sections 4 and 7). That is an access-control mechanism for SNMP, so it is about security. The MIB tag places it under network management, not security.

- add **authorization** (primary): The document exists to dynamically map authenticated users to VACM access-control groups using AAA-provided roles. Authorization and access control is the subject it names exactly. Quote (4.1 Using AAA services with SNMP): "Dynamic user authorization for MIB database access control"

### RFC6169 (2011) Security Concerns with IP Tunneling

Before: tunneling, NAT  
After: tunneling, NAT, security

RFC 6169 is a threat analysis of IP tunneling, covering security bypass, NAT-hole exposure, address guessing and tunnel-server attacks. It recommends mitigations, and its abstract says its purpose is to raise awareness of the security issues. Neither current tag (tunneling, NAT) places it under security.

- add **security** (primary): The whole document is a threat and vulnerability analysis of IP tunneling with mitigations for administrators and protocol designers. It is about security, not merely security considerations, and no narrower security topic names its subject exactly. Quote (Abstract): "The primary intent of this document is to raise the awareness level regarding the security issues with IP tunnels as deployed"

### RFC6181 (2011) Threat Analysis for TCP Extensions for Multipath Operation with Multiple Addresses

Before: MPTCP  
After: MPTCP, security

RFC 6181 is a threat analysis for MPTCP (flooding and hijacking attacks, time-shifted attacks, NAT considerations) and recommends security mechanisms. The only tag it carries, MPTCP, sits under transport > TCP and places it under no security topic.

- add **security** (primary): The whole document is a threat analysis of MPTCP's multi-address support, covering flooding and hijacking attacks and recommending defences. Several narrower security topics fit (DDoS, authentication), so the general 'security' tag is used. Quote (Abstract): "This note includes a threat analysis for MPTCP."

### RFC6257 (2011) Bundle Security Protocol Specification

Before: DTN  
After: DTN, security

RFC 6257 defines the Bundle Security Protocol: authentication, integrity and confidentiality blocks (BAB, PIB, PCB, ESB) and mandatory ciphersuites for the Bundle Protocol. That is a security mechanism for one protocol. The DTN tag sits under transport and places the document under no security topic.

- add **security** (primary): The whole document specifies a security protocol with integrity and confidentiality blocks, ciphersuites and security policy for DTN bundles. Several narrower topics fit (authentication, privacy), so the general tag applies. Quote (Abstract): "This document defines the bundle security protocol, which provides data integrity and confidentiality services for the Bundle Protocol."

### RFC6261 (2011) Encrypted Signaling Transport Modes for the Host Identity Protocol

Before: HIP, transport mapping  
After: HIP, transport mapping, security

RFC 6261 adds confidentiality to HIP: it defines transport modes that carry HIP signaling inside the encrypted ESP connection so that all signaling, including HIP headers, is encrypted. That is a security mechanism for one protocol. Neither HIP nor transport mapping places it under security.

- add **security** (secondary): The document's purpose is to give HIP signaling encryption by sending it over the ESP connection. The transport-mode and fragmentation parts are also substantial, so the role is secondary. Quote (1. Introduction): "The benefit of sending HIP messages over ESP is that all signaling traffic (including HIP headers) will be encrypted."

### RFC6353 (2011) Transport Layer Security (TLS) Transport Model for the Simple Network Management Protocol (SNMP)

Before: SNMP, MIB, transport mapping  
After: SNMP, MIB, transport mapping, security

RFC 6353 specifies a transport model whose purpose is to give SNMP authentication, integrity and privacy through (D)TLS and X.509 certificates. It includes a threat analysis in Section 3.1.1 and certificate-to-securityName mapping, and none of its current tags place it under security.

- add **security** (primary): The document defines a security mechanism for SNMP. It covers authentication, privacy and integrity, a threat analysis, and certificate-based identity mapping. Authentication and privacy fit equally, so the general tag is used. Quote (Abstract): "The TLS and DTLS protocols provide authentication and privacy services for SNMP applications."

### RFC6404 (2011) Session PEERing for Multimedia INTerconnect (SPEERMINT) Security Threats and Suggested Countermeasures

Before: SPEERMINT, SIP  
After: SPEERMINT, SIP, security

RFC 6404 is a threat analysis and countermeasures guide for SPEERMINT peering. Its main body covers attacks on the LUF, LRF, SF and MF, plus the countermeasures against them. Neither SPEERMINT nor SIP places it under a security topic.

- add **security** (primary): The whole document is a threat analysis and countermeasures guide for SIP peering, so a reader browsing security would expect to find it there. No narrower security topic fits it exactly. Quote (6. Security Considerations): "This document is entirely focused on the security threats for SPEERMINT."

### RFC6429 (2011) TCP Sender Clarification for Persist Condition

Before: TCP  
After: TCP, security

RFC 6429 clarifies that TCP must let persist-condition connections be aborted, and Sections 2 and 3 are largely an attack description. Attackers hold zero windows open to exhaust server resources, and the document cites a CERT advisory. That is a defence against an attack on TCP, not only a Security Considerations section, and the TCP tag places it under no security topic.

- add **security** (secondary): A substantial part of the body (Sections 2 and 3) describes a DoS attack on TCP connections in the persist condition. The clarification in Section 4 is the defence against it. No single narrower security topic fits exactly, so the general tag is used. Quote (2. Discussion of RFC 1122 Requirement): "systems that misinterpret Section 4.2.2.17 of [RFC1122] may fall victim to DoS attacks by not supporting sufficient mechanisms to allow release of system resources"

### RFC6528 (2012) Defending against Sequence Number Attacks

Before: TCP  
After: TCP, security

RFC 6528 is titled "Defending against Sequence Number Attacks" and specifies an ISN generation algorithm to stop off-path sequence number guessing, with an appendix on blind connection-spoofing. It is wholly about defending TCP against attack, and TCP does not place it under security.

- add **security** (primary): The document exists to defend TCP against off-path sequence number guessing attacks, and its appendix analyses the blind connection-spoofing attack. No narrower security topic names this subject exactly, so the general tag fits. Quote (Abstract): "the chances of an off-path attacker guessing the sequence numbers in use by a target connection are reduced"

### RFC6583 (2012) Operational Neighbor Discovery Problems

Before: neighbor discovery  
After: neighbor discovery, security

The document analyses a denial-of-service vulnerability in IPv6 Neighbor Discovery, caused by scanning /64 subnets, and gives operational mitigations and implementor defences. That is attack analysis and defence for one protocol, so it counts as security. The neighbor discovery tag sits under IPv6, not under security.

- add **security** (primary): The document exists to describe a DoS attack on Neighbor Discovery and the mitigations against it (filtering, subnet sizing, queue prioritisation). The attack is not necessarily distributed, so the general 'security' topic fits better than 'DDoS'. Quote (Abstract): "vulnerable to deliberate or accidental denial of service (DoS)"

### RFC6618 (2012) Mobile IPv6 Security Framework Using Transport Layer Security for Communication between the Mobile Node and Home Agent

Before: Mobile IPv6  
After: Mobile IPv6, security

RFC 6618 exists to define an alternative security framework for Mobile IPv6. It covers TLS-based bootstrapping of MN-HA security associations and keys, and integrity and confidentiality protection of signaling and data. The only tag it carries, Mobile IPv6, places it under no security topic.

- add **security** (primary): The whole document defines how Mobile IPv6 MN-HA signaling and data are authenticated, keyed and protected. Several narrower topics fit (authentication, key management), so the general tag is used. Quote (1. Introduction): "This document proposes an alternate security framework for Mobile IPv6 and Dual-Stack Mobile IPv6"

### RFC6622 (2012) Integrity Check Value and Timestamp TLV Definitions for Mobile Ad Hoc Networks (MANETs)

Before: MANET  
After: MANET, security

RFC 6622 exists to define integrity check value (digital signature/MAC) TLVs and timestamps for MANET packets, messages and addresses, which is a security mechanism for a protocol format. Its only tag, MANET, sits under routing and not under any security topic, so a security tag is needed.

- add **security** (primary): The whole document defines integrity and authentication TLVs, an ICV framework, and hash and cryptographic function registries for MANET routing protocol security extensions. The narrower topic 'authentication' does not name its subject exactly, since it also covers timestamps, mutable-field handling and key identifiers, so 'security' is the fit. Quote (Abstract): "general and flexible TLVs for representing cryptographic Integrity Check Values (ICVs) (i.e., digital signatures or Message Authentication Codes (MACs))"

### RFC6704 (2012) Forcerenew Nonce Authentication

Before: DHCP  
After: DHCP, authentication

RFC 6704 exists to define an authentication protocol (a nonce with an HMAC-MD5 digest) for DHCPv4 FORCERENEW messages, to stop off-network attackers and malicious servers. That is a security mechanism for one protocol. The only tag it carries, DHCP, sits under no security topic, so I'm adding the narrower topic "authentication".

- add **authentication** (primary): The whole document defines how a server authenticates FORCERENEW messages using a nonce and an HMAC, in place of out-of-band keys. Authentication is the exact narrower subject. Quote (1. Introduction): "create a new authentication protocol for DHCPv4 FORCERENEW"

### RFC6708 (2012) Application-Layer Traffic Optimization (ALTO) Requirements

Before: ALTO  
After: ALTO, security

RFC 6708 is mainly ALTO requirements, but Section 3.3 sets security and privacy requirements (AR-40 to AR-46: authentication, encryption, privacy, DoS protection). Section 5.2 classifies information-disclosure threats and countermeasures. That is a substantial part of the body, and the ALTO tag places the RFC under no security topic.

- add **security** (secondary): The document gives a threat classification of information-disclosure scenarios for ALTO. It also sets security requirements for authentication, encryption and DoS protection (Section 3.3). Several narrower topics fit, so the general tag applies. Quote (5.2 Information Disclosure Scenarios): "The unwanted disclosure of information is one key concern related to ALTO."

### RFC6720 (2012) The Generalized TTL Security Mechanism (GTSM) for the Label Distribution Protocol (LDP)

Before: LDP  
After: LDP, security

RFC 6720 defines GTSM (TTL=255 verification) for LDP, a defence against off-link CPU-utilization attacks with a negotiated G flag. It is about the security of one protocol, and the only tag it carries, LDP, sits under no security topic.

- add **security** (primary): The document exists to add a TTL-based defence against forged-packet attacks to LDP peering sessions. No narrower security topic fits it exactly, so the general security tag applies. Quote (Abstract): "protecting the router's IP control plane from CPU utilization-based attacks"

### RFC6753 (2012) A Location Dereference Protocol Using HTTP-Enabled Location Delivery (HELD)

Before: HELD  
After: HELD, security

The document carries only HELD, which sits under no security topic. Beyond profiling HELD, a substantial part of the body (Section 4, Authorization Models; Section 3's mandatory TLS and server authentication; Appendix A's security requirements) defines how access to dereferenced location is secured. Authorization, authentication and privacy all fit, so the general tag applies.

- add **security** (secondary): A whole section sets out authorization by possession versus access control for location URIs. Section 3 mandates TLS with authenticated servers. Several narrower topics fit equally, so the general tag is used. Quote (4. Authorization Models): "two extreme types of authorization models for dereferencing with HELD URIs"

### RFC6946 (2013) Processing of IPv6 "Atomic" Fragments

Before: IPv6  
After: IPv6, security

The abstract and Sections 3 and 4 describe a fragmentation-based attack on IPv6 hosts, triggered by forged ICMPv6 Packet Too Big messages. They then change reassembly rules to remove that attack vector. That is a defence against an attack on a protocol, so the document is about security. The IPv6 tag places it under no security topic.

- add **security** (primary): The document analyses how atomic fragments enable fragmentation-based attacks and updates RFC 2460 and RFC 5722 to defend against them. It exists to close an attack vector, so security is a primary subject. Quote (Abstract): "thus completely eliminating the aforementioned attack vector"

### RFC6978 (2013) A TCP Authentication Option Extension for NAT Traversal

Before: TCP, NAT  
After: TCP, NAT, authentication

RFC 6978 extends the TCP Authentication Option (TCP-AO), changing the data used to compute traffic keys and MACs so authenticated segments survive NAT. That is a security mechanism extension, which is about security. Neither TCP nor NAT places it under a security topic.

- add **authentication** (primary): The whole document modifies how TCP-AO traffic keys and MACs are computed (localNAT/remoteNAT flags) so segment authentication works through NATs. Authentication is the narrower security topic that names its subject exactly. Quote (3. Background): "TCP-AO generates traffic keys that are specific to a socket pair"

### RFC7166 (2014) Supporting Authentication Trailer for OSPFv3

Before: OSPFv3  
After: OSPFv3, authentication

RFC 7166 exists to define an HMAC-SHA authentication mechanism (the Authentication Trailer, SA IDs, replay-protecting sequence numbers) for OSPFv3. That is a security mechanism for one protocol, and the OSPFv3 tag places the document under no security topic. "authentication" names the subject exactly.

- add **authentication** (primary): The whole document specifies cryptographic authentication for OSPFv3 packets: the trailer format, the security association, HMAC-SHA procedures and replay protection. Authentication is its exact subject. Quote (Abstract): "an alternative mechanism to authenticate OSPFv3 protocol packets"

### RFC7182 (2014) Integrity Check Value and Timestamp TLV Definitions for Mobile Ad Hoc Networks (MANETs)

Before: MANET  
After: MANET, security

RFC 7182 defines integrity check value and timestamp TLVs, with an ICV built from a cryptographic function and a hash function. They add integrity protection to MANET packets, messages and address blocks, so the document is about a security mechanism. Its only tag, MANET, sits under routing and places it under no security topic.

- add **security** (primary): The document's main subject is a security mechanism: cryptographic ICVs and timestamps that protect MANET routing protocol packets and messages. Integrity is not exactly authentication, so the general 'security' tag fits better than a narrower topic. Quote (Abstract): "general and flexible TLVs for representing cryptographic Integrity Check Values (ICVs) and timestamps"

### RFC7199 (2014) Location Configuration Extensions for Policy Management

Before: HELD, geolocation  
After: HELD, geolocation, security

The document defines how a host inspects, replaces and deletes the authorization (privacy) policy that controls access to its location URIs. It also spends Section 7 on access control and shared-secret handling for policy URIs. That is a security and access-control mechanism, and neither HELD nor geolocation places it under security. Authorization and privacy fit about equally well, so I used the general tag.

- add **security** (primary): The document defines a mechanism for hosts to view and set the access-control and privacy policy protecting location URIs, with policy URIs acting as shared secrets. Authorization and privacy both fit, so the general security tag applies. Quote (3. Policy URIs): "policy documents that tell a Location Server how it should protect the associated location resource"

### RFC7235 (2014) Hypertext Transfer Protocol (HTTP/1.1): Authentication

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 7235 exists to define the HTTP authentication framework (challenges, credentials, realms, 401/407, Authorization headers), which is an authentication mechanism for a protocol. The only tag it carries, HTTP authentication, sits under web > HTTP and so under no security topic. Per the ruling, "authentication" is the narrower security topic that names its subject exactly.

- add **authentication** (primary): The whole document defines an authentication framework for HTTP, which is its main subject. This places it under security via the authentication topic, which the HTTP authentication tag does not. Quote (2.1. Challenge and Response): "HTTP provides a simple challenge-response authentication framework"

### RFC7376 (2014) Problems with Session Traversal Utilities for NAT (STUN) Long-Term Authentication for Traversal Using Relays around NAT (TURN)

Before: TURN, STUN  
After: TURN, STUN, authentication

RFC 7376 is a problem analysis of STUN long-term credential authentication for TURN: offline password guessing, MD5 storage, privacy leakage, lack of hash agility. That is a security and attack analysis of one protocol's authentication, and neither TURN nor STUN places it under any security topic. It is about authentication specifically, which is the narrower topic that names its subject exactly.

- add **authentication** (primary): The whole document analyses the weaknesses of the long-term credential authentication mechanism, intended as the basis for stronger authentication. Authentication is the narrower security topic that names its subject exactly. Quote (1. Introduction): "This document focuses on listing security problems and practical problems with current STUN authentication for TURN"

### RFC7378 (2014) Trustworthy Location

Before: emergency services, geolocation  
After: emergency services, geolocation, security

RFC 7378 is a threat analysis (Section 2: adversary model, place shifting, time shifting, location theft, identity spoofing). It also reviews mitigations (signed location-by-value, location-by-reference, proxy-added location) for conveying location in emergency calls. Neither current tag places it under security.

- add **security** (primary): The main body is a threat model and a review of mitigations for spoofed or stolen location information. That is a threat analysis, so it belongs under security. No single narrower topic names it exactly. Quote (Abstract): "This document describes threats to conveying location, particularly for emergency calls, and describes techniques that improve the reliability and security of location information."

### RFC7384 (2014) Security Requirements of Time Protocols in Packet Switched Networks

Before: time synchronization, NTP, PTP  
After: time synchronization, NTP, PTP, security

RFC 7384 is a threat model, threat analysis and set of security requirements for time protocols (PTP and NTP), so its main subject is security. None of its current tags (time synchronization, NTP, PTP) is under security, so it needs a security tag.

- add **security** (primary): The document exists to give a threat model, threat analysis (Section 3) and security requirements (Section 5) for time protocols. No single narrower security topic (authentication, DDoS and so on) names its subject exactly, so the general tag fits. Quote (Abstract): "This document defines a set of security requirements for time protocols, focusing on the Precision Time Protocol (PTP) and the Network Time Protocol (NTP)."

### RFC7397 (2014) Report from the Smart Object Security Workshop

Before: IoT, workshop reports  
After: IoT, workshop reports, security

RFC 7397 is a workshop report whose whole subject is smart object security: requirements and threats, security implementation experience, authorization and credential provisioning. Its tags (IoT, workshop reports) place it under no security topic, so "security" is added.

- add **security** (primary): The report exists to summarise security threats, requirements, implementation experience and credential provisioning for smart objects. Several narrower topics (authorization, key management, authentication) fit, so the general tag is used. Quote (1. Introduction): "The workshop on 'Smart Object Security' was organized to bring together various disconnected discussions about smart object security"

### RFC7413 (2014) TCP Fast Open

Before: TCP  
After: TCP, security

RFC 7413 is mainly a performance extension, but a substantial part of its body is a defence against attack. The server-generated Fast Open cookie authenticates clients to mitigate spoofed-SYN floods and amplified reflection (Sections 1, 2.2, 4.1, 5, 7.3). TCP places it under no security topic, so it needs a security tag.

- add **security** (secondary): The cookie mechanism, which is the core of the protocol, defends against SYN floods with spoofed addresses and amplified reflection attacks. Sections 2.2 and 5 analyse these vulnerabilities and mitigations at length. Security is a substantial part of the document but not its sole purpose, so the role is secondary. Quote (1. Introduction): "At the core of TFO is a security cookie used by the server side to authenticate a client initiating a TFO connection."

### RFC7430 (2015) Analysis of Residual Threats and Possible Fixes for Multipath TCP (MPTCP)

Before: MPTCP  
After: MPTCP, security

RFC 7430 is a vulnerability and threat analysis of MPTCP (RFC 6824). Its body describes attacks such as ADD_ADDR hijack, MP_JOIN DoS and SYN flood amplification, and proposes fixes. The MPTCP tag sits under transport > TCP, which is not under any security topic, so security must be added.

- add **security** (primary): The whole document is a threat and attack analysis of MPTCP with proposed security enhancements. Several narrower topics fit (DDoS, authentication), so the general security tag is the right one. Quote (1. Introduction): "This document complements RFC 6181 with a vulnerability analysis of the mechanisms specified in RFC 6824."

### RFC7486 (2015) HTTP Origin-Bound Authentication (HOBA)

Before: HOBA  
After: HOBA, authentication

RFC 7486 defines HOBA, a digital-signature authentication mechanism for HTTP that replaces passwords. That is a security mechanism for a protocol. The HOBA tag sits under web > HTTP > HTTP authentication, which is not under any security topic, so a reader browsing security would not find it.

- add **authentication** (primary): The document exists to define a challenge-response authentication scheme using per-origin client key pairs. Authentication is the narrower security topic that names its subject exactly. Quote (Abstract): "HTTP Origin-Bound Authentication (HOBA) is a digital-signature-based design for an HTTP authentication method."

### RFC7589 (2015) Using the NETCONF Protocol over Transport Layer Security (TLS) with Mutual X.509 Authentication

Before: NETCONF, transport mapping  
After: NETCONF, transport mapping, security

The RFC exists to secure NETCONF. It specifies mutual X.509 authentication, certificate validation, server and client identity checks, derivation of NETCONF usernames from certificates, and cipher suite requirements. Its two current tags, NETCONF and transport mapping, place it under no security topic, and the TLS and X.509 tags were removed earlier.

- add **security** (primary): The document defines the authentication and confidentiality mechanism for NETCONF, including certificate validation and the mapping from certificates to NETCONF usernames (Sections 5-8). Authentication and encryption both apply, so the general 'security' tag fits better than a narrower topic. Quote (Abstract): "This document describes how to use the Transport Layer Security (TLS) protocol with mutual X.509 authentication to secure the exchange of NETCONF messages."

### RFC7615 (2015) HTTP Authentication-Info and Proxy-Authentication-Info Response Header Fields

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 7615 defines the Authentication-Info and Proxy-Authentication-Info header fields, an extension of HTTP authentication that carries data back once credentials are accepted (for example Digest server authentication). That is an authentication mechanism, so it is about security. HTTP authentication sits under web > HTTP and has no security ancestor, so the document reaches no security topic.

- add **authentication** (primary): The whole document defines authentication-related header fields, including the server's finalization message for authentication. Authentication is the narrowest security topic that names the subject, and the document exists to specify this authentication mechanism. Quote (3. The Authentication-Info Response Header Field): "HTTP authentication schemes can use the Authentication-Info response header field to communicate information after the client's authentication credentials have been accepted."

### RFC7616 (2015) HTTP Digest Access Authentication

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 7616 defines the HTTP Digest challenge-response authentication scheme. Its main body covers the response computation, username hashing, nonce handling and a long list of attacks and countermeasures, so it is about security. Its only tag, HTTP authentication, sits under web > HTTP and has no security ancestor.

- add **authentication** (primary): The document exists to specify an authentication mechanism for HTTP. 'authentication' is the narrower security topic that names this subject exactly, and it places the RFC under security. Quote (Abstract): "This document defines the HTTP Digest Authentication scheme that can be used with the HTTP authentication mechanism."

### RFC7617 (2015) The 'Basic' HTTP Authentication Scheme

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 7617 defines the Basic user-id/password authentication scheme for HTTP, which is a security mechanism for a protocol. Its only tag, HTTP authentication, sits under web > HTTP and so reaches no security topic. Under the ruling, the security of one protocol counts, so "authentication" is added.

- add **authentication** (primary): The whole document specifies a user authentication mechanism for HTTP: challenge and credential syntax, charset handling and credential reuse. "authentication" is the narrower security topic that names its subject exactly. Quote (Abstract): "This document defines the "Basic" Hypertext Transfer Protocol (HTTP) authentication scheme"

### RFC7652 (2015) Port Control Protocol (PCP) Authentication Mechanism

Before: PCP  
After: PCP, authentication

RFC 7652 is a security mechanism for PCP. It adds EAP-based client authentication, transport-key derivation, and integrity protection and data origin authentication for PCP messages (AUTHENTICATION opcode, AUTHENTICATION_TAG option, downgrade-attack detection). The only tag it carries, PCP, sits under internet layer > NAT, so no security topic covers it.

- add **authentication** (primary): The document exists to authenticate PCP clients and to provide integrity protection and data origin authentication for PCP messages. 'authentication' names that subject exactly. It is primary because the whole document specifies this mechanism. Quote (1. Introduction): "This document defines a PCP security extension that enables PCP servers to authenticate their clients with the Extensible Authentication Protocol (EAP)."

### RFC7739 (2016) Security Implications of Predictable Fragment Identification Values

Before: IPv6  
After: IPv6, security

RFC 7739 is an analysis of the security implications of predictable IPv6 fragment Identification values (attacks such as stealth port scans, DoS and data injection) and gives mitigation algorithms. That is a vulnerability and attack analysis with defences, so it is about security. The IPv6 tag places it under no security topic.

- add **security** (primary): The document exists to analyse attacks enabled by predictable fragment IDs and to give mitigations. Several narrower security topics could fit, so the general "security" tag is used. Quote (Abstract): "This document analyzes the security implications of predictable Identification values, and provides implementation guidance for setting the Identification field of the Fragment Header"

### RFC7744 (2016) Use Cases for Authentication and Authorization in Constrained Environments

Before: ACE, IoT  
After: ACE, IoT, security

RFC 7744 is a use-case document whose stated purpose is to identify authentication and authorization problems for constrained devices. Each use case ends with a summary of authorization problems, and Section 3 draws security guidelines from them. Neither ACE nor IoT places it under security, and authentication and authorization fit equally, so "security" is the tag to add.

- add **security** (primary): The document exists to identify authentication, authorization, integrity and confidentiality problems for constrained devices. Both authentication and authorization fit, so the general security tag is used. Quote (Abstract): "This document includes a collection of representative use cases for authentication and authorization in constrained environments."

### RFC7804 (2016) Salted Challenge Response HTTP Authentication Mechanism

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 7804 defines a salted challenge-response authentication mechanism for HTTP (SCRAM-SHA-256 and SCRAM-SHA-1), with mutual authentication and reauthentication. That is a security mechanism for a protocol. The current tag, HTTP authentication, sits under web > HTTP and not under any security topic, so a reader browsing authentication would not find it.

- add **authentication** (primary): The whole document specifies a challenge-response authentication mechanism, with mutual authentication and stored-credential protections. Authentication is the single narrower security topic that names its subject exactly. Quote (1. Introduction): "This specification describes a family of authentication mechanisms called the Salted Challenge Response Authentication Mechanism (SCRAM)"

### RFC7858 (2016) Specification for DNS over Transport Layer Security (TLS)

Before: DoT  
After: DoT, privacy

RFC 7858 specifies TLS encryption and server authentication (opportunistic and key-pinned profiles) for DNS to stop eavesdropping and on-path tampering. That is a security mechanism for a protocol, but DoT sits under naming > DNS > DNS privacy, with no security ancestor. Privacy is the one narrower security topic that names its subject exactly.

- add **privacy** (primary): The document exists to add confidentiality, and so privacy, to DNS traffic. It defines privacy profiles, so a reader browsing privacy would expect to find it. Quote (Abstract): "This document describes the use of Transport Layer Security (TLS) to provide privacy for DNS."

### RFC7873 (2016) Domain Name System (DNS) Cookies

Before: EDNS, DNS  
After: EDNS, DNS, security

RFC 7873 defines the DNS COOKIE option as a transaction-security mechanism against off-path denial-of-service, amplification and cache-poisoning attacks. Section 2 is a threat analysis and Sections 4-6 specify the mechanism. EDNS and DNS place it under no security topic. It fits both DDoS and authentication, so the general "security" tag applies.

- add **security** (primary): The whole document specifies a security mechanism for DNS and analyses the threats it addresses (DoS, amplification, cache poisoning). Both DDoS and authentication fit, so the general tag is used. Quote (Abstract): "lightweight DNS transaction security mechanism"

### RFC8046 (2017) Host Mobility with the Host Identity Protocol

Before: HIP, IP mobility  
After: HIP, IP mobility, security

RFC 8046 is mainly a mobility extension, but a substantial part of its body is a defence against redirection-based flooding: mandatory address verification (3.3.1, 5.4) and Credit-Based Authorization with credit aging (3.3.2, 5.6). Neither HIP nor IP mobility places it under security, so I add security as secondary.

- add **security** (secondary): The document specifies address verification and credit-based authorization to stop redirection-based flooding and amplification attacks, a substantial part of the body beyond Security Considerations. Several narrower topics fit (authentication, DDoS), so the general tag is used. Quote (3.3.2 Credit-Based Authorization): "CBA prevents amplifications"

### RFC8053 (2017) HTTP Authentication Extensions for Interactive Clients

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 8053 extends the HTTP authentication framework with optional authentication, logout, timeout and username controls. Its stated aim is to allow secure authentication handled jointly by servers and user agents. That is an authentication mechanism for a protocol. The current HTTP authentication tag sits under web > HTTP, so the document reaches no security topic.

- add **authentication** (primary): The whole document defines authentication extensions (Optional-WWW-Authenticate, Authentication-Control) for HTTP. Authentication is the narrowest security topic that names the subject exactly. Quote (Abstract): "This document specifies extensions for the HTTP authentication framework for interactive clients."

### RFC8061 (2017) Locator/ID Separation Protocol (LISP) Data-Plane Confidentiality

Before: LISP  
After: LISP, security

RFC 8061 exists to add confidentiality and integrity to the LISP data plane, with DH key exchange, cipher suites, KDF and rekeying. That is a security mechanism for one protocol, and the LISP tag places it under no security topic.

- add **security** (primary): The whole document defines an encryption and key-exchange mechanism for LISP, so it is about security. No single narrower topic names it exactly: it covers confidentiality, authenticated encryption and key exchange, so the general tag is used. Quote (1. Introduction): "This document describes a mechanism for encrypting LISP-encapsulated traffic."

### RFC8076 (2017) A Usage for Shared Resources in RELOAD (ShaRe)

Before: P2PSIP  
After: P2PSIP, authorization

RFC 8076 is mostly an access-control mechanism for RELOAD. It defines an ACL Kind with hierarchical trust delegation, grant, revoke and validation procedures, and the USER-CHAIN-ACL access policy. The P2PSIP tag places it under no security topic, and "authorization" names the subject exactly.

- add **authorization** (primary): The document defines who may write a shared Resource: ACL trust delegation, revocation, validation and a new USER-CHAIN-ACL access policy. That is authorization and access control added to RELOAD. Quote (Abstract): "Access in ShaRe is controlled by a hierarchical trust delegation scheme maintained within an access list."

### RFC8116 (2017) Security Threats to the Optimized Link State Routing Protocol Version 2 (OLSRv2)

Before: OLSR  
After: OLSR, security

RFC 8116 is a threat and attack analysis of OLSRv2 (jittering, hop-count, wormhole, sequence-number, indirect jamming, identity and link spoofing). It also assesses how the RFC 7183 integrity mechanism mitigates them. The OLSR tag sits under routing > MANET, so nothing places it under security.

- add **security** (primary): The whole document is a threat analysis of one routing protocol and of its mitigations. No narrower security topic names that subject exactly, so the general tag fits. Quote (1. Introduction): "this document analyzes OLSRv2 in order to understand its inherent vulnerabilities and resilience."

### RFC8241 (2017) Interface to the Routing System (I2RS) Security-Related Requirements

Before: I2RS  
After: I2RS, security

RFC 8241 is wholly about security requirements (SEC-REQ-01 to 22) for the I2RS protocol: authentication, integrity, confidentiality, key management and role-based access control. The I2RS tag sits under network management, not under any security topic, so security must be added.

- add **security** (primary): The whole document defines security requirements for I2RS: peer authentication, secure transport, integrity, key management and role-based access control. Several narrower topics (authentication, authorization, privacy) fit, so the general tag is used. Quote (Abstract): "This document presents security-related requirements for the Interface to the Routing System (I2RS) protocol"

### RFC8292 (2017) Voluntary Application Server Identification (VAPID) for Web Push

Before: web push, HTTP authentication  
After: web push, HTTP authentication, authentication

RFC 8292 defines an authentication mechanism for Web Push: ES256-signed JWTs identify the application server, and subscriptions can be restricted to one server's key. It is about securing a protocol, but neither current tag (web push, HTTP authentication) sits under security.

- add **authentication** (primary): The document defines the "vapid" scheme, in which application servers authenticate to a push service with signed tokens, and it adds subscription restriction. "authentication" names the subject more exactly than "security". Quote (Abstract): "allows a client to include its identity in a signed token with requests that it makes"

### RFC8315 (2018) Cancel-Locks in Netnews Articles

Before: Netnews  
After: Netnews, authentication

RFC 8315 defines Cancel-Lock and Cancel-Key, a hashed-secret mechanism that authenticates cancel and supersede requests for Netnews articles. That is a security mechanism added to a protocol, and it is the document's whole subject. Netnews sits under messaging, so no current tag places the document under security.

- add **authentication** (primary): The document exists to add authentication of article withdrawal (cancel/supersede) to Netnews, using hashed secrets. Authentication is the narrower security topic that names its subject exactly. Quote (Abstract): "This document defines an extension to the Netnews Article Format that may be used to authenticate the withdrawal of existing articles."

### RFC8467 (2018) Padding Policies for Extension Mechanisms for DNS (EDNS(0))

Before: EDNS, DNS privacy  
After: EDNS, DNS privacy, privacy

RFC 8467 exists to defend encrypted DNS against size-based correlation attacks. It compares padding policies by "cost to attacker" and "cost to defender". Its current tags (EDNS, DNS privacy) sit under naming, not under security, so a security-topic reader would not find it.

- add **privacy** (primary): The document is about padding policies that protect against traffic-analysis and correlation attacks, which is a privacy and confidentiality defence. "privacy" names that subject exactly and places the document under security. Quote (1. Introduction): "hampering size-based correlation of encrypted DNS messages"

### RFC8482 (2019) Providing Minimal-Sized Responses to DNS Queries That Have QTYPE=ANY

Before: DNS  
After: DNS, DDoS

RFC 8482 defines minimal responses to QTYPE=ANY queries, and a main motivation is defence against reflection and amplification attacks (Section 2). The Security Considerations repeat this. The carried DNS tag places it under no security topic, so I add DDoS as secondary, since the document is mainly about response behaviour.

- add **DDoS** (secondary): The minimal-response mechanisms are a defence against spoofed-source UDP amplification and reflection attacks, which is DDoS mitigation. Amplification is one of several motivations, so the role is secondary. Quote (2. Motivations for Use of ANY Queries): "Having the ability to return small responses to such queries makes DNS servers less attractive amplifiers."

### RFC8547 (2019) TCP-ENO: Encryption Negotiation Option

Before: TCP  
After: TCP, security

RFC 8547 defines a TCP option for negotiating encryption of TCP connections. It also specifies a negotiation transcript to defend against tampering and security requirements for TEPs (authenticated encryption, forward secrecy, session IDs). That is a security mechanism for one protocol, and the TCP tag places it under no security topic.

- add **security** (primary): The document exists to add encryption negotiation to TCP. It defines a transcript to defend against attacks on the negotiation and mandatory security properties for TEPs. No narrower security topic names this exactly. Quote (Abstract): "providing out-of-band, fully backward-compatible negotiation of encryption"

### RFC8572 (2019) Secure Zero Touch Provisioning (SZTP)

Before: autonomic networking, DHCP  
After: autonomic networking, DHCP, security

SZTP defines how a factory-default device authenticates bootstrap servers and validates signed, encrypted artifacts (ownership voucher, owner certificate, conveyed information) using a trust-state algorithm (Sections 3, 5.3, 5.4). That is a substantial security mechanism in the body, not just Security Considerations. Neither carried tag (autonomic networking, DHCP) places it under security.

- add **security** (secondary): Large parts of the body define the trust model: signed and encrypted artifacts, ownership voucher and owner certificate validation, and trusted versus untrusted bootstrap servers. Several narrower topics fit (authentication, privacy), so the general tag applies. The document also specifies a full provisioning protocol, so the role is secondary. Quote (1. Introduction): "enabling devices to securely obtain bootstrapping data"

### RFC8747 (2020) Proof-of-Possession Key Semantics for CBOR Web Tokens (CWTs)

Before: ACE  
After: ACE, security

RFC 8747 defines the "cnf" confirmation claim, a proof-of-possession mechanism for CWTs. Its whole body concerns how a presenter's key is bound to a token and confirmed by the recipient, which is a security mechanism. The only tag it carries, ACE, sits under IoT and so places the document under no security topic.

- add **security** (primary): The document specifies a proof-of-possession (holder-of-key) mechanism for CWTs, including asymmetric, encrypted symmetric and key-ID key representations. authentication, authorization and other narrower security topics fit about equally, so the general tag is used. Quote (3. Representations for Proof-of-Possession Keys): "the recipient can cryptographically confirm that the presenter has possession of that key"

### RFC8807 (2020) Login Security Extension for the Extensible Provisioning Protocol (EPP)

Before: EPP  
After: EPP, security

RFC 8807 exists to add security features to the EPP login command: passwords longer than 16 characters and a list of login security events (password and certificate expiry, insecure TLS cipher or protocol). The EPP tag sits under domain registration and places it under no security topic, so "security" is added.

- add **security** (primary): The whole extension is a security mechanism for EPP login: longer passwords and security event reporting. Authentication and security-event reporting both feature, so no single narrower topic fits exactly. Quote (1. Introduction): "an Extensible Provisioning Protocol (EPP) extension for enhancing the security of the EPP login command"

### RFC8833 (2021) Application-Layer Protocol Negotiation (ALPN) for WebRTC

Before: WebRTC  
After: WebRTC, security

The "c-webrtc" label is a confidentiality option for WebRTC media. Section 3, "Media Confidentiality", is a substantial part of the body and sets out the browser-enforced isolation and the peers' promise. WebRTC's tag sits under no security topic, so security is missing.

- add **security** (secondary): Section 3 defines a confidentiality mechanism for WebRTC media, signalled by the c-webrtc label and enforced by the browser. That is a substantial part of the document. Several narrower topics could fit, so the general tag is used. Quote (3. Media Confidentiality): "A browser is required to enforce this confidentiality protection"

### RFC8915 (2020) Network Time Security for the Network Time Protocol

Before: NTP  
After: NTP, security

RFC 8915 specifies Network Time Security, a cryptographic security mechanism (NTS-KE plus AEAD-protected extension fields) for NTP. It is about the security of one protocol, and the NTP tag sits under time synchronization, not under any security topic, so security is added.

- add **security** (primary): The whole document defines authentication, integrity, confidentiality and replay protection for NTP. Several narrower topics (authentication, privacy, DDoS) fit, so the general security tag is used. Quote (1. Introduction): "a cryptographic security mechanism for network time synchronization"

### RFC8932 (2020) Recommendations for DNS Privacy Service Operators

Before: DNS privacy, DoT, DoH  
After: DNS privacy, DoT, DoH, privacy

RFC 8932 is a BCP of threat-and-mitigation guidance for operating DNS privacy services. Its sections cover on-the-wire, at-rest and onward data threats, server authentication and DoS defence. None of its current tags (DNS privacy, DoT, DoH) sits under security, and the subject is privacy, which is the narrower topic beneath security.

- add **privacy** (primary): The document analyses privacy threats (RFC 6973 and DNS-specific) and gives mitigations for resolver operators, plus a privacy statement framework. That is protocol privacy considerations, and the DNS privacy tag does not place it under security. Quote (Abstract): "operational, policy, and security considerations for DNS recursive resolver operators who choose to offer DNS privacy services"

### RFC8945 (2020) Secret Key Transaction Authentication for DNS (TSIG)

Before: DNS  
After: DNS, authentication

RFC 8945 specifies TSIG, a shared-secret MAC mechanism that authenticates DNS transactions (updates, responses, zone transfers). It also fixes a security flaw in the MAC and time check ordering. The only tag it carries is DNS, which sits under no security topic. Authentication names its subject exactly.

- add **authentication** (primary): The whole document defines an authentication mechanism for DNS messages: the TSIG RR, MAC computation, and key, MAC, time and truncation checks. A reader browsing authentication would expect it there. Quote (Abstract): "This document describes a protocol for transaction-level authentication using shared secrets and one-way hashing."

### RFC8959 (2021) The "secret-token" URI Scheme

Before: URI  
After: URI, security

The URI tag places the document under no security topic. The scheme exists only to counter accidental disclosure of bearer and authentication tokens. The Introduction is about security incidents, and the Abstract says it aids "identification of authentication tokens". That is a defence against credential leaks, not merely Security Considerations text.

- add **security** (primary): The document's whole purpose is a defence against accidental disclosure of bearer and API tokens. It covers several security topics (authentication tokens, leak detection), so the general "security" tag fits better than any narrower one. Quote (1. Introduction): "This specification registers the "secret-token" URI scheme to aid prevention of such accidental disclosures."

### RFC8995 (2021) Bootstrapping Remote Secure Key Infrastructure (BRSKI)

Before: BRSKI  
After: BRSKI, security

BRSKI defines mutual authentication and authorization between pledge and registrar, using IDevID certificates and MASA-signed vouchers. It also has a trust model (7.1), reduced-security modes (7) and key-compromise analysis (11.6). The only tag it carries sits under network management, so it is not listed under security.

- add **security** (secondary): The document specifies a security mechanism: voucher-based authentication and authorization of pledge and registrar, plus a trust model and reduced-security modes. This is a substantial part of the body, so a reader browsing security would expect it. Quote (1.2 Terminology): "Securely imprinting is a primary focus of this document"

### RFC9076 (2021) DNS Privacy Considerations

Before: DNS privacy, DNS  
After: DNS privacy, DNS, privacy

RFC 9076 is a privacy threat analysis of DNS. Its whole body covers risks in DNS data, on the wire and in servers, plus active attacks and surveillance. Neither current tag (DNS privacy, DNS) places it under security, so the narrower topic "privacy" fits.

- add **privacy** (primary): The document exists to analyse DNS privacy risks and threats (eavesdropping, resolver observation, re-identification, surveillance). That is a privacy threat model and sits under security. Quote (Abstract): "This document describes the privacy issues associated with the use of the DNS by Internet users."

### RFC9109 (2021) Network Time Protocol Version 4: Port Randomization

Before: NTP  
After: NTP, security

RFC 9109 exists to defend NTP against blind/off-path attacks (CVE-2019-11331) by randomizing client ports. That is a defence against an attack on a protocol, and the NTP tag places it under no security topic.

- add **security** (primary): The document's main subject is mitigating blind/off-path attacks on NTP via ephemeral port randomization. Several narrower security topics could fit, so the general tag is used. Quote (Abstract): "employing such a well-known port unnecessarily facilitates the ability of attackers to perform blind/off-path attacks"

### RFC9145 (2021) Integrity Protection for the Network Service Header (NSH) and Encryption of Sensitive Context Headers

Before: SFC  
After: SFC, security

RFC 9145 defines integrity protection (MAC#1/MAC#2 headers), replay protection and encryption of sensitive metadata for the NSH. That is a security mechanism for one protocol and is the whole subject. The only tag it carries, SFC, sits under routing, not under any security topic.

- add **security** (primary): The document exists to add integrity, replay protection and encryption to the NSH. It is a security mechanism for one protocol. Authentication, privacy and others each cover only part of it, so the general tag fits. Quote (Abstract): "This specification presents an optional method to add integrity protection directly to the Network Service Header (NSH) used for Service Function Chaining (SFC)."

### RFC9154 (2021) Extensible Provisioning Protocol (EPP) Secure Authorization Information for Transfer

Before: EPP  
After: EPP, security

RFC 9154 is a security practice for EPP transfer authorization information. It requires strong random values, short lifetimes, hashed and salted server storage, and no client storage (Sections 4.1-4.4). It raises "security, complexity, storage, and lifetime" issues in its abstract, so it is about EPP security. The EPP tag places it under no security topic.

- add **security** (primary): The document defines a practice to secure EPP transfer authorization information: strong random values, short TTL, and salted hash storage. Authentication and authorization both fit, so the general security tag applies. Quote (Abstract): "provides for secure authorization information that can safely be used for object transfers"

### RFC9156 (2021) DNS Query Name Minimisation to Improve Privacy

Before: DNS  
After: DNS, privacy

RFC 9156 specifies QNAME minimisation, a resolver technique whose stated purpose is DNS privacy: it reduces how much privacy-sensitive data goes to authoritative servers. Its title and abstract are about privacy, and Section 2.3 also covers a query-storm attack. The DNS tag puts it under no security topic, so I'm adding privacy.

- add **privacy** (primary): The whole document is a privacy mechanism for DNS resolution, following RFC 6973's data-minimisation principle. Privacy is the narrowest security topic that names its subject. Quote (2. Description of QNAME Minimisation): "minimise the amount of privacy-sensitive data sent from the DNS resolver to the authoritative name server"

### RFC9172 (2022) Bundle Protocol Security (BPSec)

Before: DTN  
After: DTN, security

RFC 9172 defines a security protocol for the Bundle Protocol, with integrity (BIB) and confidentiality (BCB) blocks, processing rules and a threat model. Its main subject is security, and the DTN tag places it under no security topic.

- add **security** (primary): The whole document specifies a security mechanism for bundles (BIB, BCB, security contexts), and it also gives a threat model. Several narrower topics (authentication, privacy) fit it only partly, so the general "security" tag is the right one. Quote (Abstract): "This document defines a security protocol providing data integrity and confidentiality services for the Bundle Protocol (BP)."

### RFC9175 (2022) Constrained Application Protocol (CoAP): Echo, Request-Tag, and Token Processing

Before: CoAP  
After: CoAP, security

RFC 9175 exists to add security mechanisms to CoAP: the Echo option for request freshness and amplification mitigation, Request-Tag for block-wise body integrity, and Token rules for secure request-response binding. The CoAP tag places it under no security topic. No single narrower topic fits all of this, so "security" is the right addition.

- add **security** (primary): The whole document defines CoAP options and processing rules that mitigate delay, replay, block-mixing, response-mismatch and amplification attacks. Freshness, integrity and amplification defence span several narrower topics, so the general tag applies. Quote (1. Introduction): "This document specifies security enhancements to CoAP."

### RFC9202 (2022) Datagram Transport Layer Security (DTLS) Profile for Authentication and Authorization for Constrained Environments (ACE)

Before: ACE  
After: ACE, security

RFC 9202 is a security profile: it defines client and server authentication and authorization over DTLS with proof-of-possession tokens, plus token update and expiry. The only tag it carries, ACE, sits under IoT and so places it under no security topic. Authentication and authorization fit equally well, so I'm adding the general "security" tag.

- add **security** (primary): The document exists to secure CoAP communication in constrained environments by authenticating and authorizing clients with DTLS and PoP access tokens. Authentication and authorization fit equally, so the general tag applies. Quote (Abstract): "allows constrained servers to delegate client authentication and authorization"

### RFC9235 (2022) TCP Authentication Option (TCP-AO) Test Vectors

Before: TCP  
After: TCP, authentication

The whole document is test vectors and a list of implementation errors for TCP-AO. TCP-AO is a TCP authentication mechanism, and the vectors cover its key derivation and MAC. The TCP tag places the RFC under no security topic, so a reader browsing authentication would miss it.

- add **authentication** (primary): The document exists to validate implementations of an authentication mechanism for TCP, covering its KDF and MAC. Authentication is the single narrower topic that names this subject. Quote (1. Introduction): "test vectors to validate the correct implementation of the TCP Authentication Option (TCP-AO)"

### RFC9303 (2022) Locator/ID Separation Protocol Security (LISP-SEC)

Before: LISP  
After: LISP, security

RFC 9303 specifies LISP-SEC, a security extension to the LISP mapping lookup. It adds origin authentication, integrity, anti-replay and EID-Prefix authorization, and it has its own threat model (Section 4). The LISP tag places it under no security topic, so it needs one. Several narrower topics fit equally, so the tag is "security".

- add **security** (primary): The whole document defines security mechanisms for LISP Map-Request/Map-Reply and gives a LISP-SEC threat model. It exists to secure LISP mapping lookups, and no single narrower security topic names its subject exactly. Quote (Abstract): "a set of security mechanisms that provides origin authentication, integrity, and anti-replay protection"

### RFC9353 (2023) IGP Extension for Path Computation Element Communication Protocol (PCEP) Security Capability Support in PCE Discovery (PCED)

Before: PCE, OSPF, IS-IS  
After: PCE, OSPF, IS-IS, security

The whole document defines how a PCE advertises its PCEP security capabilities (TCP-AO, PCEP over TLS) and the TCP-AO key identifiers a client needs before opening a secured session. That makes it about the security of one protocol. None of its current tags (PCE, OSPF, IS-IS) places it under security.

- add **security** (primary): The document exists to let clients discover PCEP security support (TCP-AO, TLS) and the TCP-AO key identifiers. This is a security-related extension for one protocol, so it belongs under security. Quote (1. Introduction): "lack a method to advertise PCEP security (e.g., TLS and TCP-AO) support capability"

### RFC9365 (2023) IPv6 Wireless Access in Vehicular Environments (IPWAVE): Problem Statement and Use Cases

Before: vehicular networking, neighbor discovery, IP mobility  
After: vehicular networking, neighbor discovery, IP mobility, security

The abstract names security and privacy as one of three areas of the gap analysis. Sections 6.1–6.3 analyse threats to IPv6 vehicular networking: ND flooding and spoofing, Sybil attacks, bogus mobility registrations and tracking. None of the current tags places the document under security. A narrower topic does not fit better, because the threats span authentication, privacy and DoS, so I added "security" as secondary.

- add **security** (secondary): Security and privacy are one of three stated subjects of the gap analysis, and Sections 6.1–6.3 give a substantial threat analysis for ND, mobility management and other threats in IPv6 vehicular networks. Because it is one of three areas and not the main subject, the role is secondary. Quote (Abstract): "as well as security and privacy"

### RFC9430 (2023) Extension of the Datagram Transport Layer Security (DTLS) Profile for Authentication and Authorization for Constrained Environments (ACE) to Transport Layer Security (TLS)

Before: ACE  
After: ACE, security

RFC 9430 extends the DTLS security profile of ACE so the Client and Resource Server can protect their channel with TLS as well as DTLS. It also sets rules for choosing between them. That is a security mechanism for a protocol, and the ACE tag places it under no security topic. Authentication and authorization fit equally well, so the general "security" tag is the right one.

- add **security** (primary): The document extends a transport-layer security profile (DTLS/TLS) used to establish the security association between ACE Client and Resource Server. It is about securing that channel. Authentication and authorization fit equally, so the general tag is used. Quote (Abstract): "by specifying that the profile applies to TLS as well as DTLS"

### RFC9431 (2023) Message Queuing Telemetry Transport (MQTT) and Transport Layer Security (TLS) Profile of Authentication and Authorization for Constrained Environments (ACE) Framework

Before: ACE  
After: ACE, security

RFC 9431 defines an authentication and authorization mechanism for MQTT. It uses PoP-bound OAuth tokens, a TLS-exporter or challenge/response PoP in the CONNECT/AUTH packets, and scope checks on PUBLISH and SUBSCRIBE. That is a security mechanism for one protocol, and the only tag it carries (ACE, under IoT) places it under no security topic.

- add **security** (primary): The whole document specifies authentication and authorization for MQTT clients and brokers. Authentication and authorization fit equally well as narrower topics, so the general 'security' tag is used. Quote (Abstract): "Proof-of-Possession keys, bound to OAuth 2.0 access tokens, are used to authenticate and authorize MQTT Clients."

### RFC9458 (2024) Oblivious HTTP

Before: oblivious HTTP  
After: oblivious HTTP, privacy

RFC 9458 defines an HPKE encryption layer and relay/gateway design for HTTP whose stated purpose is that servers cannot link requests to clients, which is a confidentiality and privacy mechanism. Its current tag sits only under web > HTTP, so it reaches no security topic. Privacy is the narrower topic that names its subject.

- add **privacy** (primary): The protocol exists to give request unlinkability and hide client identity, using encryption and a trusted relay. The Security and Privacy Considerations sections analyse its threat model. Quote (Abstract): "Oblivious HTTP allows a client to make multiple requests to an origin server without that server being able to link those requests to the client"

### RFC9523 (2024) A Secure Selection and Filtering Mechanism for the Network Time Protocol with Khronos

Before: NTP  
After: NTP, security

RFC 9523 exists to defend NTP clients against time-shifting attacks. It has a threat model (Section 5.1), attack detection and a security analysis, and its title says "Secure Selection and Filtering". NTP sits under time synchronization, not under any security topic, so security must be added.

- add **security** (primary): The document is a defence mechanism against time-shifting attacks on NTP clients. It includes a threat model, attack detection and a security analysis, so it is about the security of NTP. Quote (Abstract): "provides improved security against time-shifting attacks"

### RFC9539 (2024) Unilateral Opportunistic Deployment of Encrypted Recursive-to-Authoritative DNS

Before: DoT, DoQ, DNS privacy  
After: DoT, DoQ, DNS privacy, privacy

RFC 9539 exists to defend DNS query privacy against passive network monitors. It specifies opportunistic encryption, padding and SNI handling, and Appendix B covers defence against active attackers. All its tags (DoT, DoQ, DNS privacy) sit under naming > DNS, so none places it under security. Its subject is query privacy, so the narrower topic "privacy" fits exactly.

- add **privacy** (primary): The document's purpose is protecting query privacy from passive observers, including padding and SNI leakage guidance. This is the privacy subject beneath security, which no current tag reaches. Quote (Abstract): "defend DNS query privacy against a passive network monitor"

### RFC9575 (2024) DRIP Entity Tag (DET) Authentication Formats and Protocols for Broadcast Remote Identification (RID)

Before: DRIP, FEC  
After: DRIP, FEC, authentication

The document defines authentication message formats (Link, Wrapper, Manifest, Frame) with signatures and trust chains for Broadcast RID, and discusses replay attacks and trust assessment. That is a security mechanism for a protocol, and neither DRIP nor FEC places it under security. "authentication" is the one narrower topic that names its subject exactly.

- add **authentication** (primary): The document exists to specify authentication formats, namely signed endorsements, wrappers and manifests, so that Observers can verify the sender of Broadcast RID messages. It is about authentication of messages and senders. Quote (Abstract): "to verify that attached and recently detached messages were signed by the registered owner of the DRIP Entity Tag"

### RFC9729 (2025) The Concealed HTTP Authentication Scheme

Before: HTTP authentication  
After: HTTP authentication, authentication

RFC 9729 defines a new cryptographic, signature-based HTTP authentication scheme. It also covers non-probeable server handling and TLS requirements, so its main subject is a security mechanism. The only tag it carries, HTTP authentication, sits under web > HTTP and has no security ancestor, so "authentication" is added.

- add **authentication** (primary): The whole document specifies a client-authentication mechanism using signatures and TLS exporters. Authentication is the single narrower security topic that names its subject exactly. Quote (2. The Concealed HTTP Authentication Scheme): "This document defines the "Concealed" HTTP authentication scheme."

### RFC9770 (2025) Notification of Revoked Access Tokens in the Authentication and Authorization for Constrained Environments (ACE) Framework

Before: ACE  
After: ACE, authorization

RFC 9770 defines a revocation mechanism for ACE access tokens: a Token Revocation List, token hashes, and rules for expunging revoked tokens. It also has a substantial security analysis of attacks on token handling, so it is about the security of ACE. The ACE tag sits under IoT and not under any security topic.

- add **authorization** (primary): The whole document specifies how access tokens, which grant access, are revoked and how revocation is signalled to clients and resource servers. This is an authorization mechanism. No other single narrower security topic fits better. Quote (Abstract): "allows an authorization server to notify clients and resource servers (i.e., registered devices) about revoked access tokens"

### RFC9931 (2026) Security Considerations for Optimistic Protocol Transitions in HTTP/1.1

Before: HTTP, MASQUE  
After: HTTP, MASQUE, security

RFC 9931 is about security. It analyses request smuggling and parser exploits from optimistic HTTP/1.1 protocol transitions, and it adds mitigation requirements to RFC 9112 and RFC 9298. Neither HTTP nor MASQUE places it under a security topic.

- add **security** (primary): The document exists to analyse attacks (request smuggling, parser exploits) on HTTP/1.1 protocol transitions and to specify defences. No narrower security topic names that subject exactly. Quote (1. Overview): "This document discusses certain security considerations that arise when switching from HTTP/1.1 to a different protocol on the same connection."

### RFC9985 (2026) Optimizing Bidirectional Forwarding Detection (BFD) Authentication

Before: BFD, YANG  
After: BFD, YANG, authentication

RFC 9985 is an authentication mechanism for BFD: it splits BFD authentication into MCI and LCI modes, adds a new auth section format and periodic reauthentication, and the body argues about attack resistance. Neither BFD nor YANG places it under security, so a security-topic tag is needed. Authentication is the narrower topic that names its subject exactly.

- add **authentication** (primary): The whole document defines an optimized authentication scheme for BFD Control Packets, with new auth types and a periodic MCI reauthentication procedure. Its main subject is authentication, so a reader browsing authentication would expect it. Quote (Abstract): "partitions BFD Authentication into a more computationally intensive (MCI) mechanism that is applied to BFD significant changes"

## Kept

| RFC | Year | Tags | Why |
|---|---|---|---|
| RFC98 | 1971 | ARPANET, NCP, ASCII | RFC 98 (1971) specifies the network login mechanism: connection via the NCP Initial Connection Protocol, an ASCII character set and a transaction-block format for the login dialog. The dialog mentions names and passwords, but the document defines no authentication, integrity or confidentiality mechanism, threat model or attack defence, so it is not about security. |
| RFC129 | 1971 | NCP | RFC 129 (1971) compares four ways of structuring and assigning 32-bit socket identifiers for NCP connections. Security (confidence that the caller is the intended party) is one criterion used to compare the schemes. It does not define a security mechanism, threat model or defence, so the document is about socket naming rather than security. I am keeping the tags as they are. |
| RFC167 | 1971 | NCP | RFC 167 is about socket-number allocation conventions in the NCP. Accounting and access control come up only as the motive for a proposal that it recommends setting aside. It specifies no security mechanism, threat analysis or defence, so security is not a main subject. |
| RFC180 | 1971 | ARPANET, FTP | RFC 180 is a 1971 questionnaire collecting Host file system conventions (naming, directories, commands, internal representation) for the file transfer subcommittee. Access control is one of six requested items, but the document asks for descriptions of existing systems and defines no security mechanism, threat model or defence, so it is not about security. |
| RFC290 | 1972 | ARPANET | RFC 290 is a 1972 bibliography on computer networks and data sharing. Its "Data Security" section (E) has 16 of roughly 110 entries, one of seven areas. It lists general computer-security literature, not the security of a protocol, so I'm leaving the tags as they are. |
| RFC350 | 1972 | ARPANET | RFC 350 (1972) announces a change to login account names for UCSB's On-line System and lists site designations. Its subject is account administration and billing, not a security mechanism, threat analysis or defence, so security does not apply. |
| RFC426 | 1973 | Telnet, NCP | RFC 426 is about a reconnection mechanism for moving one end of a connection between hosts. Security appears only in a short "word about security" remark (6.D) and in an example about authentication hand-off, and neither is the main subject or a substantial part of the body. |
| RFC431 | 1972 | ARPANET | RFC 431 defines the Login and Logout commands for SMFS. They identify the user and set the account to bill, and the document says use of SMFS is not billed yet and the account number is arbitrary. This is accounting and identification, not an authentication or other security mechanism, and the text has no threat model or defence. |
| RFC491 | 1973 | FTP, ARPANET | RFC 491 (1973) argues whether FTP network mail should use a loginless mechanism or a shared free account (USER NETML / PASS NETML), and proposes an FTP FREE command. This is a login convention for mail, not a security mechanism, threat analysis or defence. Authentication and access control come up only as side arguments for explicit login, so I'm leaving the tags as they are. |
| RFC504 | 1973 | ARPANET | RFC 504 is a 1973 workshop announcement about automating resource sharing on the ARPANET. Security and access control is only one of seven afternoon discussion items, so security is not its main subject or a substantial part of the body. |
| RFC505 | 1973 | FTP | RFC 505 (1973) proposes an FTP POOL command, or a pull model, so a file can be delivered without the sender knowing the recipient's password. The problem is about access permissions, but the document is about delivering unsolicited files. It does not define an authentication, integrity or confidentiality mechanism, a threat analysis or an attack defence. The pool directory's protection against freeloading is incidental, so I'm leaving the tags as they are. |
| RFC518 | 1973 | ARPANET | RFC 518 (1973) is a directory of ARPANET host sites with contacts and how to obtain experimental or paid computer accounts. The "accounts" are administrative and billing arrangements. The document defines no security mechanism, threat analysis or defence, so it is not about security. |
| RFC532 | 1973 | FTP | RFC 532 describes an FTP server implementation's supported commands and deviations. USER/PASS login is for billing and accounting, and the document defines no security mechanism, threat analysis or defence. |
| RFC555 | 1973 | email, FTP | RFC 555 is a 1973 response to critiques of a whole mail protocol (RFC 524). Its main subjects are command termination, UULP subsystem structure, FTP use and minimum implementation subsets. The ID verification discussion is one ordinary part among many, so security is not a substantial part of the body. |
| RFC666 | 1974 | ARPANET, Telnet | RFC 666 specifies a common command language offered as a Telnet option. Security appears only in passing: the generic login and password handling, a note on concom responses, and the accounting and authentication motivation. No substantial part of the body defines a security mechanism, threat analysis or defence, so the document is not about security. |
| RFC697 | 1975 | FTP | RFC 697 is a 1975 proposal about Tenex "files only" directories. It would either let FTP logins reach them or add an optional password argument to CWD. It is a file-access convenience change in the FTP command set. It has no threat model, no attack defence and no security mechanism of its own, so it is not clearly about security and the FTP tag stays. |
| RFC789 | 1981 | ARPANET, routing architecture | RFC 789 is a case study of a 1980 ARPANET outage caused by hardware bit-dropping that corrupted routing update sequence numbers. It has no attacker, threat model or security mechanism, so it is about reliability and resource exhaustion rather than security. The word "vulnerabilities" in the title doesn't make it a security document, and the instructions say to keep the tags when in doubt. |
| RFC1017 | 1987 | internet architecture | RFC 1017 is a 1987 idea paper on the general requirements scientific research places on networks: connectivity, routing, interoperability and user services. Access Control and Privacy are short items in long lists of requirements. They don't make up a substantial part of the body, so security is not what the document is about. |
| RFC1067 | 1988 | SNMP | RFC 1067 specifies the whole SNMPv1 protocol: its PDUs, MIB instance naming, traps and ASN.1 definitions. Community names, access policies and the authenticationFailure trap are one ordinary part of that protocol. The document defines no security mechanism of its own, and it leaves authentication to an unspecified "authentication service" that may be trivial. |
| RFC1077 | 1988 | internet architecture, network management, QoS, X.500 | RFC 1077 (1988) is a research agenda for gigabit networking: architecture, switching, host interfaces, management and services. Security shows up in a short requirements section (2.6) and in scattered remarks, but no substantial part of the body is about securing a protocol, so the current tags stay. |
| RFC1102 | 1989 | routing architecture | RFC 1102 (1989) proposes an architecture for policy-based inter-domain routing: Policy Terms, cost recovery, gateway selection, Policy Servers and flow setup. Its Section 10, "Security", is about a page and a half of 22 and covers sealing Policy Routes against resource theft. That is a side concern of the proposal, not a substantial part of its main body, so security is not added. |
| RFC1157 | 1990 | SNMP | RFC 1157 specifies the whole SNMPv1 protocol (PDUs, MIB references, traps). Security is an ordinary part: it has a community-based access model and a placeholder authentication service, and its Security Considerations say "Security issues are not discussed in this memo." No substantial part of the body defines a security mechanism, so the concern does not apply. |
| RFC1246 | 1991 | OSPF | RFC 1246 is an experience report on OSPF V2 (interoperability tests, deployments, simulation, MIB summary). Its authentication summary in Section 4.0 is about one page and restates the OSPF specification, so it is not a substantial part of the body, and the Security Considerations section only points to it. |
| RFC1259 | 1991 | internet governance | RFC 1259 (1991) is a policy essay on competition, open platforms, pricing, standards and common carriage for the NREN and the National Public Network. Only the short section VII, "Protect Personal Privacy", touches security, and it is one of seven recommendations. It does not define or analyse a security mechanism or threat model, and the Security Considerations section says security is not discussed. The document is not substantially about security, so I left the tags unchanged. |
| RFC1262 | 1991 | performance measurement | RFC 1262 is IAB guidance on conducting Internet measurement with minimal impact, notifying providers, and protecting privacy. It defines no security mechanism, threat model or attack defence. Its security content is the advice to tell CERT so benign measurement isn't mistaken for an intrusion, which is peripheral to the main subject. |
| RFC1460 | 1993 | POP3 | RFC 1460 specifies the whole POP3 protocol: states, commands, message format and the split-UA model. The optional APOP command (MD5 digest authentication) takes about a page and a half of a 17-page body and is one command among many. Security is otherwise limited to a short Security Considerations section, so this is a whole-protocol specification, and doubt favours leaving the tags as they are. |
| RFC1529 | 1993 | fax | RFC 1529 is about administrative policies for tpc.int remote printer servers (resource recovery, audit logging, denial of access). The "Auditing and Security" section is only a small part of the body, and the Security Considerations section says security issues are not discussed, so security is not a substantial subject of the document. |
| RFC1548 | 1993 | PPP | RFC 1548 is the core PPP specification (encapsulation, link phases, LCP, option negotiation automaton). Security shows up only in the Authentication phase section, the Authentication-Protocol option, and a brief Security Considerations section. It defines no mechanism of its own, since PAP and CHAP are specified elsewhere. Security is one ordinary part of a whole-protocol spec, so the PPP tag stays as it is. |
| RFC1661 | 1994 | PPP | RFC 1661 is the whole PPP base specification (encapsulation, LCP, negotiation automaton). Authentication is one ordinary part: a short Authentication Phase and an Authentication-Protocol option that only negotiates which protocol to use. No substantial part of the body defines a security mechanism, and security is otherwise only in a brief Security Considerations section. |
| RFC1717 | 1994 | PPP | RFC 1717 specifies the PPP Multilink Protocol for splitting, sequencing and recombining datagrams across links. Security appears only in the Security Considerations section and in a short note that bundle joining should use PPP authentication. It does not define a security mechanism of its own. |
| RFC1725 | 1994 | POP3 | RFC 1725 specifies the whole POP3 protocol: its states, its commands and its message handling. Security is one ordinary part of it. USER/PASS and the optional APOP command take up only a small share of the body, and the rest of the security discussion is in Security Considerations. This is doubtful at best, so the tags stay as they are. |
| RFC1746 | 1994 | user guides | RFC 1746 is about defining acceptable use policies and user expectations, not about a security mechanism, threat model or attack defence. Its Security Considerations section says "Security and Liability issues are not discussed in this memo," and privacy and security appear only as items in a list of policy topics. |
| RFC1758 | 1995 | X.500 | RFC 1758 is a brief overview of the whole NADF Standing Document series for a public X.500 service. SD-10 and SD-11 (security and privacy) get only a few sentences among thirteen documents, and the memo's own Security Considerations says security is not discussed. Security is one ordinary part of the subject, not a substantial part of the body. |
| RFC1813 | 1995 | NFS | RFC 1813 specifies the whole NFS v3 protocol, plus MOUNT and NLM v4. Security shows up only as ordinary parts: the RPC authentication flavors (§1.5, §2.1), the ACCESS procedure, and a short Security Considerations section. No substantial part of the body defines a security mechanism, threat model or attack defence, so it is not about security. |
| RFC1831 | 1995 | ONC RPC | RFC 1831 specifies the whole ONC RPC v2 message protocol, with authentication as one ordinary part (opaque_auth fields, AUTH_NONE, AUTH_SYS). The Security Considerations section says only "Security issues are not discussed in this memo", and no substantial part of the body is a security mechanism of its own, so security does not apply. |
| RFC1855 | 1995 | user guides, email, mailing lists, Netnews | RFC 1855 is a netiquette guide for users, administrators and moderators. Its Security Considerations section says "Security issues are not discussed in this memo." A few bullets mention unencrypted mail and forgery, but they are incidental advice, not a security mechanism, threat analysis or defence. |
| RFC1856 | 1995 | performance measurement, network management | RFC 1856 specifies a statistics-retrieval client-server protocol; LOGIN authentication is one ordinary command among six, and security appears mainly in the Security Issues section. No substantial part of the body is a security mechanism of its own. |
| RFC1862 | 1995 | internet architecture, workshop reports | RFC 1862 is an IAB workshop report on Internet information infrastructure. Its main body covers caching and replication, an information architecture with naming, and search and indexing. Security is one topic among about a dozen, in a short service entry in 4.2 and Section 5.3, plus some recommendations. That is not a substantial part of the body, so I'm leaving the tags as they are. |
| RFC1915 | 1996 | IPR, IETF process | RFC 1915 is a patent-licensing variance to IETF procedures; it says "Security issues are not discussed in this memo." Encryption appears only as the name of the PPP protocol whose standardization is affected, so it is not about security. |
| RFC1943 | 1996 | X.500 | RFC 1943 is a deployment guide for an X.500 White Pages service. It covers the directory models, legal and organisational issues, infrastructure and pilot projects. Security gets only short guidance on ACLs and query limits (sections 3.5 and 6.7), not a mechanism, threat model or defence, and its Security Considerations section says security is not discussed. Doubtful, so the tags stay. |
| RFC1958 | 1996 | internet architecture | RFC 1958 is a general statement of Internet architectural principles: end-to-end design, simplicity, naming, and external issues. Security gets one short section (6, five brief principles) among many, and the document doesn't define or analyse any security mechanism, so security is not a substantial part of its subject. The existing tag is enough. |
| RFC2057 | 1996 | internet governance | RFC 2057 is a deposition on why senders cannot feasibly restrict minors' access to content under the CDA, plus a description of who controls the Internet. It defines no security mechanism, threat model or attack defence. Security appears only in a short Security Considerations section and in passing remarks about credit-card or access-code verification, so the security tag does not apply. |
| RFC2124 | 1997 | QoS, policy management | RFC 2124 specifies LFAP, a flow admission and accounting protocol between a switch and an admission server. It defines no authentication, integrity or confidentiality mechanism. Its Security Considerations section says "Security issues are not discussed in this memo," and it has no threat analysis. The admission and policy content is access and flow control, not security of a protocol, so security is not added. |
| RFC2148 | 1997 | X.500, LDAP, WHOIS++ | RFC 2148 is a BCP on deploying a white pages directory service (X.500, LDAP, Whois++), covering what to publish, data management, legal and no-charge policy. Security appears only in its Security Considerations section, and the briefly mentioned access control and privacy points are not a substantial part of the body. |
| RFC2187 | 1997 | HTTP caching | RFC 2187 is mainly about applying ICPv2 in Web cache hierarchies: configuration, query/reply processing, firewalls and multicast. Its only substantial security material is the detailed threat analysis in section 9, which is the Security Considerations section. The review rules say security that appears only there does not make a document about security, however long, so I am keeping the tags as they are. |
| RFC2217 | 1997 | Telnet | RFC 2217 specifies a Telnet option for configuring and monitoring a serial com port: baud rate, parity, modem lines and flow control. Security appears only in the short Security Considerations section, which points to existing Telnet authentication (Kerberos, SPX) and says to reset the com port after a session. The document defines no security mechanism of its own. |
| RFC2218 | 1997 | directory services | RFC 2218 defines a common white pages schema (Person object attributes) and is not about security. Its Security Considerations say security "is not addressed in this memo", and the short Data Privacy section only tells administrators to check local law. |
| RFC2227 | 1997 | HTTP caching | RFC 2227 specifies a hit-metering and usage-limiting extension (the Meter header) for HTTP caches, which is a caching and performance mechanism. Security appears only in Section 10, Security Considerations, and the document itself says it is neutral on privacy, so it is not about security. |
| RFC2229 | 1997 | applications, URI | RFC 2229 specifies the whole DICT dictionary protocol, and authentication (AUTH, SASLAUTH) is only one ordinary part among many commands. Its Security Considerations section says it "raises no security issues", so the document is not about security. |
| RFC2244 | 1997 | ACAP, URI | RFC 2244 specifies a whole configuration-access protocol; security is one ordinary part. Authentication is delegated to SASL as designed (AUTHENTICATE command), and ACLs are a data-access feature. No substantial part of the body defines a security mechanism of its own, and security appears mainly in the Security Considerations section. |
| RFC2255 | 1997 | LDAP, URI | RFC 2255 defines the LDAP URL format and how to resolve it. Security appears only in the IESG note and the Security Considerations section. The short bindname extension section is one ordinary part of the URL definition, not a substantial security mechanism. |
| RFC2262 | 1998 | SNMP, MIB | RFC 2262 specifies the SNMP Dispatcher, the SNMP-MPD-MIB module and the SNMPv3 message format and processing. Its security content is limited to the authFlag/privFlag bits, the msgSecurityModel field, hand-offs to a Security Model defined elsewhere, and a short Security Considerations section. It defines no security mechanism of its own, so it is not about security. |
| RFC2263 | 1998 | SNMP, MIB | RFC 2263 specifies SNMPv3 application procedures and three configuration MIB modules (targets, notification filtering, proxy). Security appears only as parameters passed to the dispatcher (securityModel, securityLevel) and in a short Security Considerations section. It defines no security mechanism of its own. |
| RFC2360 | 1998 | IETF process, RFC series | RFC 2360 is a general guide to writing standards-track documents. Its main subject is clarity, structure and notation. Section 2.1 on security is one of about 18 guidelines and only tells authors what a Security Considerations section should cover. It is not about the security of a protocol, so the current tags stay. |
| RFC2364 | 1998 | ATM, PPP | RFC 2364 specifies PPP framing over AAL5, SVC signalling and LCP option restrictions. Security appears only in the Security Considerations section (section 10), and the body defines no security mechanism, so it is not about security. |
| RFC2378 | 1998 | directory services | RFC 2378 defines a whole white-pages directory protocol: its information model, query language, commands and result codes. Its login and authentication commands (section 3.6) and its short Security section are one ordinary part of that protocol. They use existing mechanisms (Kerberos, GSS-API, HMAC) rather than define security of their own, and the document is not mainly about securing or analysing Ph, so I leave security off. |
| RFC2453 | 1998 | RIP | RFC 2453 specifies the whole RIP-2 protocol: distance-vector algorithm, message format, timers, input and output processing, and the route tag, subnet mask, next hop and multicast extensions. Simple-password authentication (sections 4.1 and 5.2) is one short extension among many, and the stronger mechanism is left to a separate document (RFC 2082). Security is not a substantial part of the body, so the RIP tag stays as it is. |
| RFC2485 | 1999 | DHCP | RFC 2485 only defines a DHCP option (code 98) that carries URLs of UAP servers. It does not define any authentication mechanism of its own. It uses HTTP Basic and SSLv3 as designed, and its security discussion appears only in the Security Considerations section. |
| RFC2572 | 1999 | SNMP, MIB | RFC 2572 specifies the SNMP Dispatcher, the SNMP-MPD-MIB and the SNMPv3 message format and processing model. Security appears in the msgFlags/securityLevel fields, in calls to the Security Subsystem and in Security Considerations, but the body is about message dispatching, not a security mechanism of its own. |
| RFC2573 | 1999 | SNMP, MIB | RFC 2573 specifies SNMP application procedures and three configuration MIB modules (target, notification, proxy). Security appears only as parameters (securityModel, securityLevel), in an access-control call, and in a short Security Considerations section. It defines no security mechanism of its own. |
| RFC2592 | 1999 | MIB | RFC 2592 defines the Script MIB for delegating, launching and monitoring management scripts. Security appears only in Security Considerations and a short section 8 of VACM configuration examples, which use VACM as designed and define no security mechanism, threat analysis or attack defence of their own. |
| RFC2643 | 1999 | link layer | RFC 2643 describes a VLAN switching product's operational model and ISMP message formats. Its only security content is the Open/Secure VLAN policy check on call connections, which is one ordinary part of the model, and the Security Considerations section. There is no security mechanism, threat analysis or attack defence in the body. |
| RFC2645 | 1999 | SMTP | RFC 2645 specifies On-Demand Mail Relay, an SMTP profile that reverses client and server roles so a provider can deliver queued mail. It uses AUTH with SASL as already designed and gates ATRN on that authentication, but it defines no security mechanism of its own. Security appears as one ordinary part of the protocol and in a short Security Considerations section, so I'm keeping the tags as they are. |
| RFC2703 | 1999 | content negotiation | RFC 2703 is a framework for protocol-independent content negotiation (terminology, abstract process, metadata model, goals). Security appears only in its Security Considerations section (section 6) and in a few goals, so it is not about security. |
| RFC2706 | 1999 | ECML | RFC 2706 defines HTML form field names for e-commerce wallets to auto-fill. Security appears only in the short Security Considerations section, and the document says it specifies no protection mechanisms. It is not about security, so the tags stay. |
| RFC2749 | 2000 | COPS, RSVP | RFC 2749 specifies how COPS is used as a policy-control client type for RSVP (objects, contexts, decisions, examples). Security appears only in the Security Considerations section, which defers to COPS and MD5 authentication. No substantial part of the body defines a security mechanism, so it is not about security. |
| RFC2971 | 2000 | IMAP | RFC 2971 defines an ID command for exchanging implementation identification (name, version, OS) for bug reports and statistics. It isn't a security mechanism, threat model or attack defence. Privacy and firewall points appear only in Security Considerations and a short intermediaries section. |
| RFC2980 | 2000 | NNTP | RFC 2980 catalogues many NNTP extensions: transport commands, newsreader commands, wildmat and implementation issues. AUTHINFO (section 3.1) is one command family among about twenty, and the only other security text is in Security Considerations. Security is an ordinary part of the document, not its subject, so I'm leaving the tags as they are. |
| RFC3004 | 2000 | DHCP | RFC 3004 defines the DHCP User Class option (code 77), which lets a server choose address pools and configuration parameters. Security appears only in its Security Considerations section, so it is not about security. |
| RFC3059 | 2001 | SLP | RFC 3059 defines an SLPv2 extension that returns attribute lists in Service Replies, to save round trips. Its subject is an optimization, not a security mechanism. Authentication blocks are mentioned only briefly, as reuse of existing SLPv2 mechanisms, and the Security Considerations section is short. |
| RFC3062 | 2001 | LDAP | RFC 3062 defines an LDAP extended operation for changing or generating passwords, which is credential management and not an authentication, integrity or confidentiality mechanism added to LDAP. It says the operation "affords no privacy or integrity protect itself", and its security requirements are only guidance around the protocol definition and in Security Considerations. The case is borderline, so the existing tags stay. |
| RFC3097 | 2001 | RSVP | RFC 3097 only reassigns two RSVP message type numbers (Challenge to 25, Integrity Response to 26) to resolve a code-point clash with the RFC 2961 Bundle message. It defines no authentication or integrity mechanism of its own and gives no threat analysis, and its Security Considerations section adds nothing beyond RFC 2747. The "Cryptographic Authentication" in the title is the name of the document it updates, not what the body is about, and the case is borderline, so the tags stay. |
| RFC3098 | 2001 | spam, mailing lists | RFC 3098 is advertiser guidance on avoiding spam, opt-in lists and privacy practice. It defines no security mechanism, threat model or attack defence. Its own Security Considerations say it "does not raise or address security issues", and spam already has its own tag. |
| RFC3165 | 2001 | MIB | RFC 3165 defines the Script MIB for delegating management scripts. Its body covers language, script, code, launch and run tables, so the subject is script delegation, not security. Security shows up only in the Security Considerations section and in VACM configuration examples, which show how to use an existing access-control model and don't define a security mechanism. |
| RFC3203 | 2001 | DHCP | RFC 3203 defines a FORCERENEW message so a DHCP server can trigger client reconfiguration. That is a reconfiguration mechanism, not a security one. Authentication and the flooding vulnerability appear only in Security Considerations, which does not count as being about security. |
| RFC3206 | 2002 | POP3 | RFC 3206 defines POP3 SYS and AUTH response codes so clients can tell credential failures from system errors. That is error reporting, not a security mechanism, threat analysis or defence. Only one NOTE about the USER command touches security, and that is a Security Considerations matter. |
| RFC3254 | 2002 | directory services, terminology | RFC 3254 is a terminology document classifying information repositories (directories) by scope, search, consistency and update models. Section 2.4 on security models is a short part of the body, and the Security Considerations section does not count. Security is not a main or substantial subject, so the tags stay. |
| RFC3271 | 2002 | internet governance | RFC 3271 is an Internet Society advocacy essay on access, affordability, regulation and governance. Privacy and authentication get one paragraph among about ten themes, and the Security Considerations section says the document "does not treat security matters". No security mechanism, threat analysis or defence is the main subject or a substantial part of the body. |
| RFC3313 | 2003 | SIP, QoS | RFC 3313 defines a SIP header carrying QoS authorization tokens for admission and policy control of media flows. Its main body is about QoS admission control, not a security mechanism, threat analysis or attack defence. Security discussion is confined to the Security Considerations section, and the DoS-protection point is a stated side benefit. It is borderline, so the tags stay as they are. |
| RFC3377 | 2002 | LDAP | RFC 3377 is an umbrella document that lists the RFCs making up LDAPv3. Its Security Considerations say it "does not directly discuss security". It defines no authentication mechanism or threat analysis. It only points to RFC 2829 as the answer to the IESG Note, so I'm keeping the tags as they are. |
| RFC3380 | 2002 | IPP | RFC 3380 defines Set-Job-Attributes, Set-Printer-Attributes and Get-Printer-Supported-Values for IPP. These are management operations, not a security mechanism. Security appears only in the Security Considerations section, so the document is not about security. |
| RFC3412 | 2002 | SNMP, MIB | RFC 3412 specifies SNMP message dispatching and the v3 Message Processing Model, which is protocol machinery. Security (authFlag/privFlag, securityLevel) is only passed through to the Security Subsystem, and the document defines no security mechanism of its own. Security appears substantively only in the Security Considerations section, so SNMP and MIB stay as they are. |
| RFC3413 | 2002 | SNMP, MIB | RFC 3413 specifies the five SNMP application types and three configuration MIB modules (target, notification, proxy). Security shows up only as parameters passed to the dispatcher, a security-parameters table, an example, and the Security Considerations section. It defines no security mechanism of its own, so it is not about security. |
| RFC3465 | 2003 | TCP, congestion control | RFC 3465 is about how TCP grows its congestion window (ABC, the limit L, burstiness, fairness). The ACK-division defence is one short advantage in Section 3.3, repeated in Security Considerations, and the main body is not given to it. It's a side benefit, so a reader browsing security wouldn't be expecting this document. The tags stay as they are. |
| RFC3530 | 2003 | NFS | RFC 3530 specifies the whole NFSv4 protocol, with security as one ordinary part among many (locking, caching, migration, attributes, internationalization). Section 3.2 does cover RPCSEC_GSS flavors, but it uses existing mechanisms (Kerberos, LIPKEY, SPKM-3) as designed and defines no new security mechanism. The Security Considerations section doesn't count, so the NFS tag stays as it is. |
| RFC3538 | 2003 | IOTP | RFC 3538 is a profile of IOTP v1.0 for carrying SET payments: Payment API parameters, SET Bridge procedures, identifiers, message flows and error handling. It defines no security mechanism, threat analysis or defence of its own, and security appears only in the Security Considerations section. SET is used as designed, so the IOTP tag stands. |
| RFC3584 | 2003 | SNMP, MIB | RFC 3584 is about coexistence of SNMPv1, v2c and v3: SMIv1-to-SMIv2 MIB conversion, notification translation, multi-lingual and proxy behaviour. The community-based message processing and security model in section 5 is an adapter that maps community strings onto the SNMPv3 architecture, not a security mechanism the document exists to define. Security itself is discussed mainly in Security Considerations, so the tags stay as they are. |
| RFC3594 | 2003 | DHCP | RFC 3594 defines a DHCP CCC sub-option (a 16-bit mask) that tells devices to invalidate locally stored Kerberos tickets, for operational purposes such as re-establishing security associations and remote diagnostics. It adds no authentication, integrity or confidentiality mechanism and has no threat model of its own. Its only attack discussion is in Security Considerations. Doubtful, so the tags stay. |
| RFC3617 | 2003 | URI, TFTP | The RFC's main body defines the tftp URI scheme (syntax, semantics, examples, registration template). Its only security content is Section 5, which is also the Security Considerations section. That section mixes access control and man-in-the-middle remarks with non-security complaints (lock-step transfer, no caching, NAT problems). It does not define a security mechanism or a threat analysis, so I'm keeping the tags as they are. |
| RFC3724 | 2004 | internet architecture | RFC 3724 is an IAB reflection on the end-to-end principle and how it evolves. Trust and authentication (Sections 3.1 and 4.1.2) are one of several pressures it discusses, alongside new service models and third parties. Security is not the main subject or a substantial standalone part of the body, so the architecture tag stays. |
| RFC3726 | 2004 | NSIS, QoS | RFC 3726 sets out general requirements for NSIS signaling, mostly for QoS. Security is one of ten requirement groups (Section 5.7), and the Security Considerations section only points to it, so security is one ordinary part among many and not the document's main subject. |
| RFC3750 | 2004 | IPv6 transition, home networking | RFC 3750 defines IPv6 transition scenarios for unmanaged home networks. Security is one of three requirement categories (connectivity, naming, security), and it is covered in short subsections: privacy addresses, and security notes under the application classes. Neither the document's main subject nor a substantial part of its body is a security mechanism, threat analysis or defence, so the current tags stay. |
| RFC3792 | 2004 | IPv6 transition | RFC 3792 is a survey of IPv4 address dependencies across Security Area RFCs. Its subject is IPv6 readiness, and its Security Considerations says it "does not have security considerations in itself". It defines no security mechanism, threat analysis or attack defence, so it is not about security. |
| RFC3825 | 2004 | geolocation, DHCP | RFC 3825 defines a DHCP option carrying coordinate location (latitude, longitude, altitude, datum) for emergency calling. Security appears only in its Security Considerations section, so the document is not about security. |
| RFC3829 | 2004 | LDAP | RFC 3829 defines two LDAP bind controls that report which authorization identity the server mapped a client to. It adds no authentication, integrity or confidentiality mechanism, and it contains no threat analysis or defence. Security appears only in the Security Considerations section, so I'm leaving the LDAP tag as it is. |
| RFC3856 | 2004 | SIMPLE, SIP, instant messaging | RFC 3856 defines the SIP presence event package (presence agents, SUBSCRIBE/NOTIFY, state agents, PIDF bodies). Its authentication and authorization text in sections 6.6.1 and 6.6.2 is an ordinary part of an event package and mostly defers to RFC 3261. The rest of the security material is in the Security Considerations section, which does not count. |
| RFC3869 | 2004 | internet architecture, internet history | RFC 3869 is about research funding and a broad survey of open research topics. Security is only one of many subsections (3.4, roughly one page of a wide survey), and the document does not specify or analyse the security of any one protocol. Its Security Considerations section only points to Section 3.4. Security is not a substantial part of its main subject, so the current tags stay. |
| RFC3888 | 2004 | email | RFC 3888 is a model and requirements document for tracking messages through email infrastructure. Its security material (the hash-based authentication scheme and the vulnerability list) appears only in Section 6, Security Considerations, and a few requirement bullets mention authentication. This does not make security a substantial part of the main body. |
| RFC3891 | 2004 | SIP | RFC 3891 defines the SIP Replaces header, a call-control primitive for attended transfer and call pickup. Its main subject is dialog matching and UAS/UAC behaviour. Security appears only in Section 8 (Security Considerations) and in a short authorization check in Section 3. It defines no security mechanism of its own, so security is not added. |
| RFC3911 | 2004 | SIP, conferencing | RFC 3911 defines the SIP Join header for multi-party call control (barge-in, screening, monitoring). Its main subject is a call-control primitive, not a security mechanism. Authorization and security appear only in the UAS behaviour paragraph and the Security Considerations section, so no security tag is needed. |
| RFC3914 | 2004 | OPES | RFC 3914 maps OPES mechanisms (tracing, bypass, addressability) onto the IAB's architectural and policy considerations. Its own Security Considerations says it "does not define any mechanisms that may be subject to security considerations". Consent, privacy and encryption appear only as items in that mapping, and it contains no threat analysis or security mechanism, so it is not about security. Keeping the tags as they are. |
| RFC3917 | 2004 | IPFIX | RFC 3917 is a requirements document for flow export. Its main body covers metering, information model, data model and export, and security appears only in a short 6.3.3 subsection and in Security Considerations. That is not a substantial part of the body, so the security concern does not apply. |
| RFC3930 | 2004 | internet architecture | RFC 3930 is an essay on the document and protocol points of view in protocol design. Canonicalization, signatures and encryption in Section 2.4 are one theme among meaning, processing models and unique labels. It defines no security mechanism, threat model or defence, so I'm keeping the tags as they are. |
| RFC4074 | 2005 | DNS | RFC 4074 is about DNS authoritative server misbehaviour on AAAA queries (ignored queries, wrong RCODEs, broken responses, lame delegation) and its effect on IPv6 resolvers. Security appears only in the Security Considerations section, which notes a CERT/CC denial-of-service concern, so the document is not about security. |
| RFC4079 | 2005 | geolocation, instant messaging, PIDF | RFC 4079 is about mapping presence architecture (subscription, notification, PIDF) onto GEOPRIV for distributing location objects. Security appears only in a short paragraph in Section 4 and in Security Considerations. It defines no security mechanism, threat model or defence, so security is not a substantial part of its body. |
| RFC4154 | 2005 | e-commerce | RFC 4154 specifies a Java API for issuing, transferring and redeeming vouchers, and it defines no security mechanism of its own. Security appears in the login() authentication hook (which leaves the scheme implementation-specific), the VTSSecurityException, the IESG Note and the Security Considerations section, and the document says it does not specify an authentication approach. |
| RFC4161 | 2005 | fax | RFC 4161 is about optional gateway services for Internet fax: duplicate dropping, retransmission, return notices and logs. Only Section 3.1 (onramp user authorization by caller-ID, station ID and DTMF) is about security, which is a small part of the body. The Security Considerations section does not count, so the fax tag stays as it is. |
| RFC4248 | 2005 | URI, Telnet | RFC 4248 re-specifies the telnet URI scheme (syntax, default port, advisory user/password). Security is discussed only in the Security Considerations section and a brief paragraph noting that secure Telnet extensions are not separate schemes, so the document is not about security. |
| RFC4283 | 2005 | Mobile IPv6 | RFC 4283 defines a Mobile Node Identifier mobility option, an identifier field with an NAI subtype. It adds no authentication, integrity or confidentiality of its own, and the authentication option is a separate document (RFC 4285). The privacy and attack discussion appears only in Security Considerations, so security is not what the body is about. |
| RFC4320 | 2006 | SIP | RFC 4320 fixes non-INVITE transaction behaviour (provisional responses, 408s, stray responses) for robustness and efficiency. Security appears only in the Security Considerations section, which the instructions exclude. The one stray-response change that helps against malicious users is a side benefit, not a security mechanism or attack analysis. |
| RFC4376 | 2006 | conferencing | RFC 4376 is a requirements document for floor control (access management to shared conference resources). Security appears only in a few general requirements (REQ-GEN-3 to 6) and in the Security Considerations section, which is not a substantial part of the main body. The main subject is not security. |
| RFC4497 | 2006 | SIP, PSTN interop | RFC 4497 specifies SIP-QSIG gateway signalling interworking: message mapping, cause-code mapping, number mapping and media derivation. Security appears only in the Security Considerations section and in the optional use of P-Asserted-Identity and Privacy, which are existing mechanisms the document applies as designed. It defines no security mechanism of its own. |
| RFC4532 | 2006 | LDAP | RFC 4532 defines an LDAP extended operation that returns the authzId the server associates with a client. It adds no authentication, integrity or confidentiality mechanism, and it contains no threat analysis or attack defence. Its security text is the motivation (bind-layer protection) and the Security Considerations section, so I'm keeping the LDAP tag as it is. |
| RFC4581 | 2006 | IPv6 | RFC 4581 only defines a TLV format for CGA Extension Fields and creates an IANA registry. Its Security Considerations section says "No security concerns are raised", so security is not the main subject or a substantial part of the body. |
| RFC4690 | 2006 | IDN, domain registration, Unicode | RFC 4690 is an IAB review of IDNA, Unicode version migration, registry policy and next steps for IDNs. Confusable-character spoofing is discussed in Sections 2.2.6 and 4.1.3, but only as one issue among many. The document's own Security Considerations section says it raises no new security concerns, so security is not a substantial part of the main body. |
| RFC4742 | 2006 | NETCONF, transport mapping | RFC 4742 is a transport mapping that runs NETCONF as the "netconf" SSH subsystem on port 830. It covers startup, hello exchange, framing and close. It uses SSH authentication and encryption as designed and defines no security mechanism of its own. Security appears only in the Security Considerations section, so security is not added. |
| RFC4776 | 2006 | DHCP, DHCPv6, geolocation | RFC 4776 defines DHCP options for conveying civic address data. Security appears only in its Security Considerations section, which is not enough to count as being about security. The document does not define a security mechanism, threat analysis or defence of its own. |
| RFC4831 | 2007 | PMIPv6, IP mobility | RFC 4831 is a goals document for network-based localized mobility management. Only Goal 3 (location privacy) and Goal 5 (deriving mobility security from network access security) of eleven touch security. The threat analysis is left to the separate RFC 4832, so security is not its main subject or a substantial part of it. In doubt, the tags stay as they are. |
| RFC4843 | 2007 | addressing, IPv6 | RFC 4843 defines an IPv6 prefix and a hash-based identifier format, and asks IANA to allocate the prefix. Its main subject is address and identifier allocation. Security appears in the hash construction and in the Security Considerations section, but the body does not define a security mechanism, threat model or attack defence. |
| RFC4857 | 2007 | Mobile IPv4 | RFC 4857 specifies regional registration for Mobile IPv4 (GFA, new messages, extensions). Authentication and replay protection appear throughout, but only as ordinary parts of the protocol, which reuses RFC 3344/4721 mechanisms. The security material (Section 11's two new authentication subtypes, Section 12) is too small to make the document about security. |
| RFC4898 | 2007 | MIB, TCP | RFC 4898 is a performance-instrumentation MIB for TCP. Its main subject is diagnosing performance problems, not securing TCP. Section 3.3 on diagnosing SYN floods is a short part of the overview, and the Security Considerations section is the standard MIB boilerplate, so neither makes the document about security. |
| RFC4969 | 2007 | ENUM, vCard | RFC 4969 registers the "vCard" Enumservice (E2U+vcard). It defines no security mechanism, threat model or defence. Its security and privacy discussion is confined to Section 5, "Security and Privacy Considerations", and the document only uses HTTP authentication and DNSSEC as designed. |
| RFC4991 | 2007 | domain registration | RFC 4991 defines an XML status schema for IRIS transfer-protocol capability negotiation: version, size, authentication outcome and other information. It defines no authentication or confidentiality mechanism of its own. The authentication success and failure elements only report results, and the downgrade-attack advice appears only in Security Considerations. The main subject is not security, so I leave the tags as they are. |
| RFC5010 | 2007 | DHCP | RFC 5010 defines a relay agent flags suboption telling the DHCP server whether the relay received a packet by unicast or broadcast. This is not a security mechanism. Security appears only in the Security Considerations section, which points to other RFCs. |
| RFC5050 | 2007 | DTN | RFC 5050 specifies the whole Bundle Protocol (block formats, SDNVs, endpoint IDs, custody transfer, administrative records). Security appears only in Section 8 (Security Considerations), and the actual security mechanisms are deferred to the separate Bundle Security Protocol document, so the document is not about security. |
| RFC5079 | 2007 | SIP | RFC 5079 defines one SIP response code, 433 (Anonymity Disallowed), along with the server and UAC behaviour for it. It is a call-handling signal for rejecting anonymous requests. It adds no authentication, integrity or confidentiality mechanism, and it contains no threat model or attack defence. Security and spam come up only in Security Considerations, so I'm keeping the tags as they are. |
| RFC5206 | 2008 | HIP, IP mobility, multihoming | RFC 5206 is mainly about HIP mobility and multihoming: the LOCATOR parameter and readdressing procedures. Address verification and credit-based authorization are anti-flooding defences, but they support the readdressing procedure rather than being the subject. The other security content is in Security Considerations (section 6), which doesn't count, so I'm leaving the tags unchanged. |
| RFC5343 | 2008 | SNMP | RFC 5343 defines a well-known localEngineID and a procedure for discovering a remote snmpEngineID, independent of security models, and it clarifies the IANA registry rules. Its main subject is engine identifier discovery, not a security mechanism. Security appears only in the Security Considerations section. |
| RFC5344 | 2008 | SPEERMINT, instant messaging | RFC 5344 is a use-case document for presence and IM peering between providers. Security appears only in its Security Considerations section, and the document says "It is out of the scope of this document to provide solutions for security." It does not define a security mechanism, threat model or defence, so the concern does not apply. |
| RFC5345 | 2008 | SNMP, performance measurement, packet capture | RFC 5345 is about measuring SNMP traffic and defining XML/CSV trace formats. Security shows up only in the Security Considerations section (trace anonymization) and as one item in a list of statistics, so the document is not about security. |
| RFC5361 | 2008 | SIP | RFC 5361 defines an XML permission document format (conditions and grant/deny actions) for SIP relays. Its authentication text only lists which existing mechanisms (SIP Digest, Identity, P-Asserted-Identity) count as authenticated for identity matching, and it defines no security mechanism of its own. Security is otherwise confined to a one-sentence Security Considerations section that defers to RFC 5360, so the case is doubtful and the tags stay. |
| RFC5373 | 2008 | SIP | RFC 5373 defines the Answer-Mode and Priv-Answer-Mode header fields, which let an INVITE requester ask how the target answers. Its main subject is answering-mode negotiation, not a security mechanism. The threat analysis sits in the Security Considerations section, and the authorization policy in Section 4.1 supports that feature without being its own security mechanism. Since the case is doubtful, the tags stay as they are. |
| RFC5390 | 2008 | SIP | RFC 5390 is about SIP overload handling (503 load amplification, underutilization, Retry-After oscillation) and requirements for an overload control mechanism, which is a congestion and load-management matter. DoS attacks are listed as one cause of overload, and REQ 5 and REQ 17 touch on malicious elements, but that is a small part of 23 requirements, and the rest of the security material is in Security Considerations. |
| RFC5397 | 2008 | WebDAV | RFC 5397 defines a single WebDAV property, DAV:current-user-principal, that lets a client discover the principal URL for the current user. It is a discovery mechanism, not an authentication or security mechanism, threat analysis or defence. Its Security Considerations section only says it adds no new issues, so security is not what the document is about. |
| RFC5413 | 2010 | CAPWAP | SLAPP is a whole discovery, association and control protocol for ACs and WTPs, including an 802.11 control protocol and an image download protocol. Its security is only DTLS used as designed (Section 5, a short section with informative authentication examples), and "Secure" is part of the name. Security Considerations defers to DTLS, so security is not a substantial subject of the body. |
| RFC5470 | 2009 | IPFIX | RFC 5470 is an architecture for flow export. Its main subject is metering, exporting and collecting processes. Security appears only in Section 10, Security Considerations, which the instructions say does not count, so the IPFIX tag stays as it is. |
| RFC5482 | 2009 | TCP | RFC 5482 defines a TCP option that lets endpoints advertise user timeouts, which is a timeout-adaptation mechanism, not a security mechanism. Security appears only in its Security Considerations section (resource exhaustion from long timeouts), which does not make the document about security. |
| RFC5502 | 2009 | SIP | RFC 5502 defines a SIP header that conveys the served user's identity and session case between an S-CSCF and an application server in 3GPP IMS. Its subject is service-invocation signalling. Trust and security appear only in Applicability and Security Considerations, and the document defines no security mechanism, threat model or defence. |
| RFC5505 | 2009 | internet architecture, DHCP, service discovery | RFC 5505 is an architectural principles document on host configuration. Security appears only in the Security Considerations section and its subsection 4.1, and the principles in Section 2 are not security mechanisms. The one security-adjacent principle, 'Configuration Is Not Access Control', is a short architectural point, not a security mechanism or threat analysis. |
| RFC5520 | 2009 | PCE | RFC 5520 defines the Path-Key mechanism, a token that replaces a path segment so that one domain's topology is not disclosed to another domain's PCE. It adds no authentication, integrity or encryption, and says "path-key" has no relation to a "cryptographic key". It has no threat analysis of its own, and security appears only in its Security Considerations section. The case is borderline, so the tags stay as they are. |
| RFC5627 | 2009 | SIP | RFC 5627 defines a SIP extension for obtaining and routing to Globally Routable UA URIs. Its subject is addressing and routing to a specific UA instance. Security and privacy appear only in Section 10 (Security Considerations) and in the incidental privacy motive for temporary GRUUs, so security does not apply. |
| RFC5632 | 2009 | ALTO, P2P | RFC 5632 reports on a P4P iTracker trial and measures P2P swarm localization, download speeds and ISP traffic. Security appears only in a short Security Considerations section, which says other security aspects were not considered. It is not about security. |
| RFC5667 | 2010 | NFS, transport mapping | RFC 5667 maps NFS bulk data onto RPC/RDMA chunk lists for direct data placement. Security appears only in the short Security Considerations section, which defers to RFC 5666. No security mechanism, threat analysis or defence is defined in the body. |
| RFC5693 | 2009 | ALTO, P2P | RFC 5693 is a problem statement for ALTO peer selection and traffic optimization. Security and privacy appear only in the Security Considerations section and in two short aspect subsections (5.4, 5.5), which don't make up a substantial part of the body. |
| RFC5808 | 2010 | geolocation | RFC 5808 sets out requirements for a Location-by-Reference mechanism: how location URIs are created, configured, dereferenced and expired. Some requirements address privacy and security, such as non-guessable URIs, authentication and confidentiality. They are ordinary parts of a mechanism requirements document, not its main subject, and the Security Considerations section alone doesn't count. I'm keeping the tags as they are. |
| RFC5853 | 2010 | SIP | RFC 5853 is a general analysis of SBC functions (topology hiding, media management, capability fixing, NAT bindings, access control, protocol repair, media encryption) and derives SIP requirements. Security is a recurring concern, and the fuller treatment of MITM, eavesdropping and DoS sits in Security Considerations, which does not count. Security is not the main subject or a dominant part of the body, so with doubt remaining the tags stay. |
| RFC5870 | 2010 | URI, geolocation | RFC 5870 defines the 'geo' URI scheme for geographic locations. Security appears only in its Security Considerations section (invalid locations, location privacy), and the body is about syntax, semantics, comparison, registries and GML mappings. It isn't about security, so the tags stay. |
| RFC5902 | 2010 | NAT, multihoming, renumbering, internet architecture, IPv6 | RFC 5902 is an IAB architectural discussion of whether IPv6 NAT should exist, framed around renumbering, multihoming, homogeneous configuration and end-to-end transparency. Sections 2.4 and 2.5 weigh NAT's security claims (host counting, fingerprinting, topology hiding). They are one of several motivations assessed, not a security mechanism, threat model or defence for a protocol, so the case is doubtful and the tags stay. |
| RFC5951 | 2010 | MPLS-TP, network management, OAM, performance measurement | RFC 5951 is a management requirements document for MPLS-TP that covers fault, configuration and performance management and management channels. Security is one ordinary part of that scope: Section 8 is about a page and a half of secure management channels, authentication and DoS mitigation. That is not a substantial part of the main body, so the tags stay as they are. |
| RFC5962 | 2010 | geolocation, PIDF | RFC 5962 defines a <Dynamic> element for orientation, speed and heading in PIDF-LO. This is a data-format extension, not a security mechanism, threat analysis or attack defence. Security and privacy appear only in the Security Considerations section. |
| RFC5982 | 2010 | IPFIX | RFC 5982 is a problem statement about flow-measurement scalability, flexibility and IPFIX Mediation. Security appears only in its Security Considerations section, and anonymization is one applicability example among eleven. The main body is not about a security mechanism, threat model or defence. |
| RFC6026 | 2010 | SIP | RFC 6026 is mainly a correction to the SIP INVITE transaction state machines (Accepted states, Timers L and M) so that retransmissions are recognised. The ban on forwarding stray responses addresses a security risk, but it is one small part of the body (Section 7.3 and a paragraph of Section 3). The security analysis is mostly in Security Considerations, so I'm keeping the tags as they are. |
| RFC6029 | 2010 | ALTO | RFC 6029 is a survey of research on topology estimation and ISP/P2P cooperation for ALTO. Security appears only in two open-issue subsections (4.2, 4.3) and in Security Considerations, so it is not a substantial part of the main body. |
| RFC6050 | 2010 | SIP, URN | RFC 6050 defines P-Asserted-Service and P-Preferred-Service for service identification inside a trust domain, plus a URN namespace. Its subject is service identification, not a security mechanism. Security appears only in the Applicability Statement and Security Considerations, and authentication is used as designed (digest authentication) without being defined. |
| RFC6093 | 2011 | TCP | RFC 6093 is about how TCP implementations and middleboxes process the urgent mechanism. It updates the Urgent Pointer semantics and advises applications against using urgent data. The NIDS evasion and resource exhaustion points are short asides in Sections 3.3 and 3.4, and the main security discussion is in Security Considerations, so it is not a security document. |
| RFC6175 | 2011 | IETF process | RFC 6175 specifies requirements for extending the IETF Datatracker to track working group draft status. Security appears only in its Security Considerations section, and the access-control and login requirements are ordinary parts of a tooling specification. It is not about security. |
| RFC6191 | 2011 | TCP | RFC 6191 specifies how TCP handles SYN segments in TIME-WAIT using Timestamps and ISN heuristics. Its aim is higher connection-establishment rates, not security. Security appears only in the short Security Considerations section and in a passing remark that predictable ISNs have security implications. |
| RFC6222 | 2011 | RTCP | RFC 6222 is about choosing unique RTCP CNAMEs. Its body covers identifier generation, not a security mechanism, threat model or attack defence. Security appears only in its Security Considerations section, and the per-session CNAME point on privacy is a minor aside. |
| RFC6233 | 2011 | IS-IS | The main subject is a Purge column in the IS-IS TLV registry, which records which TLVs may appear in purged LSPs. Section 3 adjusts purge acceptance and generation when authentication is in use, but it defines no authentication or security mechanism of its own. The Security Considerations section says it "introduces no new security issues", so the document is not about security and the tags stay as they are. |
| RFC6242 | 2011 | NETCONF, transport mapping | RFC 6242 maps NETCONF onto the SSH "netconf" subsystem. It covers capability exchange, framing and session close, and it uses SSH authentication and encryption as designed without defining any new security mechanism. The security discussion is in the Security Considerations section, so the document is not about security and the current tags stay. |
| RFC6258 | 2011 | DTN | RFC 6258 defines a metadata extension block for the Bundle Protocol, used for storage and forwarding decisions. Security appears only in its Security Considerations section, which explains how the Bundle Security Protocol applies to the block. The document defines no security mechanism of its own. |
| RFC6259 | 2011 | DTN | RFC 6259 defines a Bundle Protocol extension block that carries the previous-hop node's EID, mainly to support routing such as flood routing. It is not a security mechanism. Security appears only in the Security Considerations section and in a brief mention of the BAB, so the DTN tag stays as it is. |
| RFC6260 | 2011 | DTN, URI | RFC 6260 specifies header compression of endpoint IDs in a convergence layer and registers the "ipn" URI scheme. Security appears only in the Security Considerations section and the IANA scheme template, so the document is not about security. |
| RFC6305 | 2011 | DNS | RFC 6305 explains that unexpected replies from AS112 servers are answers to misdirected reverse-mapping queries, not attacks. Its body covers DNS reverse mapping, AS112 and how to stop the queries. It defines no security mechanism, threat model or defence, and its security discussion is mostly the Security Considerations section, so it isn't about security. |
| RFC6341 | 2011 | SIPREC | RFC 6341 is a use-cases and requirements document for SIP-based media recording. Its main body covers recording scenarios and functional requirements such as start/stop, metadata, mixing and synchronization. Only six of 31 requirements (REQ-025 to REQ-030) concern authentication, integrity and confidentiality. The rest of the security discussion sits in the Privacy and Security Considerations sections, which don't count, so security is not a substantial part of the body. |
| RFC6357 | 2011 | SIP, congestion control | RFC 6357 is about overload control design for SIP servers (feedback types, topologies, fairness, metrics), which is load and congestion management. It is not about security. Security appears only in its Security Considerations section (section 14), which doesn't count. |
| RFC6397 | 2011 | BGP, geolocation | RFC 6397 defines a GEO_PEER_TABLE subtype for the MRT export format that carries coordinates of BGP collectors and peers. It is a data-format extension, not a security mechanism, threat analysis or defence. Privacy and security appear only in the Privacy and Security Considerations sections, so security is not a subject of the document. |
| RFC6442 | 2011 | SIP, geolocation | RFC 6442 defines SIP header fields, a 424 response code and option tags for conveying location, and its main body is about that conveyance. Privacy and security appear only in the short Section 6 and in Security Considerations (Section 7), which do not count. The Geolocation-Routing permission flag is a routing-policy signal, and the document itself says it "has no special security properties". |
| RFC6444 | 2012 | emergency services, geolocation | RFC 6444 is a requirements document for emergency call routing when an ISP/IAP withholds location. That is a location-disclosure and business-policy problem, not the security of a protocol. Security appears only in a one-line Security Considerations section and in Req-3's reference to RFC 5069 threats, which is not a substantial part of the body. |
| RFC6567 | 2012 | SIP, PSTN interop | RFC 6567 is a problem statement and requirements for carrying call-control UUI in SIP. Its main subject is UUI transport, not security. Only Section 4 and REQ-13 to REQ-15 deal with security, and that is a Security Considerations section plus three requirements out of fifteen. That is not a substantial part of the main body. |
| RFC6574 | 2012 | IoT, workshop reports | RFC 6574 is a workshop report on smart objects in constrained environments. Security is one subsection (3.3) among architecture, sleeping nodes and routing, and it is not the report's main subject. It is not a threat analysis or a security mechanism, so the existing tags stay. |
| RFC6644 | 2012 | DHCPv6 | RFC 6644 extends the DHCPv6 Reconfigure message to allow a Rebind response and clarifies client behaviour. Security appears only in its Security Considerations section, and the document defines no security mechanism of its own. DHCPv6 alone is the right tag. |
| RFC6730 | 2012 | NomCom | RFC 6730 sets out requirements for a NomCom web tool. Its subject is nominations, accept/decline tracking, questionnaires and feedback. Authentication (Section 3) and encrypted storage (Section 4) are two requirement groups among six, so security is one ordinary part of the tool and not the document's subject. When in doubt, keep the tags as they are. |
| RFC6748 | 2012 | ILNP, multihoming, IP mobility, traffic engineering | RFC 6748 is about optional ILNP deployment scenarios: localised numbering, multihoming, mobility, traffic engineering, datacentres. Security shows up only in Security Considerations and in brief remarks. Section 7 (Location Privacy) is a short mechanism, and Section 8 is a few lines. Neither is a substantial part of the body about a security mechanism. |
| RFC6834 | 2013 | LISP | RFC 6834 defines a version-numbering mechanism for LISP EID-to-RLOC mappings to detect stale mappings. That is a mapping-consistency feature, not authentication, integrity or a threat analysis. Security appears only in Section 10 (Security Considerations), which does not count. |
| RFC6903 | 2013 | web linking | RFC 6903 registers five link relation types (about, preview, privacy-policy, terms-of-service, type). It defines no security mechanism, threat analysis or defence. The "privacy-policy" relation only links to a policy document, and the Security Considerations section says there are no additional concerns. |
| RFC6953 | 2013 | PAWS | RFC 6953 sets out the problem statement, use cases and requirements for the whole PAWS protocol. Security shows up as a few requirements (P.3–P.7: authentication, integrity, encryption, privacy) among 16 protocol requirements. The threat model is in Security Considerations, which doesn't count. Security is one ordinary part of the body, so the tags stay. |
| RFC6983 | 2013 | CDN, streaming | RFC 6983 analyses the impact of HTTP Adaptive Streaming on CDNI interfaces across six equal problem areas. URL signing (Section 3.5) is only one of them, a comparison of options rather than a security mechanism the document defines. Its Security Considerations section says it does not discuss security issues, so the document is not about security. |
| RFC7015 | 2013 | IPFIX | RFC 7015 specifies flow aggregation for IPFIX: terminology, an Intermediate Aggregation Process architecture, counter distribution and new Information Elements. It does not define a security mechanism, threat model or defence. Security appears only in Security Considerations and in passing remarks on anonymization and anomaly detection use cases. |
| RFC7016 | 2013 | transport, congestion control, NAT traversal | RTMFP (RFC 7016) specifies a whole transport protocol, and most of the body covers flows, acknowledgements, flow control, congestion control and the NAT-traversal handshake. Its security framework is an ordinary part of the protocol and defines no cryptography, because the Cryptography Profile is left to the application. "Secure" in the title is not what the body is about, so no security tag is added. |
| RFC7022 | 2013 | RTCP | RFC 7022 is about choosing unique RTCP CNAMEs (persistent UUID-based or per-session random identifiers). The body is about identifier uniqueness and synchronisation, not a security mechanism, threat model or defence. Security and privacy appear only in Security Considerations and in a brief remark on per-session CNAMEs. |
| RFC7043 | 2013 | DNS | RFC 7043 defines the EUI48 and EUI64 DNS resource record types. They are encoded as wire and presentation formats, and the document gives a use case and IANA assignments. Its privacy warning appears in the abstract, the introduction and Security Considerations. It defines no security mechanism, threat model or defence, so the document is not about security and the DNS tag stays. |
| RFC7044 | 2014 | SIP | RFC 7044 is about capturing request retargeting history with the History-Info header field. Privacy (the "history" priv-value in Section 10.1) and the security requirements in Appendix A.1 support that mechanism. They are not what the document is about, and the security text otherwise sits in Security Considerations, so I'm keeping the tags as they are. |
| RFC7090 | 2014 | emergency services, SIP | RFC 7090 defines a SIP Priority value for PSAP callbacks. Its subject is emergency call handling. Security appears only in Section 5 (Security Considerations), which covers the threat of spoofed markings and a white-list solution. That is a Security Considerations section, not a substantial part of the main body, so security does not apply. |
| RFC7094 | 2014 | anycast | RFC 7094 is an architectural analysis of IP anycast addressing, covering history, layering, transport and deployment. Security appears only in Section 4.4, headed "Security Considerations", which is a small part of the body and not the document's subject. The document is not about the security of anycast, so I'm leaving the tags as they are. |
| RFC7105 | 2014 | geolocation, HELD | RFC 7105 is about conveying location-related measurement data (LLDP, DHCP, WiFi, cellular, GNSS, DSL) to a LIS and defining its schemas. Its threat model and mitigations are confined to the Security Considerations section, which the instructions say does not make a document about security. |
| RFC7131 | 2014 | SIP | RFC 7131 gives SIP call-flow examples for the History-Info header (retargeting, voicemail, GRUU, aliases). The privacy examples in 3.2 and 3.3 are only two of eleven scenarios, and the document defers security to RFC 7044 in its Security Considerations. Security is not its main subject, so the concern does not apply. |
| RFC7220 | 2014 | PCP | RFC 7220 defines a DESCRIPTION option for PCP mappings, which is a text label with server storage and truncation rules. It adds no authentication, integrity, confidentiality, threat model or attack defence. Privacy and security appear only in its Security Considerations section. |
| RFC7236 | 2014 | HTTP authentication | RFC 7236 only registers existing HTTP authentication schemes in an IANA registry. It defines no security mechanism, threat analysis or defence, and its Security Considerations say there are none related to the registration itself. HTTP authentication is already the right tag. |
| RFC7254 | 2014 | URN | RFC 7254 registers the 'gsma' URN namespace with an 'imei' NSS. Its subject is a namespace and identifier syntax. Security and privacy guidance appears only in Section 8, Security and Privacy Considerations, which does not make the document about security. |
| RFC7255 | 2014 | SIP | RFC 7255 specifies how the GSMA IMEI URN is used as the SIP '+sip.instance' instance-id, with UAC, UAS and registrar procedures. It defines no security mechanism, threat model or attack defence. Privacy and TLS/IPsec protection appear only in Section 8, Security Considerations, which does not make a document about security. |
| RFC7283 | 2014 | DHCPv6 | RFC 7283 specifies how DHCPv6 relays, clients and servers handle unknown message types. Security appears only in its Security Considerations section, so the document is not about security. |
| RFC7293 | 2014 | SMTP, message format | RRVS is an SMTP extension and header field that checks whether a mailbox has had continuous ownership since a given time, to avoid misdelivery after address reassignment. It adds no authentication, integrity or confidentiality mechanism to SMTP. Its security and privacy discussion sits in Sections 13 and 14 (Considerations), and this is a borderline case, so the tags stay as they are. |
| RFC7325 | 2014 | MPLS, MPLS-TP, pseudowire, ECMP, performance measurement | RFC 7325 is about MPLS forwarding compliance and performance (label stacks, multipath hashing, packet rates, OAM). DoS protection takes only Section 2.6.1 plus short lists in 3.6 and 4.6, and the Security Considerations says it "introduces no new security requirements". Security is a minor part of the body, so the tags stay. |
| RFC7339 | 2014 | SIP, congestion control | RFC 7339 is about SIP overload control (resource exhaustion, load feedback via Via parameters, a loss-based throttling algorithm), not a security mechanism. Security and DoS appear only in the Security Considerations section, which the instructions exclude. |
| RFC7343 | 2014 | addressing, HIP, IPv6 | RFC 7343 specifies an IPv6 prefix and hash-based construction of identifiers. Security appears only in the Security Considerations section and in the hash-agility design, and the document defines no security mechanism, threat model or attack defence of its own. The concern does not apply. |
| RFC7406 | 2014 | emergency services | RFC 7406 is mainly an emergency-calling architecture extension for callers who are unauthenticated, have no ASP, or have a zero-balance ASP, with end-host, ISP and ESRP profiles. Its only security mechanism content is the short Section 6.2 on EAP options; the rest is in Security Considerations, which does not count. Security is not a substantial part of the body, so no tag is added. |
| RFC7407 | 2014 | YANG, SNMP, NETCONF | RFC 7407 defines a YANG data model for configuring SNMP engines (Abstract: "configuring SNMP engines"). Security models such as USM, VACM, TSM, TLS and SSH are configured as part of a broad model, but the document defines no security mechanism of its own and is not an analysis or defence. Its main subject is configuration, so the tags stay. |
| RFC7421 | 2015 | IPv6, SLAAC, neighbor discovery | RFC 7421 analyses the fixed 64-bit IID/prefix boundary in IPv6 addressing. Security and privacy come up only in Section 3.4 (ND cache exhaustion as one argument for shorter IIDs), Section 4.5 (a short privacy note) and Section 5 (Security Considerations). They are side topics, not a main subject or a substantial part of the body, so no security tag is warranted. |
| RFC7452 | 2015 | IoT, internet architecture | RFC 7452 is IAB architectural guidance for smart objects, covering communication patterns, protocol reuse, the deployed Internet and design for change. Security and privacy appear only in the Security Considerations and Privacy Considerations sections, plus a bullet in a design checklist. No security mechanism, threat model or defence is a main subject or a substantial part of the body, so security is not added. |
| RFC7459 | 2015 | geolocation, PIDF | RFC 7459 is about uncertainty and confidence in location estimates, with a PIDF-LO confidence element and methods for manipulating estimates. It defines no security mechanism, threat model or attack defence, and security appears only in its Security Considerations section. |
| RFC7536 | 2015 | LMAP, performance measurement | RFC 7536 is a use-case document for LMAP broadband performance measurement (ISP and regulator scenarios). Security and privacy appear only in the Security Considerations section (Section 7), plus brief mentions in the introduction and conclusions, so it is not about security. |
| RFC7544 | 2015 | SIP | The document is about mapping call-diversion information between the Diversion and History-Info header fields. Privacy handling (Section 3.2) applies the existing Privacy mechanism during mapping and defines no security mechanism of its own, and the security discussion is otherwise confined to Security Considerations. In doubt, so the tags stay. |
| RFC7620 | 2015 | NAT, CGN | RFC 7620 is a scenario catalogue about host identification under address sharing, for policy enforcement. It defines no security mechanism, threat model or attack defence, and its Security Considerations section says it raises no security concerns. Privacy appears only as a note on RFC 6967. |
| RFC7704 | 2015 | IETF process | RFC 7704 is about diversity and professional conduct in the IETF community (harassment, bullying, participation norms). It is not about the security of any protocol or system, and "security" appears only in its Security Considerations section, which is about the IETF's credibility. |
| RFC7766 | 2016 | DNS, transport mapping | RFC 7766 is about making TCP mandatory for DNS and about connection handling, pipelining, reordering and length-field handling. Its security content is limited to the Security Considerations section, a DoS note and a slow-read attack remark. It defines no security mechanism, threat model or attack defence of its own, so security is not added. |
| RFC7776 | 2016 | IETF process | RFC 7776 defines procedures for handling harassment reports among IETF participants (Ombudsteam, remedies, appeals). It is about personal conduct, not protocol or network security. "Security" appears only in its Security Considerations section, which is a quotation. |
| RFC7822 | 2016 | NTP | RFC 7822 amends RFC 5905 Section 7.5 on extension field format, unknown-field handling and how extension fields coexist with a MAC. It defines no authentication or integrity mechanism of its own, and its only attack discussion (DDoS, middleboxes) is in Security Considerations. Security is therefore not its main subject, and the NTP tag stands. |
| RFC7852 | 2016 | emergency services, SIP, vCard, geolocation | RFC 7852 defines data blocks and transport mechanisms (Call-Info, PIDF-LO provided-by) for conveying additional emergency call data. Security and privacy appear only in Sections 9 and 10 (Security and Privacy Considerations), and the document does not define a security mechanism, threat model or attack defence of its own. |
| RFC7871 | 2016 | EDNS | RFC 7871 defines the EDNS Client Subnet option so authoritative servers can tailor answers and caches can handle them. It is not a security mechanism. The privacy, birthday-attack and cache-pollution material sits in Section 11 (Security Considerations) and a short Privacy Note, so it does not make the document about security. |
| RFC7937 | 2016 | CDN | RFC 7937 specifies a logging interface: a reference model, a log file format and a feed/pull exchange protocol. Security appears only in Section 7 (Security Considerations) and in the c-groupid anonymization detail. That is not a substantial part of the main body, so the document is not about security. |
| RFC7943 | 2016 | DHCPv6 | RFC 7943 is mainly a DHCPv6 server-side algorithm for stable IPv6 addresses across servers and reinstallations, as its abstract and Section 1 say. Unpredictability and mitigation of tracking and scanning are secondary properties, and the abstract doesn't mention them. Security is otherwise discussed only in Security Considerations, so this is doubtful and the tags stay as they are. |
| RFC7989 | 2016 | SIP, conferencing | RFC 7989 defines the SIP Session-ID header field, an identifier for tracking and troubleshooting sessions. It is not a security mechanism, threat model or defence. Privacy appears only in its Security and Privacy Considerations section, and the UUID rules (version 4/5 to avoid MAC addresses) are a minor part of the body. |
| RFC8000 | 2016 | NFS | RFC 8000 is mainly about deploying NFSv4 identities (name@domain), multi-domain file systems and identity mapping. Its security content (requiring RPCSEC_GSS, banning AUTH_SYS, resolving authorization information) uses existing mechanisms as designed and defines no security mechanism of its own, so it is doubtful that this is a substantial part of the body. Since the instructions say to keep the tags when in doubt, I'm leaving them as they are. |
| RFC8030 | 2016 | web push, HTTP | RFC 8030 specifies the Web Push delivery protocol over HTTP/2 server push. Security appears only in Section 8 (Security Considerations), and the document runs over TLS as designed. It defines no security mechanism of its own, so security is not added. |
| RFC8265 | 2017 | PRECIS | RFC 8265 defines PRECIS profiles for preparing, enforcing and comparing internationalized username and password strings. That is string handling, not a security mechanism, threat model or defence. Security appears in the introduction's motivation and in Security Considerations, and the document uses SASL and HTTP authentication without defining any of it. The existing PRECIS tag stays. |
| RFC8273 | 2017 | SLAAC, neighbor discovery, addressing | RFC 8273 is about assigning each host a unique /64 via unicast RAs and SLAAC, with Neighbor Discovery timer settings. Host isolation is cited as a benefit and the Introduction lists the attacks it prevents, but the body specifies no security mechanism, threat analysis or defence. Security appears only as a benefit and in Security Considerations, so I leave the tags as they are. |
| RFC8275 | 2017 | NFS | RFC 8275 defines the NFSv4.2 mode_umask attribute so inheritable ACEs can override the umask. That is file-permission semantics for creating files, not an authentication, integrity or confidentiality mechanism, a threat analysis or an attack defence. Security appears only in its Security Considerations section, so no security tag is added. |
| RFC8322 | 2018 | Atom | ROLIE is an Atom/AtomPub profile for publishing and discovering security automation information. It defines no security mechanism, threat model or attack defence of its own. Sections 5.3 and 5.4 only require TLS and user authentication as already specified elsewhere, and the rest of the security discussion is in Security Considerations. "Security" here names the content being exchanged, not what the document is about. |
| RFC8324 | 2018 | DNS, IDN, special-use domain names | RFC 8324 surveys the strains between the original DNS design and current expectations: matching, IDN variants, CLASS, special names, root structure and transport. Query privacy (3.5) is one short paragraph among about fifteen topics, and security otherwise appears only in the Security Considerations section. Security is not the main subject or a substantial part of the body, so no security tag is added. |
| RFC8411 | 2018 | IANA | RFC 8411 is an IANA registry-creation document: it transfers an OID range to IANA and sets "Specification Required" allocation policy. It defines no security mechanism, threat analysis or defence. Its Security Considerations section says it "raises no new security considerations". The word "Security" appears only in the registry name. |
| RFC8434 | 2018 | NFS | RFC 8434 sets requirements for pNFS layout types: control protocol, fencing, attribute consistency, and layout-type specifications. Access control and fencing are part of those requirements, but security is not the main subject. Its Security Considerations section only gives a general framework. |
| RFC8437 | 2018 | IMAP | RFC 8437 defines the IMAP UNAUTHENTICATE command for connection reuse, and it is mainly a protocol state-machine and extension-interaction specification. Security appears in the Security Considerations section and as the design rationale in Appendix A. The document doesn't define a security mechanism, threat model or attack defence, and it only uses SASL EXTERNAL and TLS as designed. |
| RFC8455 | 2018 | benchmarking, SDN | RFC 8455 is benchmarking terminology for SDN controller performance. Security appears only as two small metrics (Exception Handling, DoS handling) among many, and in a short Security Considerations section about lab isolation. It defines no security mechanism, threat model or defence, so security is not a substantial subject. |
| RFC8456 | 2018 | benchmarking, SDN | RFC 8456 is a controller performance benchmarking methodology. Security is one of four test categories (Sections 5.3 and A.6: invalid messages and a DoS attack), and it measures performance degradation under attack. It does not define a security mechanism, threat model or defence, so the document is not about security. |
| RFC8464 | 2018 | URN | RFC 8464 registers the '3gpp2' URN namespace and a 'meid' NSS for mobile equipment identifiers. Its main body is namespace syntax, assignment and format. Security and privacy appear only in Section 6, Security and Privacy Considerations, which does not make the document about security. |
| RFC8465 | 2018 | SIP, cdma2000 | RFC 8465 specifies how the MEID URN is used as a SIP Instance ID (UAC, UAS and registrar procedures). Its main subject is identifier use, not a security mechanism or threat analysis. Privacy and TLS appear only in the Security Considerations section, and the GRUU obfuscation is a single sentence, not a substantial part of the body. |
| RFC8495 | 2018 | EPP | RFC 8495 defines an EPP extension for passing an Allocation Token in commands, which is a provisioning mapping. The token is described as a credential, but the document defines no security mechanism of its own. It says it provides no security services beyond EPP, and its security guidance on tokens appears only in Security Considerations. |
| RFC8497 | 2018 | SIP | RFC 8497 defines a "logme" Session-ID parameter that marks SIP dialogs for diagnostic logging and testing. It is an operations and diagnostics mechanism, not authentication, integrity, confidentiality, a threat model or an attack defence. Security and privacy appear only in the Security and Privacy Considerations sections. |
| RFC8498 | 2019 | SIP | RFC 8498 defines the "orig-cdiv" session case parameter for the P-Served-User header, with proxy behaviour, ABNF fixes and call flows for call diversion. It is a service-routing extension, not a security mechanism, threat analysis or defence. Security appears only in the Security Considerations section and in the trust-domain applicability note, and the privacy example only shows History-Info privacy being applied. |
| RFC8517 | 2019 | TCP, transport | RFC 8517 is an inventory of operator-motivated middlebox functions (measurement, NAT, PEPs, shaping, MPTCP proxies) to inform transport design. Security appears only in the attack detection and DDoS scrubbing subsections and in Security Considerations, and neither is a substantial part of the main body. |
| RFC8539 | 2019 | DHCPv6, softwire | RFC 8539 defines DHCPv6 and DHCPv4 options for provisioning softwires. Security appears only in Section 9 (Security Considerations and Client Privacy Considerations), and the body is about provisioning, not about a security mechanism. |
| RFC8558 | 2019 | transport, internet architecture | RFC 8558 is about implicit and explicit path signals in transport protocols, and how encrypting transport headers removes them. It defines no security mechanism, threat model or attack defence. Its confidentiality and integrity advice in Section 4 is a design principle for signalling, and the security discussion sits in Security Considerations, so security is not its subject. |
| RFC8600 | 2019 | XMPP | RFC 8600 is an applicability statement for carrying security incident reports over XMPP pub-sub and service discovery. It does not define a security mechanism for XMPP, and its security analysis (trust model, threats, countermeasures) sits wholly inside Section 8, Security Considerations. That falls under "security only in Security Considerations", so none of the security criteria are met, and I am keeping the tags as they are. |
| RFC8602 | 2019 | TRIP | RFC 8602 only changes IANA registry rules so postal addresses are no longer collected for TRIP registrations. Privacy is the motive, but the document has no security or privacy mechanism, threat analysis or defence. Its Security Considerations section says "No security impacts of this change have been identified." |
| RFC8605 | 2019 | RDAP, vCard | RFC 8605 defines a vCard property (CONTACT-URI) and a parameter (CC) so RDAP responses meet ICANN's registration data requirements. It is about contact data representation, not a security mechanism, threat model or defence. Security appears only in the Security Considerations section. |
| RFC8618 | 2019 | DNS, packet capture | RFC 8618 defines a DNS packet capture format. Security appears only in a two-line Security Considerations section and in the Privacy Considerations section, which covers anonymization flags and defers to other documents. No substantial part of the body defines a security mechanism, threat model or attack defence. |
| RFC8674 | 2019 | HTTP | RFC 8674 defines a "safe" Prefer preference for avoiding objectionable content, which is a content-filtering hint and not a security mechanism. Security appears only in its Security Considerations section, which says the preference "is not a secure mechanism". |
| RFC8767 | 2020 | DNS | RFC 8767 specifies resolver cache behaviour (serve-stale) and amends the TTL definitions. DoS resilience is only one stated motivation, and the security issues appear only in Security Considerations. It defines no security mechanism, threat model or attack defence of its own. |
| RFC8768 | 2020 | CoAP | RFC 8768 defines a CoAP Hop-Limit option to prevent and detect proxy forwarding loops. This is a loop-prevention and troubleshooting feature, not a security mechanism, threat analysis or attack defence. Security appears only in the Security Considerations section (topology probing, diagnostic leakage), and the DDoS mention is just the motivating use case. |
| RFC8793 | 2020 | ICN | RFC 8793 is a terminology glossary for CCNx and NDN. Its data-centric security section (3.7) is one small category among many, and the Security Considerations section defers to other specifications. Security is not its main subject or a substantial part of its body. |
| RFC8805 | 2020 | geolocation, CSV | RFC 8805 defines a CSV format for self-published IP geolocation feeds. Security and privacy appear only in short consumer guidance (Section 3.1 on feed integrity, Section 3.2 on authority verification), in Section 4 (Privacy Considerations) and in Section 6 (Security Considerations). It defines no security mechanism, threat model or attack defence of its own, so the existing tags stay. |
| RFC8817 | 2020 | RTP payload format | RFC 8817 defines an RTP payload format for the TSVCIS speech codec: bitstream layouts, media type, SDP mapping, PLC. Security appears only in the Security Considerations section and in passing background about SRTP and link encryption. It defines no security mechanism of its own, so no security tag is needed. |
| RFC8841 | 2021 | SDP, SCTP | RFC 8841 defines SDP proto values, the sctp-port and max-message-size attributes, and offer/answer procedures for SCTP-over-DTLS. DTLS is used as designed, and the fingerprint and certificate handling is delegated to RFC 8122 and RFC 8842. Its Security Considerations section only points to other documents, so the document is not about security. |
| RFC8890 | 2020 | internet architecture | RFC 8890 is an IAB statement on prioritizing end-user interests in IETF decisions. It is about governance and architectural principle, not the security of a protocol. Security appears only in the Security Considerations section and in passing references to other documents. |
| RFC8942 | 2021 | HTTP, content negotiation | RFC 8942 defines the Client Hints framework and the Accept-CH header for proactive content negotiation. Privacy and fingerprinting appear mainly as motivation and in Security Considerations, which the instructions exclude. The body does not specify a security mechanism, threat model or attack defence. |
| RFC8948 | 2020 | DHCPv6 | RFC 8948 defines a DHCPv6 option (QUAD) for choosing SLAP quadrants for MAC address assignment. That is address allocation, not a security mechanism, threat analysis or defence. Security appears only in the Security Considerations section, which refers to other RFCs, and privacy only as a motivating scenario. |
| RFC8955 | 2020 | BGP flowspec | RFC 8955 specifies the BGP Flow Specification NLRI and its filtering actions. DoS/DDoS mitigation is one stated application, next to BGP/MPLS VPN filtering and SDN/NFV traffic control. The body is encoding, ordering, validation and actions, and the security discussion is confined to Section 12, so security is not a main subject and the tags stay. |
| RFC8979 | 2021 | SFC | RFC 8979 defines two NSH Context Headers (Subscriber Identifier, Performance Policy Identifier) for policy enforcement in SFC. It specifies no security mechanism of its own. Privacy and security appear only in the Security Considerations and in a recommendation to obfuscate identifiers, so it is not about security. |
| RFC8990 | 2021 | autonomic networking | RFC 8990 specifies GRASP, a whole signaling protocol for discovery, synchronization and negotiation. It defines no security mechanism of its own and explicitly relies on an external substrate such as the ACP. Security appears in 2.5.1 and in the Security Considerations section, which doesn't make it the subject. |
| RFC8991 | 2021 | autonomic networking | RFC 8991 is a conceptual API for ASAs to call the GRASP module (registration, discovery, negotiation, flooding). It says the API "has no explicit security features" and relies on the ACP for security. Security appears only in the Security Considerations section, so it isn't about security. |
| RFC9000 | 2021 | QUIC | RFC 9000 specifies the complete QUIC v1 transport protocol (streams, flow control, connections, migration, packet formats). Security is one ordinary part: address validation and anti-amplification (Section 8) is a small slice, the handshake crypto is delegated to QUIC-TLS, and the attack analysis is in Security Considerations. This is a whole-protocol spec, and the doubt rule says to keep. |
| RFC9003 | 2021 | BGP | RFC 9003 defines a free-form operator message in the BGP Cease NOTIFICATION for administrative shutdown or reset. It is an operational and communication feature, not a security mechanism, threat analysis or attack defence. Security appears only in the Security Considerations section. |
| RFC9039 | 2021 | URN | RFC 9039 registers the "dev" URN namespace for device identifiers. Security and privacy appear only in Section 3.4 and Section 6 (Security Considerations), and no part of the main body defines a security mechanism, threat model or defence. |
| RFC9117 | 2021 | BGP flowspec, route server | RFC 9117 mainly revises the route-feasibility and AS_PATH validation rules for BGP Flow Specification NLRIs, so that a route controller can originate them and route servers can carry them. Security is the reason for the validation rules, but the body is about route validation procedure, and the security discussion is in Section 4.2's explanations and in Security Considerations. That is not enough to call it about security, and I kept the tags as they are. |
| RFC9171 | 2022 | DTN, URI | RFC 9171 specifies the whole Bundle Protocol, and its introduction says the mechanisms for securing bundles en route are out of scope. Security is covered only in the Security Considerations section and in the per-scheme URI security fields, with BPSec specified in RFC 9172, so the concern does not apply. |
| RFC9177 | 2022 | CoAP, congestion control | RFC 9177 defines CoAP Q-Block1/Q-Block2 options for block-wise transfer over NON messages, with loss recovery and congestion control. Security appears only in Section 11 (Security Considerations) and in brief NoSec/OSCORE remarks. It is not a security mechanism or a threat analysis, so no security tag is added. |
| RFC9217 | 2022 | internet architecture | RFC 9217 poses open research questions on path-aware networking architecture (path properties, selection, interfaces, operation, deployment). Security appears only in the Security Considerations section and in brief remarks on trustworthiness and privacy within individual questions. It is not about the security of a protocol, so security is not added. |
| RFC9312 | 2022 | QUIC, network management, performance measurement | RFC 9312 is a manageability "user's manual" for QUIC's wire image and the network operations it affects. It does not define a security mechanism, threat model or attack defence. Section 4.7 on DDoS mitigation is one of ten management tasks, and the claim that the whole document is security-relevant appears only in Security Considerations. |
| RFC9322 | 2022 | performance measurement, OAM | RFC 9322 defines Loopback and Active flags for IOAM trace options, which is an OAM and measurement mechanism. Security appears only in Section 8 (Security Considerations), so the main subject is not security. The amplification and DDoS discussion sits only there, and rate limits are framed as performance controls. |
| RFC9327 | 2022 | NTP | RFC 9327 documents the NTP mode 6 control message and mode 7 remote facility formats, status words and commands for monitoring and controlling NTP daemons. The vulnerability and amplification discussion appears only in Section 6, Security Considerations, and the body defines no security mechanism of its own. Under the rules, that does not make it about security. |
| RFC9340 | 2023 | internet architecture | RFC 9340 is about quantum internet architecture (entanglement, repeaters, principles). Security is one goal among six in Section 6.1 and is otherwise addressed only in Security Considerations. It defines no security mechanism, threat model or defence of its own, so it is not about security. |
| RFC9389 | 2023 | NomCom | RFC 9389 defines NomCom volunteer eligibility criteria, which is an IETF governance process and not protocol security. Its capture-threat analysis sits only in the Security Considerations section and concerns the selection process, not security of a protocol or architecture. |
| RFC9518 | 2023 | internet architecture, internet governance | RFC 9518 is about centralization and decentralization of Internet functions and the role of standards bodies, not about the security of any protocol. Security appears only in a brief Security Considerations section and in passing examples such as monoculture and encryption. |
| RFC9536 | 2024 | RDAP | RFC 9536 defines a reverse-search query extension for RDAP: path segments, help-response discovery, property mapping and IANA registries. Privacy and access control appear only in the Privacy and Security Considerations sections and in an informative appendix, not in the main body. It does not define a security mechanism, so the RDAP tag stays as it is. |
| RFC9537 | 2024 | RDAP | RFC 9537 defines a "redacted" member and four redaction methods that signal which RDAP fields were removed or replaced. It is a response-format extension and adds no authentication, integrity, confidentiality, threat analysis or attack defence. Its Security Considerations section says it provides no security services beyond RFC 9083. The existing RDAP tag stays. |
| RFC9556 | 2024 | IoT | RFC 9556 is an IRTF survey of IoT edge computing challenges, use cases and functional components. Privacy and security is one driver (Section 3.4), but the body is not a security mechanism, threat model or defence. Security appears mainly in a brief Security Considerations section and as a few challenge bullets, so the IoT tag stays as it is. |
| RFC9607 | 2024 | RTP payload format, media types | RFC 9607 defines the RTP payload format and media subtypes for SCIP and treats the encrypted payload as opaque. It says it cannot verify any security claims, and it defines no authentication, encryption or attack defence of its own. Security appears only in the SCIP name and in Security Considerations. |
| RFC9663 | 2024 | DHCPv6, addressing | RFC 9663 is a deployment model for per-client prefix allocation with DHCPv6-PD, aimed at scalability and network extension. Its antispoofing section (Section 10), Privacy Considerations (Section 13) and Security Considerations (Section 15) are short and secondary to that subject, so security is not a substantial part of the main body. I'm keeping the tags as they are. |
| RFC9669 | 2024 | eBPF | RFC 9669 specifies the BPF instruction set: encoding, arithmetic, jump, load/store and atomic instructions, conformance groups and IANA registries. Security appears only in the Security Considerations section, and no security mechanism is defined in the body, so the document is not about security. |
| RFC9670 | 2024 | JMAP | RFC 9670 defines a data model for sharing data between users (Principal, ShareNotification, isSubscribed/myRights/shareWith). Its permission model is a data-sharing framework, not a security mechanism defined for JMAP. Security appears only in Section 6, Security Considerations. |
| RFC9672 | 2024 | WiFi | RFC 9672 is a short administrative document that transfers maintenance of OWE (RFC 8110) to the IEEE 802.11 WG. It defines no security mechanism, threat analysis or defence of its own, and its Security Considerations says it adds nothing new. Its main subject is the transfer of work, not security. |
| RFC9686 | 2024 | DHCPv6 | RFC 9686 defines a DHCPv6 address registration mechanism for logging and troubleshooting. Security appears only in its Security Considerations section, and the document itself says it is not a strong security mechanism and must not be used for authentication or authorization. It is not about security. |
| RFC9775 | 2025 | internet governance, accessibility | RFC 9775 is a code of conduct covering harassment, research integrity, ethics, inclusive language and accessibility. Security appears only in its Security Considerations section, which says the document "does not directly affect the security of the Internet". It is not about the security of any protocol, so the tags stay as they are. |
| RFC9969 | 2026 | web, workshop reports | RFC 9969 is a workshop report on AI opt-out preference signalling (crawl vs inference time, attachment, vocabulary). It does not cover a security mechanism, threat model or defence. Its Security Considerations section says it "does not impact the security of the Internet". Trust and enforcement come up only as publisher-preference issues, and enforcement and crawler authentication are explicitly out of scope. |
| RFC9978 | 2026 | BFD | The document is about measuring BFD control packet loss (stability) with meticulous sequence numbers. The NULL Auth Type it defines "provides none of the protections desired for authentication" and exists only to carry a sequence number. The security discussion sits in Security Considerations, so the document is not about security. |
| RFC10040 | 2026 | LISP, geolocation | RFC 10040 defines a LISP Geo-Location LCAF type for Geo-Points and Geo-Prefixes. Security and privacy appear only in the Security and Privacy Considerations sections, and the document defines no security mechanism of its own. It relies on LISP-SEC and ECDSA-AUTH as designed. |

## Decision

- 2026-12-21 **applied** by Jay Daley: RFC521, RFC706, RFC1351, RFC1352, RFC1472, RFC1535, RFC1910, RFC1968, RFC2069, RFC2086, RFC2480, RFC2520, RFC2574, RFC2577, RFC2617, RFC2649, RFC2755, RFC2946, RFC2950, RFC3012, RFC3207, RFC3310, RFC3324, RFC3329, RFC3335, RFC3341, RFC3520, RFC3837, RFC3893, RFC3964, RFC4030, RFC4081, RFC4131, RFC4169, RFC4225, RFC4261, RFC4285, RFC4314, RFC4449, RFC4721, RFC4866, RFC4895, RFC4902, RFC5025, RFC5042, RFC5062, RFC5360, RFC5379, RFC5418, RFC5419, RFC5425, RFC5458, RFC5517, RFC5539, RFC5591, RFC5592, RFC5618, RFC5619, RFC5713, RFC5722, RFC5848, RFC5876, RFC5925, RFC5927, RFC5953, RFC5961, RFC5991, RFC6013, RFC6056, RFC6065, RFC6169, RFC6181, RFC6257, RFC6353, RFC6404, RFC6528, RFC6583, RFC6618, RFC6622, RFC6704, RFC6720, RFC6946, RFC6978, RFC7166, RFC7182, RFC7199, RFC7235, RFC7376, RFC7378, RFC7384, RFC7397, RFC7430, RFC7486, RFC7589, RFC7615, RFC7616, RFC7617, RFC7652, RFC7739, RFC7744, RFC7804, RFC7858, RFC7873, RFC8053, RFC8061, RFC8076, RFC8116, RFC8241, RFC8292, RFC8315, RFC8467, RFC8547, RFC8747, RFC8807, RFC8915, RFC8932, RFC8945, RFC8959, RFC9076, RFC9109, RFC9145, RFC9154, RFC9156, RFC9172, RFC9175, RFC9202, RFC9235, RFC9303, RFC9353, RFC9430, RFC9431, RFC9458, RFC9523, RFC9539, RFC9575, RFC9729, RFC9770, RFC9931, RFC9985 (not applied: RFC1028, RFC1057, RFC1172, RFC1194, RFC1196, RFC1204, RFC1258, RFC1282, RFC1339, RFC1353, RFC1388, RFC1445, RFC1447, RFC1503, RFC1677, RFC1723, RFC1909, RFC2261, RFC2271, RFC2276, RFC2329, RFC2447, RFC2570, RFC2571, RFC2576, RFC2729, RFC2779, RFC3046, RFC3083, RFC3154, RFC3238, RFC3411, RFC3487, RFC3651, RFC3652, RFC3689, RFC3835, RFC3892, RFC4083, RFC4119, RFC4130, RFC4244, RFC4417, RFC4651, RFC4777, RFC487, RFC4889, RFC4916, RFC5027, RFC5039, RFC5164, RFC5363, RFC5880, RFC6261, RFC6429, RFC6708, RFC6753, RFC7413, RFC8046, RFC8482, RFC8572, RFC8833, RFC8995, RFC9365). Primary additions only (Jay Daley, 21 Dec 2026): the 64 additions the reviewer marked secondary are not applied.
- 2026-12-21 **reverted** by Jay Daley: RFC521, RFC706, RFC1351, RFC1352, RFC1472, RFC1535, RFC1910, RFC1968, RFC2069, RFC2086, RFC2480, RFC2520, RFC2574, RFC2577, RFC2617, RFC2649, RFC2755, RFC2946, RFC2950, RFC3012, RFC3207, RFC3310, RFC3324, RFC3329, RFC3335, RFC3341, RFC3520, RFC3837, RFC3893, RFC3964, RFC4030, RFC4081, RFC4131, RFC4169, RFC4225, RFC4261, RFC4285, RFC4314, RFC4449, RFC4721, RFC4866, RFC4895, RFC4902, RFC5025, RFC5042, RFC5062, RFC5360, RFC5379, RFC5418, RFC5419, RFC5425, RFC5458, RFC5517, RFC5539, RFC5591, RFC5592, RFC5618, RFC5619, RFC5713, RFC5722, RFC5848, RFC5876, RFC5925, RFC5927, RFC5953, RFC5961, RFC5991, RFC6013, RFC6056, RFC6065, RFC6169, RFC6181, RFC6257, RFC6353, RFC6404, RFC6528, RFC6583, RFC6618, RFC6622, RFC6704, RFC6720, RFC6946, RFC6978, RFC7166, RFC7182, RFC7199, RFC7235, RFC7376, RFC7378, RFC7384, RFC7397, RFC7430, RFC7486, RFC7589, RFC7615, RFC7616, RFC7617, RFC7652, RFC7739, RFC7744, RFC7804, RFC7858, RFC7873, RFC8053, RFC8061, RFC8076, RFC8116, RFC8241, RFC8292, RFC8315, RFC8467, RFC8547, RFC8747, RFC8807, RFC8915, RFC8932, RFC8945, RFC8959, RFC9076, RFC9109, RFC9145, RFC9154, RFC9156, RFC9172, RFC9175, RFC9202, RFC9235, RFC9303, RFC9353, RFC9430, RFC9431, RFC9458, RFC9523, RFC9539, RFC9575, RFC9729, RFC9770, RFC9931, RFC9985. To apply again without RFC 4261, 5539 and 7589 (Jay Daley, 21 Dec 2026).
- 2026-12-21 **applied** by Jay Daley: RFC521, RFC706, RFC1351, RFC1352, RFC1472, RFC1535, RFC1910, RFC1968, RFC2069, RFC2086, RFC2480, RFC2520, RFC2574, RFC2577, RFC2617, RFC2649, RFC2755, RFC2946, RFC2950, RFC3012, RFC3207, RFC3310, RFC3324, RFC3329, RFC3335, RFC3341, RFC3520, RFC3837, RFC3893, RFC3964, RFC4030, RFC4081, RFC4131, RFC4169, RFC4225, RFC4285, RFC4314, RFC4449, RFC4721, RFC4866, RFC4895, RFC4902, RFC5025, RFC5042, RFC5062, RFC5360, RFC5379, RFC5418, RFC5419, RFC5425, RFC5458, RFC5517, RFC5591, RFC5592, RFC5618, RFC5619, RFC5713, RFC5722, RFC5848, RFC5876, RFC5925, RFC5927, RFC5953, RFC5961, RFC5991, RFC6013, RFC6056, RFC6065, RFC6169, RFC6181, RFC6257, RFC6353, RFC6404, RFC6528, RFC6583, RFC6618, RFC6622, RFC6704, RFC6720, RFC6946, RFC6978, RFC7166, RFC7182, RFC7199, RFC7235, RFC7376, RFC7378, RFC7384, RFC7397, RFC7430, RFC7486, RFC7615, RFC7616, RFC7617, RFC7652, RFC7739, RFC7744, RFC7804, RFC7858, RFC7873, RFC8053, RFC8061, RFC8076, RFC8116, RFC8241, RFC8292, RFC8315, RFC8467, RFC8547, RFC8747, RFC8807, RFC8915, RFC8932, RFC8945, RFC8959, RFC9076, RFC9109, RFC9145, RFC9154, RFC9156, RFC9172, RFC9175, RFC9202, RFC9235, RFC9303, RFC9353, RFC9430, RFC9431, RFC9458, RFC9523, RFC9539, RFC9575, RFC9729, RFC9770, RFC9931, RFC9985 (not applied: RFC1028, RFC1057, RFC1172, RFC1194, RFC1196, RFC1204, RFC1258, RFC1282, RFC1339, RFC1353, RFC1388, RFC1445, RFC1447, RFC1503, RFC1677, RFC1723, RFC1909, RFC2261, RFC2271, RFC2276, RFC2329, RFC2447, RFC2570, RFC2571, RFC2576, RFC2729, RFC2779, RFC3046, RFC3083, RFC3154, RFC3238, RFC3411, RFC3487, RFC3651, RFC3652, RFC3689, RFC3835, RFC3892, RFC4083, RFC4119, RFC4130, RFC4244, RFC4261, RFC4417, RFC4651, RFC4777, RFC487, RFC4889, RFC4916, RFC5027, RFC5039, RFC5164, RFC5363, RFC5539, RFC5880, RFC6261, RFC6429, RFC6708, RFC6753, RFC7413, RFC7589, RFC8046, RFC8482, RFC8572, RFC8833, RFC8995, RFC9365). Primary additions only, and not RFC 4261, 5539 and 7589, which only run a protocol over TLS as TLS is designed to be used (Jay Daley, 21 Dec 2026). The 64 additions the reviewer marked secondary are not applied.
