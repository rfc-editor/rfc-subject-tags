# Review 2026-12-17-relations-rulings: proposed changes

600 RFCs, from results.json of 2026-12-17. Each: the tags before and after, the reviewer's reasoning, and each tag removed (with its relation) or added (with its quote).

## RFC3 (1969) Documentation conventions

RFC series, ARPANET → RFC series

RFC 3 sets out the conventions for the RFC notes: their content, form and distribution. It is about the RFC series. The ARPANET is only the background of the working group, and the document defines no ARPANET protocol, so that tag is a mention. IETF process and internet history stay rejected.

- remove **ARPANET** (mentions): The network and its working group are only the setting; the document specifies no ARPANET protocol or operation. Second opinion: **keep**. The ARPANET topic explicitly covers its "working notes", and RFC 3 is an early Network Working Group note about documenting the HOST software and network experiments. A reader browsing ARPANET history would expect to find it, so it is about the ARPANET effort and not just set in it.

## RFC33 (1970) New Host-Host Protocol

NCP, ARPANET, Telnet → NCP, ARPANET

RFC 33 specifies the ARPANET HOST-HOST protocol implemented by the NCP (sockets, connections, control commands), so NCP is about and ARPANET is implied by it. The TELNET subsystem is a sketched example of a user-level program built over the network system calls (section "USER LEVEL SOFTWARE"), so it uses rather than specifies Telnet.

- remove **Telnet** (uses): TELNET is shown as an example subsystem built on the NCP system calls, with a sample dialog, but the protocol is not specified here. Second opinion: **agrees**. The TELNET section is a sample subsystem built over the NCP system calls, described as a minimal shell program with an illustrative dialog. The RFC doesn't specify the Telnet protocol, so it uses Telnet and isn't about it.

## RFC98 (1971) Logger Protocol Proposal

ARPANET, NCP, ASCII → ARPANET, ASCII

RFC 98 proposes a Logger Protocol, an ARPANET host-level login protocol that endorses RFC 80's initial connection over NCP and defines an ASCII transaction-block format. ARPANET is about. NCP is used for the connection setup, but the document doesn't change or specify NCP. ASCII is mandated as the login character set, and the document discusses line-ending conventions and escape sequences, so that is a real choice of character set and stays about.

- remove **NCP** (uses): It restates RFC 80's connection sequence using NCP control messages (RTS, STR, CLS) as designed, without changing or specifying NCP. Second opinion: **keep**. The document is an ARPANET host-level logger protocol whose connection phase and disconnect rules are NCP-level. It restates RFC 80's RTS/STR/CLS sequences with message formats and socket conventions, and covers when and how to close under NCP. An NCP page reader would expect this early NCP-level working note, and the removal is not clearly justified, so keep.

## RFC100 (1971) Categorization and guide to NWG/RFCs

ARPANET, NCP, Telnet, RFC series, internet history → ARPANET, RFC series, internet history

RFC 100 is a catalogue/guide to the early NWG/RFC series, so under ruling 3 the subjects it lists (NCP, TELNET, graphics, clocks) are mentions; only the document as a whole (ARPANET notes, the RFC series, early history) is about. NCP and Telnet are removed; the rejected tags stay rejected.

- remove **NCP** (mentions): NCP is a recurring subject listed in the catalogue, but the document is a guide to the RFC series, so it is a mention. Second opinion: **agrees**. RFC 100 is a catalogue and guide to the NWG/RFC series; under the survey/catalogue ruling, the subjects it lists (including the Host/Host protocol and NCP implementations) are mentions, and only the guide itself (RFC series, ARPANET) is about.
- remove **Telnet** (mentions): TELNET is one catalogued subcategory (D.3) summarized in the guide, so only a mention. Second opinion: **agrees**. TELNET is just one subcategory (D.3) of the catalogue, summarized briefly among many; per the survey/catalogue ruling listed subjects are mentions, not the subject of the document as a whole.

## RFC111 (1971) Pressure from the Chairman

NCP, Telnet → NCP, ARPANET

The memo is an administrative demand for NCP and Telnet implementation schedules at ARPANET sites, with John Heafner to monitor progress. It is about the ARPANET host rollout as a whole, so ARPANET is about. NCP is kept. It cites the NCP specification (Document #1 as modified by RFC 107), and the memo is about deploying it. Telnet is only one of several scheduled items and the memo doesn't specify or change it, so it is a mention.

- remove **Telnet** (mentions): Telnet appears as a scheduled deliverable. The memo adds nothing about the protocol, so a Telnet page reader would learn nothing from it. Second opinion: **keep**. The memo is about schedules for implementing NCP and Telnet (user-Telnet, server-Telnet, login documentation) as a paired deliverable. Telnet is a co-subject of the deployment push, not just a passing mention, and a reader of Telnet history would want it. The memo isn't a survey or catalogue.
- add **ARPANET** (primary): The memo is about rolling out host protocols across ARPANET sites, with liaison contacts and a monitor, so the network's own operations are the subject, not just an ancestor of NCP. Quote (Body): "It is time to set serious schedules for the implementation of NCP's  and Telnets."

## RFC162 (1971) NETBUGGER3

ARPANET, NCP, RJE → ARPANET, NCP

RFC 162 announces NETBUGGER3, an ARPANET debugging and simulation tool working at the NCP connection level. The ARPANET and NCP tags stay. RJE is only the motivating example (an RJE FILENET being debugged), so it is a mention. ASCII, EBCDIC and Telnet are display options or a way to log in, so they stay rejected.

- remove **RJE** (mentions): An RJE FILENET is only the example the author was debugging; the tool is generic and is not about RJE. Second opinion: **agrees**. The tool is a generic third-level debugger/simulator for host-host protocols. An RJE FILENET is only the author's motivating example and a hypothetical user's case; the document doesn't specify or extend RJE, so RJE is a mention.

## RFC295 (1972) Report of the Protocol Workshop, 12 October 1971

NCP, Telnet, ARPANET → ARPANET

RFC 295 is a workshop report covering several ARPANET protocols (IMP-Host, Host-Host, ICP, Telnet). Under the workshop-report ruling, the individual protocols it reports on are mentions, even with their own sections. Only ARPANET, the workshop's overall subject, is about.

- remove **NCP** (mentions): The Host-Host section is one of several reported topics in a workshop report, so NCP is a mention under the ruling, though it is the longest section. Second opinion: **keep**. Host-Host (NCP) is the core of the report, and the ICP section is also NCP-level. It records decisions that change NCP's own behaviour, such as prohibiting spontaneous RET, ERP and RRP, restricting ECO, and how to handle unmatched CLS and ERR. That makes it about NCP rather than a bare mention, and it was the tagger's primary tag.
- remove **Telnet** (mentions): Telnet is one of the protocols the workshop reported on, with its own section, which the workshop-report ruling treats as a mention. Second opinion: **agrees**. Telnet is one of four protocol areas the workshop covered. Its section is a short list of open clarifications plus a few agreements, and the document is a general workshop report. Under the workshop-report ruling that makes Telnet a mention.
- note: flag: removes NCP, the tagger's primary tag

## RFC309 (1972) Data and File Transfer Workshop Announcement

FTP, ARPANET, RJE → FTP, ARPANET

The document announces a workshop to revise the ARPANET data and file transfer protocols (RFC 264 and RFC 265). FTP is the workshop's own subject, and it is an ARPANET working note. RJE, Telnet, NCP and ASCII are only listed constituencies, talks or discussion items, which count as mentions under the workshop-report ruling.

- remove **RJE** (mentions): Remote job entry is one listed constituency, with two talks and some suggested readings, in a workshop whose subject is data and file transfer. Second opinion: **agrees**. This is a workshop announcement on data and file transfer protocols (DTP/FTP). RJE is only one constituency, with two talks and some suggested readings. Under the ruling on workshop reports, listed subjects are mentions, and only the workshop's own subject is about.

## RFC355 (1972) Response to NWG/RFC 346

Telnet, satellite → Telnet, satellite, ARPANET

This 1972 ARPANET working note asks where terminal echoing should be done (User TELNET, TIP or IMP) given satellite delay on the planned Hawaii link. Telnet and satellite remain about. ARPANET is added as about, since the note is about the ARPANET's host and network behaviour (TIP, IMP, User TELNET).

- add **ARPANET** (secondary): It is an ARPANET working note on echoing across TIPs, IMPs and User TELNETs in the network's operation, which fits the ARPANET topic of host and network protocols and working notes. Quote (Page 1): "the University of Hawaii will, by the end of this year, be linked to the ARPANET via satellite"

## RFC644 (1974) On the problem of signature authentication for network mail

email, authentication, ARPANET → email, authentication, email authentication

The note is about authenticating the sender signature of network mail, using ARPANET reserved sockets and ICP. Email and authentication are the subject. ARPANET is used as the environment, not changed or analysed, so it is uses/mentions-level. NCP and FTP are only the substrate.

- remove **ARPANET** (uses): It relies on ARPANET host-socket conventions and ICP as they were designed, proposing a reserved-socket mail convention rather than changing or analysing ARPANET itself. Second opinion: **keep**. This is a 1974 ARPANET working note. It proposes a host-agreed convention that reserves sockets in ARPANET's own socket space and extends how the host-socket and ICP conventions are used for authentication. It also assigns specific socket numbers for a TENEX experiment, so it is more than plain use of ARPANET, and a reader of the ARPANET page would expect it.
- add **email authentication** (secondary): The document is squarely about authenticating the origin of mail (anti-forgery of the FROM signature), which fits this topic despite predating SPF/DKIM. Quote (1. The Problem): "How can the recipient of a network mail message be "certain" that the signature (e.g., the name in the "FROM" field) is authentic"

## RFC679 (1975) February, 1975, survey of New-Protocol Telnet servers

Telnet, ARPANET → Telnet

RFC 679 is a survey tabulating which ARPANET hosts run Old- or New-Protocol Telnet servers and which Telnet options they implement. Telnet is the subject of the survey as a whole, so it stays about. Under the survey ruling, the ARPANET hosts it lists are only mentions.

- remove **ARPANET** (mentions): ARPANET hosts are only the entries listed in the survey table; the document is not about the ARPANET itself. Second opinion: **agrees**. The document is a survey of Telnet servers; under the ruling on surveys, the ARPANET hosts it lists are mentions. The document is about Telnet server implementations, not the ARPANET itself.

## RFC701 (1974) August, 1974, survey of New-Protocol Telnet servers

Telnet, ARPANET → Telnet

The document is a status survey of new-protocol Telnet servers on ARPANET hosts. Under the survey ruling, the subject of the whole document (Telnet) is about, while subjects it lists or reports on (ARPANET hosts) are mentions. NCP and internet history are not what it is about.

- remove **ARPANET** (mentions): The ARPANET hosts are only the sites being surveyed; in a survey, listed subjects are mentions, and the document is not about the network itself. Second opinion: **agrees**. This is a survey/status report of Telnet servers; the ARPANET hosts are just the surveyed sites. Under the ruling, subjects a survey lists are mentions, and the document's own subject is Telnet, not the network itself.

## RFC703 (1975) July, 1975, survey of New-Protocol Telnet Servers

Telnet, ARPANET → Telnet

RFC 703 is a survey/status report of which ARPANET hosts run New-Protocol TELNET servers and which options they support. Under the survey ruling, listed subjects are mentions unless they are the document's whole subject; Telnet is the whole subject and stays about, while ARPANET is only the setting (hosts on the network), so it is a mention.

- remove **ARPANET** (mentions): ARPANET hosts are merely the sites surveyed; the document is not about the network itself, and under the survey ruling this is a mention. Second opinion: **agrees**. This is a survey of TELNET server implementations across hosts. Under the survey ruling, the ARPANET hosts are only the sites surveyed, so ARPANET is a mention. The document is about Telnet, not the network itself.

## RFC762 (1980) Assigned numbers

IANA, ARPANET → IANA

RFC 762 is an Assigned Numbers registry listing; the registry itself (IANA) is the subject. ARPANET link numbers and the ARPANET network are listed entries, so under the registry-listing ruling ARPANET is a mention, as are TCP, IPv4 and the others.

- remove **ARPANET** (mentions): ARPANET link numbers and sockets are subjects listed in a registry; under the ruling listed subjects are mentions, though the registry has a link-number section. Second opinion: **keep**. This is the registry of ARPANET-era numbers, not a survey that only lists ARPANET among other subjects. It allocates values in ARPANET's own namespaces: the Host/IMP link numbers, AHHP sockets and the ARPANET network number. Its references come from the ARPANET Protocol Handbook. A reader browsing ARPANET would want it, and when in doubt the tag stays.

## RFC770 (1980) Assigned numbers

ARPANET, IANA, IPv4 → IANA

RFC 770 is an Assigned Numbers registry listing (network numbers, IP versions, protocol numbers, ports/sockets, link numbers). Under the ruling on registry listings, only the registry itself (IANA) is about; the ARPANET, IPv4, TCP, FTP and addressing entries are listed subjects and so are mentions.

- remove **ARPANET** (mentions): ARPANET link numbers and AHHP sockets are entries within a registry listing, which counts as a mention under the registry ruling. Second opinion: **keep**. The document is an ARPANET-era working note. Its link numbers are defined by the ARPANET Host/IMP interface, and its sockets are AHHP sockets and ARPANET host services. The ARPANET tag covers host protocols and working notes, so a reader of that page would expect this RFC. This is the tagger's primary tag, and I'm keeping it given the doubt.
- remove **IPv4** (mentions): IP version and protocol number lists are registry entries; the document does not specify or extend IP. Second opinion: **agrees**. The IP version and protocol number tables are registry entries within an Assigned Numbers listing. The document neither specifies nor extends IP, so IPv4 is only a mention under the registry ruling.
- note: flag: removes ARPANET, the tagger's primary tag

## RFC776 (1981) Assigned numbers

IANA, ARPANET → IANA

RFC 776 is an Assigned Numbers registry listing; under the ruling on registry listings, the subjects it lists (ARPANET link numbers, IP, TCP, UDP) are mentions. Only the registry itself (IANA) is about. The ARPANET tag is removed as a listed subject.

- remove **ARPANET** (mentions): ARPANET link and socket numbers are among the listed series in a registry listing, so they are mentions even with their own section. Second opinion: **agrees**. RFC 776 is a registry listing (Assigned Numbers). Under the review's ruling on registry listings, the series it lists, including ARPANET link and socket numbers, are mentions even with their own section. Only the registry itself, which the IANA tag covers, is about.

## RFC790 (1981) Assigned numbers

IANA, addressing, ARPANET → IANA

RFC 790 is an Assigned Numbers registry listing; under the ruling, subjects it lists are mentions, and only the registry itself (IANA) is about. Addressing and ARPANET appear as listed series (network numbers, link numbers), so they are mentions.

- remove **addressing** (mentions): Network numbers and address classes are listed as registry content within a registry listing, not the document's subject. Second opinion: **agrees**. RFC 790 is a registry listing (Assigned Numbers), so under the ruling its listed subjects are mentions. The class A/B/C network numbers are entries in that list. The document doesn't define or change address architecture.
- remove **ARPANET** (mentions): ARPANET link numbers and AHHP sockets are listed entries in the registry; ARPANET is not the document's subject. Second opinion: **agrees**. Link numbers, AHHP sockets and the ICP are listed as registry entries in a catalogue, and the ruling treats those as mentions. The document as a whole is about the assigned-numbers registry, not the ARPANET.

## RFC820 (1982) Assigned numbers

IANA, addressing, ARPANET → IANA, addressing

RFC 820 is the Assigned Numbers registry itself, a listing of network, protocol, port, AS, link and Ethernet numbers with an allocation policy in Appendix A. Under the ruling on registry listings, only the registry itself (IANA) is about; the subjects it lists (ARPANET link numbers, Ethernet types, TCP ports, EGP AS numbers) are mentions. Addressing is kept: the document explains class A/B/C address formats and sets how network numbers are allocated, which is address architecture and allocation.

- remove **ARPANET** (mentions): ARPANET link numbers are one listed series in a registry; under the registry-listing ruling this is a mention. Second opinion: **agrees**. RFC 820 is an Assigned Numbers registry listing. Under the registry-listing ruling, the ARPANET link-number series and the Host/IMP interface note are mentions. The document as a whole is about the registry, not the ARPANET.

## RFC828 (1982) Data communications: IFIP's international "network" of experts

messaging, workshop reports → workshop reports

The RFC is a report on IFIP TC 6's activities, workshops, symposia and working groups, so it is a status/activity report. Under the ruling on such documents, the subjects it reports on (messaging, Ethernet, etc.) are mentions. Only workshop reports, the document's own subject, is about.

- remove **messaging** (mentions): Messaging is one of the working-group areas reported on in an activity report, so it is only a mention under the survey/status-report ruling. Second opinion: **keep**. The report is a status/activity report, but messaging is a major section: WG 6.5's work on international message systems, the MTA/UA model, policy recommendations, and the 1981 symposium on messaging. The topic is about the committee's work, not a passing mention. Under the ruling, surveys and reports treat listed subjects as mentions, but when in doubt, keep.

## RFC834 (1982) Who talks TCP?

ARPANET, TCP, Telnet, FTP, SMTP → ARPANET

RFC 834 is a survey of ARPANET hosts reporting which accept TCP connections for Telnet, FTP and SMTP. Under the survey ruling, the services it reports on are mentions; only the document as a whole (the ARPANET host survey) is about. The survey of "Who talks TCP" is not itself about TCP's specification either.

- remove **TCP** (mentions): TCP is the thing probed, but the document is a survey and listed subjects are mentions. Second opinion: **keep**. The survey's whole subject is TCP: its title is "Who Talks TCP?" and it measures which ARPANET hosts accept TCP connections, claimed against actually served. That is measuring TCP deployment, so the document as a whole is about TCP and it is not just a listed item.
- remove **Telnet** (mentions): One of three surveyed services; survey ruling makes it a mention despite its own table. Second opinion: **agrees**. Telnet is one of three services probed, and the document only reports whether hosts accept connections. Under the survey ruling, a surveyed item is a mention, even with its own table.
- remove **FTP** (mentions): One of three surveyed services; survey ruling makes it a mention. Second opinion: **agrees**. FTP is one of three probed services and appears only as a results column and summary table. The document learns nothing about FTP itself, so it is a mention.
- remove **SMTP** (mentions): One of three surveyed services; survey ruling makes it a mention. Second opinion: **agrees**. SMTP is one of three probed services and appears only as a results column and summary table. The document's subject as a whole is TCP reachability, so SMTP is a mention.

## RFC837 (1983) Who talks TCP?

ARPANET, Telnet, FTP, SMTP, hostnames → ARPANET, TCP

The document is a 1983 survey of which ARPANET hosts accept TCP connections, checked against the NIC host table's claims. Under the survey ruling the services it lists (Telnet, FTP, SMTP) and the host table are mentions. TCP is the subject of the whole survey, a measurement of TCP deployment, so it is about.

- remove **Telnet** (mentions): Telnet is one of three services listed in a survey, so it is a mention. Second opinion: **agrees**. The document is a survey of host services; under the survey ruling, listed subjects like Telnet are mentions, and it tests connection acceptance rather than saying anything about Telnet itself.
- remove **FTP** (mentions): FTP is one of the surveyed services and is a mention under the survey ruling. Second opinion: **agrees**. FTP is one of three surveyed services in a survey document; the ruling treats such listed subjects as mentions, even with a dedicated table.
- remove **SMTP** (mentions): SMTP is one of the surveyed services and is a mention under the survey ruling. Second opinion: **agrees**. SMTP is one of three surveyed services in a survey; the ruling makes it a mention, not the document's subject.
- remove **hostnames** (mentions): The NIC host table is only the source of the claims being compared, so it is a mention. Second opinion: **agrees**. The NIC host table is only the source of the claimed services being compared against survey results. The document doesn't define or discuss host naming conventions or host tables, so this is a mention.
- add **TCP** (primary): The title and the whole survey measure which hosts speak TCP, which is measuring TCP deployment. Quote (Claims): "T = tcp (no particular services mentioned)"

## RFC838 (1983) Who talks TCP?

TCP, Telnet, FTP, SMTP → TCP

The document is a survey of which hosts accept TCP, so TCP deployment is the subject of the whole document. Under the survey ruling, Telnet, FTP and SMTP are the listed services probed, so they are mentions. The hostname table and ARPANET hosts are only the source of the host list.

- remove **Telnet** (mentions): Telnet is one of three services probed in a survey, so it is a listed subject and a mention. Second opinion: **agrees**. The document is a survey of hosts; under the ruling, services it reports on (Telnet with its own table) are mentions, and only the document's whole subject (TCP host support) is about.
- remove **FTP** (mentions): FTP is one of the surveyed services, listed in a table; under the survey ruling it is a mention. Second opinion: **agrees**. FTP is one of three probed services in a survey table; under the survey ruling it is a mention, and the document does nothing new with FTP itself.
- remove **SMTP** (mentions): SMTP is one of the surveyed services, listed in a table; under the survey ruling it is a mention. Second opinion: **agrees**. SMTP is one of three surveyed services reported in a table; the survey ruling makes it a mention, not the subject of the document as a whole.

## RFC842 (1983) Who talks TCP? - survey of 1 February 83

TCP, Telnet, FTP, SMTP, ARPANET → TCP, ARPANET

The document is a survey of which ARPANET hosts accept TCP connections, so TCP and the ARPANET host population are its subject. Telnet, FTP and SMTP are the services it tabulates, and under the survey ruling they are mentions.

- remove **Telnet** (mentions): Telnet is one of three surveyed services listed in a survey, so it is only a mention. Second opinion: **agrees**. RFC 842 is a survey of which hosts accept TCP connections for Telnet, FTP and SMTP. Under the ruling on surveys, the services it lists are mentions, and only TCP and the ARPANET are the subject of the whole document.
- remove **FTP** (mentions): FTP is a surveyed service with a summary table, but a survey's listed subjects are mentions. Second opinion: **agrees**. FTP is one of three surveyed services. It gets a summary table and per-host results, but a survey's listed subjects are mentions. The document learns nothing about FTP itself, only whether hosts accept connections.
- remove **SMTP** (mentions): SMTP is a surveyed service listed in the tables, so it is only a mention. Second opinion: **agrees**. SMTP is one of three surveyed services with its own table. Under the survey ruling it is a mention, and the document does not specify or analyse SMTP.

## RFC843 (1983) Who talks TCP? - survey of 8 February 83

ARPANET, TCP, Telnet, FTP, SMTP, hostnames → ARPANET, TCP

RFC 843 is a survey of which ARPANET hosts accept TCP connections, checked against NIC host table claims. Its whole-document subjects are TCP availability and the ARPANET host population. Under the survey ruling, Telnet, FTP, SMTP and hostnames are only subjects the survey lists or reports on, so they are mentions.

- remove **Telnet** (mentions): Telnet is one of three services the survey reports on; under the survey ruling it is a mention. Second opinion: **agrees**. The document is a survey of TCP service availability; under the survey ruling the surveyed services are mentions. Telnet is one of three columns and the document says nothing new about the Telnet protocol.
- remove **FTP** (mentions): FTP is one surveyed service with its own table, which the survey ruling treats as a mention. Second opinion: **agrees**. FTP is one surveyed service with its own table. Under the survey ruling it is a mention, and the document does not address the FTP protocol itself.
- remove **SMTP** (mentions): SMTP is one surveyed service with its own table, which the survey ruling treats as a mention. Second opinion: **agrees**. SMTP is one surveyed service with its own results table. Under the survey ruling it is a mention, and the document does not address SMTP itself.
- remove **hostnames** (mentions): The NIC host table is only the source of the survey's host list and claims; the document does not address host naming conventions. Second opinion: **agrees**. The NIC host table serves only as the source of the host list and the claims being checked. The document is a service-availability survey, not about host naming conventions or host tables themselves.

## RFC844 (1983) Who talks ICMP, too? - Survey of 18 February 1983

ICMP, Telnet, ARPANET → ARPANET

RFC 844 is a survey reporting per-host TELNET reachability from a class C site; under the ruling, subjects a survey reports on are mentions. The document as a whole is a survey of ARPANET/internet host reachability, so ARPANET stays about. ICMP and Telnet are only the test conditions and method.

- remove **ICMP** (mentions): ICMP redirects are a precondition of the test in a survey, not analysed; surveyed subjects are mentions. Second opinion: **agrees**. The document is a survey of host reachability; ICMP redirects are only a precondition of the test (the probing terminal concentrator speaks them), and nothing new is learnt about ICMP. Under the survey ruling the listed subjects are mentions.
- remove **Telnet** (mentions): Telnet connection attempts are the survey's probe; under the survey ruling the subject reported on is a mention, and nothing is learnt about Telnet. Second opinion: **agrees**. TELNET connection attempts are just the probe method and the host list is filtered by who accepts TELNET. Nothing is said about the Telnet protocol itself, so under the survey ruling it is a mention. The document is about host reachability, not Telnet.
- note: flag: removes Telnet, the tagger's primary tag

## RFC845 (1983) Who talks TCP? - survey of 15 February 1983

TCP, Telnet, FTP, SMTP → TCP

RFC 845 is a survey reporting which ARPANET hosts accept TCP connections, so TCP is the subject of the whole document. Telnet, FTP and SMTP are the services the survey probes and lists; under the survey ruling they are mentions even with their own tables and columns.

- remove **Telnet** (mentions): Telnet is one of the services the survey lists and reports results for; under the survey ruling that is a mention. Second opinion: **agrees**. The document is a survey of which hosts accept TCP connections; under the survey ruling the services it reports on (Telnet here) are mentions. Only TCP, the survey's own subject, is about.
- remove **FTP** (mentions): FTP is one of the surveyed services reported per host; under the survey ruling that is a mention. Second opinion: **agrees**. FTP is one of three probed services reported per host in a survey. The survey ruling makes that a mention, and the document says nothing new about FTP itself.
- remove **SMTP** (mentions): SMTP is one of the surveyed services reported per host; under the survey ruling that is a mention. Second opinion: **agrees**. SMTP is one of the surveyed services in a per-host table. The survey ruling makes it a mention, since the document as a whole is about TCP deployment.

## RFC847 (1983) Summary of Smallberg surveys

ARPANET, Telnet, FTP, SMTP → ARPANET

RFC 847 is a summary/status report of the Smallberg surveys of ARPANET-era hosts' Telnet, FTP and SMTP servers. Under the ruling, subjects listed in a survey or report are mentions, so Telnet, FTP and SMTP are removed. Only the document as a whole (ARPANET host survey) is about, so ARPANET stays.

- remove **Telnet** (mentions): Telnet is one of three services listed in a survey summary; listed subjects in a survey are mentions. Second opinion: **agrees**. The memo is a summary of surveys; under the ruling on surveys, the services it tabulates (Telnet, FTP, SMTP) are mentions, and the memo's subject as a whole is the ARPANET host survey, not Telnet.
- remove **FTP** (mentions): FTP is one of three surveyed services in a survey summary, so it is only a mention. Second opinion: **agrees**. FTP is one of three surveyed services in a survey summary table; per the survey ruling listed subjects are mentions, and nothing new is learnt about FTP itself.
- remove **SMTP** (mentions): SMTP is one of three surveyed services in a survey summary, so it is only a mention. Second opinion: **agrees**. SMTP is one of three surveyed services tabulated in a survey summary; the ruling treats such listed subjects as mentions, and the memo says nothing about SMTP itself.

## RFC870 (1983) Assigned numbers

IANA, IPv4 → IANA

The document is a registry listing (Assigned Numbers) with its allocation policy, so only the registry itself (IANA) is about. IPv4, ARPANET, TCP, EGP and addressing are subjects it lists, so they are mentions under the ruling on registry listings.

- remove **IPv4** (mentions): IPv4 address classes, network numbers and version/protocol numbers are listed entries in a registry; the document is not about IPv4 itself. Second opinion: **agrees**. RFC 870 is an Assigned Numbers registry listing network numbers, version and protocol numbers, ports and so on. Under the review's ruling, subjects a registry lists are mentions. Only the registry itself (IANA) is about. The class A/B/C description is there to explain the network number listing, not to specify IPv4.

## RFC883 (1983) Domain names: Implementation specification

DNS, email → DNS

RFC 883 is the original DNS implementation specification, so DNS is about. The mail section defines MAILA/MAILB and mail RRs, which is DNS support for mail routing. That is DNS data used by mail systems, not a change to email itself, so email is uses. The IN-ADDR domain and TCP/UDP transport are parts of DNS or ordinary use.

- remove **email** (uses): It defines DNS records and query types (MAILA, MAILB, MD, MF, MB, MG) that mailers use for routing, which is DNS support for mail and not a change to email itself. Second opinion: **keep**. RFC 883 has a whole section, "DOMAIN SUPPORT FOR MAIL", which defines how the domain system supports mail. It covers agent binding and mailbox binding, the MAILA and MAILB query types, the MD/MF/MB/MG/MR/MINFO records, and a mailbox-to-domain-name encoding. These are new mail-specific definitions, not just mail using DNS as designed, so email readers would want it. It is a secondary tag, and when in doubt I keep.

## RFC896 (1984) Congestion Control in IP/TCP Internetworks

TCP, congestion control, ICMP → TCP, congestion control

The memo analyses congestion collapse in IP/TCP networks and proposes the Nagle algorithm, host Source Quench handling and gateway drop policies, so TCP and congestion control are about. ICMP is used for Source Quench but the memo does not change ICMP itself; it proposes how senders and gateways should behave, so ICMP is uses.

- remove **ICMP** (uses): It uses the existing ICMP Source Quench message as specified in RFC 792, advising on when to send it and how hosts react, without extending ICMP. Second opinion: **keep**. A whole major section covers ICMP Source Quench: it says when gateways should send it, which clarifies an ambiguity in RFC 792, and how hosts should react. It also assesses where Source Quench works and fails, for example that IP-layer-only handling is unsuccessful. This is more than plain use of ICMP, and an ICMP reader would want it.

## RFC900 (1984) Assigned Numbers

IANA, addressing, ARPANET → IANA, addressing

RFC 900 is the Assigned Numbers registry listing, so under the ruling on registry listings only the registry itself (IANA) and its own address-space allocation (Appendix A, class A/B/C network number allocation) are about. ARPANET link and logical-address numbers are one listed series among many, so they are mentions, as are TCP, Telnet, ARP, IPv4 and hostnames.

- remove **ARPANET** (mentions): ARPANET link numbers and logical addresses are only two of many series listed in the registry. Second opinion: **agrees**. RFC 900 is an Assigned Numbers registry listing, so under the ruling its listed subjects are mentions. ARPANET logical addresses and link numbers are two of many series, alongside ports, protocol numbers, AS numbers and Telnet options. The registry itself (IANA) is the only subject of the document as a whole.

## RFC943 (1985) Assigned numbers

IANA, addressing, ARPANET → IANA

RFC 943 is the Assigned Numbers registry listing, so under the registry-listing ruling its subject is the registry itself (IANA). The addressing, ARPANET and protocol subjects it lists are mentions. The IP address class section is a listing of allocations, not a specification of addressing.

- remove **addressing** (mentions): Address classes and network number allocations appear as one listed section of a registry, which counts as a mention. Second opinion: **agrees**. RFC 943 is an Assigned Numbers registry listing; under the review's ruling the subjects it lists (network number classes and allocations included) are mentions, and only the registry itself (IANA) is about.
- remove **ARPANET** (mentions): ARPANET link numbers and logical addresses are among many listed registries, not the subject of the whole document. Second opinion: **agrees**. ARPANET logical addresses and link numbers are just two of many listed registries (ports, protocols, Telnet options, machine names), so under the registry-listing ruling they are mentions, not the document's subject.

## RFC945 (1985) DoD statement on the NRC report

OSI, TCP → OSI

The memo is a DoD policy letter on whether to adopt ISO TP-4 and IP as a co-standard alongside TCP/IP, so OSI coexistence is the subject. TCP appears only as the incumbent standard and is not specified, extended or analysed, so it is a mention.

- remove **TCP** (mentions): TCP is named only as the current DoD standard that TP-4 might supplement; the memo does not define or analyse it. Second opinion: **agrees**. The memo is about whether DoD adopts ISO TP-4 alongside TCP; TCP is only named as the existing DoD standard and the document neither specifies, changes nor analyses it, so it is a mention.

## RFC948 (1985) Two methods for the transmission of IP datagrams over IEEE 802.3 networks

Ethernet, ARP → Ethernet

RFC 948 defines how IP is encapsulated over IEEE 802.3/Ethernet, so Ethernet is about. ARP is only recommended for address mapping ("strongly recommended"), so it is used as designed, not about. IPv4 is the payload; link layer is an ancestor of Ethernet.

- remove **ARP** (uses): It only recommends using ARP for address resolution as designed; it does not change or analyse ARP. Second opinion: **agrees**. ARP is only recommended as the address-mapping method ("strongly recommended") in one subsection; the document neither extends nor analyses ARP, and it is about IP encapsulation over 802.3, so ARP is only used.

## RFC960 (1985) Assigned numbers

IANA, ARPANET, addressing → IANA, addressing

RFC 960 is a registry listing (Assigned Numbers). Under ruling 3, only the registry itself (IANA) and its network-number allocation (addressing) are about; ARPANET link/logical-address sections and TCP, Telnet, IPv4, ARP and EGP entries are listed items, hence mentions.

- remove **ARPANET** (mentions): ARPANET link numbers and logical addresses are just two listed sections of the registry. Second opinion: **agrees**. RFC 960 is an Assigned Numbers registry listing. Under the ruling on registry listings, the subjects it lists are mentions. ARPANET link numbers and logical addresses are two of many sections, next to ports, Telnet options and machine names. The document as a whole is about the registry, not ARPANET.

## RFC971 (1986) Survey of data representation standards

ASN.1, ONC RPC → ASN.1

The document is a survey comparing five data representation standards and concluding in favour of X.409. Under the survey ruling the compared standards are mentions, except the data-representation subject of the whole, which ASN.1 (X.409's lineage) best represents. Sun RPC/XDR is only one surveyed item, so ONC RPC is a mention.

- remove **ONC RPC** (mentions): Sun RPC/XDR is one of five surveyed standards, so it is a listed subject of a survey and not the subject of the document. Second opinion: **agrees**. RFC 971 is a survey comparing five data representation standards; under the ruling on surveys, subjects it lists (Sun RPC/XDR gets one subsection and a table column) are mentions. The document as a whole is about data representation, not ONC RPC.

## RFC990 (1986) Assigned numbers

IANA, addressing, ARPANET → IANA, addressing

RFC 990 is a registry listing (Assigned Numbers). Under the ruling, the subjects it lists (ARPANET link numbers, ARP parameters, Telnet options, ports, AS numbers, etc.) are mentions. Only the registry itself (IANA) is about. The addressing tag is kept because the document sets out the address class scheme and allocates network numbers across categories (Appendix A).

- remove **ARPANET** (mentions): ARPANET logical addresses and link numbers are just two of many listed registries, so they are mentions under the registry-listing ruling. Second opinion: **agrees**. RFC 990 is an Assigned Numbers registry listing. Under the ruling on registry listings, the subjects it lists are mentions. ARPANET logical addresses and link numbers are two short sections among many (network, protocol, port, AS, Telnet and others). The document as a whole is about the registry itself, not the ARPANET.

## RFC1010 (1987) Assigned numbers

IANA, ARPANET, Telnet, ARP, Ethernet → IANA

RFC 1010 is the Assigned Numbers registry listing, so under the ruling on registry listings only the registry itself (IANA) is about. The subjects it lists (ARPANET link numbers, Telnet options, ARP parameters, Ethernet types) are mentions.

- remove **ARPANET** (mentions): ARPANET link and logical address sections are listings within a registry document, so they are mentions. Second opinion: **agrees**. RFC 1010 is an Assigned Numbers registry; under the ruling, subjects it lists (ARPANET link numbers and logical addresses sections) are mentions. Only the registry itself is about.
- remove **Telnet** (mentions): The Telnet option list is one registry section listed in the document. Second opinion: **agrees**. The Telnet option list is one listed section of the registry; under the registry-listing ruling it is a mention.
- remove **ARP** (mentions): The ARP parameter values are one section of the registry listing. Second opinion: **agrees**. The ARP parameter values are one section of the registry listing, so a mention under the ruling.
- remove **Ethernet** (mentions): The Ethernet type numbers are one listed registry section. Second opinion: **agrees**. Ethernet type numbers and the 802 SAP/SNAP policy are sections within the registry document; listed subjects are mentions.

## RFC1017 (1987) Network requirements for scientific research: Internet task force on scientific computing

internet architecture, RJE, directory services → internet architecture

RFC 1017 is an IAB idea paper on requirements that scientific research places on internetworks. It's a broad requirements survey, so internet architecture stays. RJE and directory services are listed requirements within it, so they are mentions. DNS, ARPANET, QoS, security and IPv4 stay rejected.

- remove **RJE** (mentions): RJE is one requirement among many listed in the paper, with a short subsection and no document-wide focus. Second opinion: **agrees**. The paper is a broad requirements survey for scientific networking. RJE gets one short subsection among many requirements, so under the survey ruling it is only a mention.
- remove **directory services** (mentions): White and yellow pages are one item in the user services list; the paper doesn't analyse directory services. Second opinion: **agrees**. White and yellow pages are one item in the user services list of a broad requirements paper. The document does not specify or analyse directory services, so the subject is only mentioned.

## RFC1053 (1988) Telnet X.3 PAD option

Telnet, X.25 → Telnet

The RFC defines a new Telnet option (X.3-PAD, code 30) with negotiation messages and parameters, so Telnet is about. X.25 is only motivation and the mapping of X.25 messages. The document does not change or analyse X.25, so I judge it mentions.

- remove **X.25** (mentions): X.25 appears as motivation and in the translation of X.25 messages, but the document does not specify, extend or analyse X.25 or IP over X.25. Second opinion: **agrees**. The document is a Telnet option that borrows CCITT X.3 PAD parameters; X.25 appears only as motivation, a coexistence note and a mapping of Interrupt/Reset/Break to Telnet equivalents. It doesn't specify, extend or analyse X.25 or IP over X.25, so X.25 is only mentioned.

## RFC1060 (1990) Assigned numbers

IANA, ARPANET → IANA

RFC 1060 is the Assigned Numbers registry listing, so under the registry-listing ruling its subject is the registry itself (IANA). The ARPANET logical addresses, link numbers and X.25 mappings are listed sections, and so are mentions. The rejected tags are also only listed.

- remove **ARPANET** (mentions): ARPANET/MILNET logical addresses, link numbers and X.25 mappings are listed entries in a registry, so they are mentions even with their own sections. Second opinion: **agrees**. RFC 1060 is an Assigned Numbers registry listing. Under the ruling on registry listings, the ARPANET/MILNET logical addresses, link numbers and X.25 mappings are only entries it reports on, so they are mentions. The registry itself (IANA) is the subject of the document as a whole.

## RFC1090 (1989) SMTP on X.25

SMTP, X.25 → SMTP, X.25, transport mapping

RFC 1090 defines SMTP's binding to X.25 virtual circuits (call user data, M bit, resets, timeouts, closing). It is about SMTP (variant for X.25) and about X.25 usage details; ASCII and TCP are only mentioned.

- add **transport mapping** (secondary): The document is precisely a mapping of SMTP onto X.25 virtual circuits as a transport, which this topic covers. Quote (1. Status of this Memo): "This memo proposes a standard for SMTP on the virtual circuit facility provided by the X.25 standard of the CCITT."
- note: verdict 'keep' but the judgements change

## RFC1117 (1989) Internet numbers

addressing, IPv4, EGP, IANA → addressing, IPv4

RFC 1117 is a registry listing (Assigned Numbers style) of IP network numbers and EGP AS numbers, so the registry itself (addressing, IPv4 address space) is about. Under the ruling that subjects a registry lists are mentions, EGP is only the protocol the AS number registry serves, and IANA is only a historical analogue.

- remove **EGP** (mentions): AS numbers are listed in the registry; EGP is cited only as the protocol with the 16-bit AS field, and listed subjects are mentions. Second opinion: **agrees**. RFC 1117 is a registry/status report; the AS numbers section is one listed subject among several, and the review's ruling treats listed subjects as mentions. The document doesn't specify or analyse EGP, only cites it as the protocol with the AS field.
- remove **IANA** (mentions): The NIC Hostmaster maintains the listing, but the document does not discuss IANA registries or stewardship. Second opinion: **keep**. The document is itself an early number-assignment registry (network numbers and AS numbers) maintained by the NIC Hostmaster, the direct predecessor of IANA's address and AS registries. The ruling says the registry itself is about; it is the document's whole subject, so readers browsing IANA registries would expect it.

## RFC1118 (1989) Hitchhikers guide to the Internet

user guides, routing, DNS, addressing, internet history → user guides

RFC 1118 is a user guide/orientation document for new Internet participants. Under the ruling on surveys and user guides, the subjects it surveys (routing protocols, DNS, address allocation, history) are mentions. Only user guides is about the document as a whole.

- remove **routing** (mentions): Routing is one surveyed section within a user guide, so it is a recurring theme but not the document's subject. Second opinion: **agrees**. The document is a user guide, and under the ruling a guide's listed subjects are mentions. Routing is a large section but not the subject of the whole document.
- remove **DNS** (mentions): The Names section is one topic covered in the guide, which is a survey and so lists DNS only as a mention. Second opinion: **agrees**. The Names section is one topic in a survey-style user guide. DNS is a listed subject, not the document's subject, so it is a mention.
- remove **addressing** (mentions): Address Allocation is one section of the guide and is therefore a mention. Second opinion: **agrees**. Address Allocation is one section of the guide. It describes how addresses are obtained and used and defines nothing new, so it is a mention.
- remove **internet history** (mentions): The brief opening background on the ARPANET is not a history; the document is an orientation guide. Second opinion: **agrees**. The ARPANET background is a short paragraph, and the guide describes the 1989 organisations as they were. It is an orientation guide, not a history or retrospective.

## RFC1147 (1990) FYI on a Network Management Tool Catalog: Tools for Monitoring and Debugging TCP/IP Internets and Interconnected Devices

network management, SNMP, traceroute, packet capture → network management, user guides

RFC 1147 is an FYI catalog of network management tools with a tutorial, so network management is the subject of the whole document. SNMP, traceroute and packet capture are catalogued subjects, which the ruling on catalogues treats as mentions; the FYI user-guide nature of the document makes user guides about.

- remove **SNMP** (mentions): SNMP-based tools are catalogue entries and a keyword; as a listed subject in a catalog it is a mention. Second opinion: **agrees**. This is a catalogue of tools. Under the ruling on surveys and catalogues, subjects the catalogue lists are mentions, even when many entries are SNMP tools. It specifies nothing about SNMP itself.
- remove **traceroute** (mentions): Traceroute is one catalogued tool among many. Second opinion: **agrees**. Traceroute is one entry among many tools in the catalogue, plus a passing mention in the tutorial. Under the catalogue ruling, listed subjects are mentions.
- remove **packet capture** (mentions): Packet capture tools are catalogued entries, not the document's subject. Second opinion: **agrees**. tcpdump, etherfind and Sniffer are catalogued entries, and eavesdrop is one keyword. Under the catalogue ruling, these are mentions. Only the catalogue as a whole, network management, is the subject.
- add **user guides** (secondary): The document is an FYI memo giving practical guidance to site administrators and network managers, which is what the user guides tag covers. Quote (Status of this Memo): "The goal of this FYI memo is to provide practical information to site administrators and network managers."

## RFC1152 (1990) Workshop report: Internet research steering group workshop on very-high-speed networks

congestion control, ATM, internet architecture, workshop reports → workshop reports

RFC 1152 is a workshop report; under the ruling, subjects it reports on (congestion control, ATM, architecture) are mentions, and only the workshop's own subject counts as about. The workshop's own subject is very-high-speed networks, and the document is a workshop report, so workshop reports is kept.

- remove **congestion control** (mentions): Congestion control is a session and recurring theme of the workshop, but per the ruling a subject reported on in a workshop report is a mention. Second opinion: **agrees**. Under the ruling, subjects reported on in a workshop report are mentions even with their own session (Session 7) and a recurring theme. The document as a whole is about very-high-speed networks.
- remove **ATM** (mentions): ATM is discussed across several talks, but only as a subject reported on within the workshop report. Second opinion: **agrees**. ATM comes up across several talks, but only as one reported subject within the workshop report. The report's own subject is gigabit networking, so ATM is a mention.
- remove **internet architecture** (mentions): Architecture talks are one session summarized in the report; the report's subject as a whole is gigabit networking, so this is a mention. Second opinion: **agrees**. The protocol architectures session and the architectural discussion are parts of a workshop summary. The report as a whole is about high-speed networking, not Internet architecture, so this is a mention.
- note: flag: removes congestion control, the tagger's primary tag

## RFC1177 (1990) FYI on Questions and Answers: Answers to commonly asked "new internet user" questions

user guides, terminology, RFC series, IETF process, WHOIS → user guides, terminology

RFC 1177 is an FYI new-user Q&A guide with a glossary. Under the ruling on surveys, catalogues and user guides, the subjects it lists or reports on are only mentions. Only the guide itself (user guides) and its glossary (terminology) are about the document as a whole. The IETF, RFC series and WHOIS sections are Q&As within the guide.

- remove **RFC series** (mentions): The RFC Q&As are one of many topics in a user guide, so the RFC series is only a listed subject. Second opinion: **agrees**. Under the ruling, subjects in a user guide are mentions; the 'What is an RFC' and 'How do I obtain RFCs' Q&As are one topic among many in the guide, not the document's subject.
- remove **IETF process** (mentions): The IAB, IETF and IRTF are described in short Q&As within a guide, so they are only listed subjects. Second opinion: **agrees**. The IAB, IETF, IESG and IRTF appear only as short Q&As and glossary entries in a user guide. They are listed subjects, so mentions.
- remove **WHOIS** (mentions): WHOIS usage Q&As are listed items within a user guide, not the subject of the document as a whole. Second opinion: **agrees**. The WHOIS Q&As are items in a general new-user guide. The guide as a whole is not about WHOIS, so under the survey/user-guide ruling it is only mentioned.

## RFC1206 (1991) FYI on Questions and Answers: Answers to commonly asked "new Internet user" questions

user guides, RFC series, terminology → user guides

RFC 1206 is an FYI user guide (Q&A for new Internet users) with a glossary; under the survey/user-guide ruling, the subjects it covers (RFCs, IETF, IAB, IANA, DNS, WHOIS, TCP, mailing lists) are mentions. Only the document as a whole, a user guide, is about. The RFC series and terminology tags are carried on sections of a user guide, so they are mentions too.

- remove **RFC series** (mentions): The RFC section is one topic among many in a user guide, so it is a mention under the user-guide ruling. Second opinion: **agrees**. Under the ruling, subjects covered in a user guide are mentions. The RFC section is one Q&A among many (Internet, TCP/IP, DNS, organizations, services, mailing lists, lore), so the guide as a whole is not about the RFC series.
- remove **terminology** (mentions): The glossary is part of the guide, which lists terms, so it is a mention; the document as a whole is not about terminology. Second opinion: **agrees**. The glossary is a condensed appendix to a Q&A user guide. Under the ruling, subjects a guide lists are mentions. The document as a whole is a new-user Q&A, not about terminology, so the user guides tag is the right one.

## RFC1207 (1991) FYI on Questions and Answers: Answers to commonly asked "experienced Internet user" questions

DNS, MIB, PPP, SLIP, user guides → user guides

RFC 1207 is an FYI Q&A collection (a user guide) that catalogues questions on many topics. Under the ruling on surveys and catalogues, the subjects it covers (DNS, MIB, SLIP, PPP) are mentions; only user guides is about the document as a whole.

- remove **DNS** (mentions): DNS is one section of a Q&A catalogue, so under the survey ruling it is a mention. Second opinion: **agrees**. RFC 1207 is a Q&A catalogue (FYI 7). Under the ruling on surveys and catalogues, the subjects it lists are mentions. DNS gets one section of four questions, but the document as a whole is about the Q&A collection.
- remove **MIB** (mentions): MIB questions are one section of a Q&A catalogue and count as mentions. Second opinion: **agrees**. The MIB questions are one section of a Q&A catalogue. The ruling on catalogues makes subjects it reports on mentions, and the document does not define or extend any MIB.
- remove **PPP** (mentions): PPP is covered by a couple of Q&As in a catalogue, so it is a mention. Second opinion: **agrees**. PPP appears in a couple of Q&As in a catalogue. It is a listed subject, so it is a mention, and the document adds nothing to PPP itself.
- remove **SLIP** (mentions): SLIP Q&As are part of a catalogue of questions, so it is a mention. Second opinion: **agrees**. The SLIP Q&As (async lines, SCO Xenix, UDP checksums for NFS) are items in a catalogue of questions. Under the catalogue ruling that makes SLIP a mention, not the subject of the document.

## RFC1210 (1991) Network and infrastructure user requirements for transatlantic research collaboration: Brussels, July 16-18, and Washington July 24-25, 1990

email, directory services, OSI, network management, workshop reports, conferencing → workshop reports

RFC 1210 is a workshop report on transatlantic research-collaboration requirements. Under the ruling on workshop reports, the services it surveys (email, directories, OSI, network management, video conferencing) are mentions, and only "workshop reports" is about the document as a whole.

- remove **email** (mentions): Email is one of many service areas the workshop report lists with targets, so it is a mention under the workshop-report ruling. Second opinion: **agrees**. Email is one surveyed service area (6.1) among sixteen in a workshop report; under the ruling, listed subjects are mentions, not the document's overall subject.
- remove **directory services** (mentions): Directory services have their own section (6.3) but are one surveyed topic in a workshop report, so a mention. Second opinion: **agrees**. Section 6.3 is one surveyed service need with targets; the report as a whole is about transatlantic user requirements, so directory services is a mention.
- remove **OSI** (mentions): OSI/TCP-IP coexistence is a recurring theme but still a surveyed subject of the report, so a mention. Second opinion: **agrees**. OSI/TCP-IP coexistence appears in 6.12 and 8 as a surveyed need and obstacle, but the report is not about OSI itself; it is a mention.
- remove **network management** (mentions): Network management is section 6.11 of the survey of needs, so a mention. Second opinion: **agrees**. Section 6.11 is one of many surveyed underlying services; the workshop report's subject is overall user requirements, so network management is a mention.
- remove **conferencing** (mentions): Video and multimedia conferencing are only surveyed service needs with deployment targets. Second opinion: **agrees**. Video and multimedia conferencing (6.7, 6.8) are surveyed service needs with deployment targets, not the document's subject, so they are mentions.
- note: flag: removes email, the tagger's primary tag

## RFC1251 (1991) Who's Who in the Internet: Biographies of IAB, IESG and IRSG Members

internet history, user guides → internet history

The document is a collection of biographies and personal reflections on Internet growth from IAB/IESG/IRSG members, published as an FYI. It is a catalogue/compilation, so the subjects named inside (ARPANET, IETF roles, RFC series) are mentions. "user guides" is only a series label, and the memo is not a guide, so it is judged mentions. The retrospective content still fits internet history.

- remove **user guides** (mentions): It is merely published in the FYI series; it is a biography compilation, not an introductory guide for users, and the FYI series is only mentioned in Reynolds' biography. Second opinion: **agrees**. The memo is a compilation of biographies and personal views of IAB/IESG/IRSG members, not an introductory guide for users. FYI is only its series label, and the review's rules treat a document's own subject as about, so this is a mention.

## RFC1254 (1991) Gateway Congestion Control Survey

congestion control, AQM, ECN, ICMP → congestion control

The document is a working-group survey of gateway congestion control policies. It says "It is a survey of some of the major directions and issues." Under the survey ruling, only congestion control (the document's whole subject) is about. The individual policies it catalogues (Random Drop, DEC bit, Source Quench), the X.25 appendix and the other listed items are mentions.

- remove **AQM** (mentions): Random Drop and fair queueing are policies catalogued in the survey, which is a listed subject rather than the document's whole subject. Second opinion: **agrees**. The document is a survey of gateway congestion policies. Under the survey ruling, Random Drop and fair queueing are surveyed subjects and so only mentions. The document as a whole is about congestion control, which stays.
- remove **ECN** (mentions): The DEC bit Congestion Indication policy is one of the surveyed policies, and the survey ruling makes it a mention. Second opinion: **agrees**. DEC-bit Congestion Indication is one surveyed policy among several. Under the survey ruling it is a mention, and the document does not define or extend ECN.
- remove **ICMP** (mentions): Source Quench is one surveyed policy, and the document does not specify or change ICMP. Second opinion: **agrees**. Source Quench is one surveyed policy. The document does not specify or change ICMP, and it does not analyse ICMP itself beyond listing its drawbacks as one policy among several. Under the survey ruling it is a mention.

## RFC1290 (1991) There's Gold in them thar Networks! or Searching for Treasure in all the Wrong Places

user guides, WHOIS → user guides

RFC 1290 is an FYI user guide and catalogue of network information resources. Under the ruling on surveys, catalogues and user guides, the resources it lists (WHOIS servers, FTP archives, Telnet-accessed CWIS) are mentions. Only user guides is about, so WHOIS is removed.

- remove **WHOIS** (mentions): WHOIS is one listed resource in a catalogue, with its own section, but under the ruling listed subjects in a user guide are mentions. Second opinion: **agrees**. RFC 1290 is a user guide/catalogue of network resources; WHOIS has its own section (9.0) listing university servers, but under the ruling, subjects listed in a user guide are mentions. It only shows how to use WHOIS and doesn't specify or analyse it.

## RFC1298 (1992) SNMP over IPX

SNMP, IPX, MIB → SNMP

The memo maps SNMP onto IPX as a transport (socket numbers, packet type, max length) and defines a transport address textual convention. SNMP is about, as it defines SNMP's transport mapping and trap agent-addr handling; IPX is only used as a substrate, and the MIB fragment is just a textual convention for other MIBs.

- remove **IPX** (uses): IPX is used as a transport as designed (datagrams, sockets); the document does not extend or analyse IPX itself. Second opinion: **agrees**. This is SNMP over IPX: IPX is the substrate (packet type 4, socket assignments, 546-byte limit), used as designed, and the document does not extend or analyse IPX. SNMP is the subject.
- remove **MIB** (uses): It only writes a small MIB module defining a textual convention in SMI, which is ordinary use of the MIB/SMI format. Second opinion: **keep**. The document defines an actual MIB module (RFC1298-MIB) with the ipxTransportDomain OID and the IpxTransportAddress textual convention for other MIBs to use. A reader browsing MIB modules would expect it there, and I'm in doubt, so I keep it.
- note: flag: removes IPX, the tagger's primary tag

## RFC1325 (1992) FYI on Questions and Answers Answers to Commonly asked "New Internet User" Questions

user guides, RFC series, WHOIS, terminology → user guides

RFC 1325 is an FYI Q&A user guide for new Internet users. Under the ruling on surveys, catalogues and user guides, the subjects it covers (WHOIS, RFC documentation, glossary terms) are mentions, and only the guide itself (user guides) is about. The RFC series and terminology sections are recurring themes but not the document's subject as a whole.

- remove **RFC series** (mentions): The RFC/FYI/STD explanations are Q&A sections within a user guide, so they are mentions. Second opinion: **agrees**. The RFC/FYI/STD/Internet Draft Q&As are one section of a general new-user guide; under the survey/user-guide ruling the listed subjects are mentions, and the guide as a whole is about user guidance, not the RFC series.
- remove **WHOIS** (mentions): WHOIS is one of many services the guide reports on, so it is only a mention. Second opinion: **agrees**. WHOIS appears in a few Q&As alongside archie, Knowbot, PSI White Pages and USENET. It is one of many services the guide reports on, so it is a mention.
- remove **terminology** (mentions): The glossary is a section of the guide, not its subject as a whole. Second opinion: **agrees**. The glossary is one section (13) of a broad Q&A guide. The document as a whole is a user guide, not a terminology document, so terminology is a mention.

## RFC1336 (1992) Who's Who in the Internet: Biographies of IAB, IESG and IRSG Members

internet history, user guides → internet history

RFC 1336 is a compilation of biographies of IAB, IESG and IRSG members, which is a catalogue and FYI guide. Its subject as a whole is the people and the Internet's history, so internet history is about. Under the survey/catalogue ruling, user guides is a poor fit and is judged mentions; the rejected tags stay rejected.

- remove **user guides** (mentions): The FYI series label is incidental; the document is a biography compilation, not an introductory guide for users, so the tag merely reflects its series. Second opinion: **keep**. The taxonomy defines this tag as "introductory guides and FYI documents for Internet users". RFC 1336 is FYI 9, and Reynolds' entry says FYI RFCs are "documents useful to network users". The request also says the aim is to let "the very large user community know about the people who give them what they have". The series membership is part of the tag's meaning, so a reader browsing the FYI page would expect it, and I'm not confident enough to remove it.

## RFC1349 (1992) Type of Service in the Internet Protocol Suite

Diffserv, IPv4, ICMP → IPv4, ICMP

RFC 1349 updates the IPv4 header's Type of Service octet: it redefines the TOS field, adds a new value, and specifies host and router handling and the ICMP codes (sections 3-7). That makes IPv4 and ICMP about. Diffserv is a later, different mechanism and is not what this document specifies. The OSPF and IS-IS appendices only correct their TOS tables.

- remove **Diffserv** (wrong-meaning): Diffserv is the later DS-field architecture that replaced TOS; RFC 1349 defines the old TOS octet semantics, not Diffserv. Second opinion: **keep**. The first reviewer is right that this is the older TOS octet, not the DS field. But the taxonomy has no TOS tag, and the document is about IP-layer service differentiation, the mechanism Diffserv replaced. It redefines the TOS field and its semantics and covers routing and queuing treatment. It is also the tagger's primary tag and keeps QoS as the parent. A reader browsing Diffserv or QoS would expect it, so it is about the subject, not a user of it.
- note: flag: removes Diffserv, the tagger's primary tag

## RFC1357 (1992) A Format for E-mailing Bibliographic Records

(none) → email

The memo defines a simple tagged text format for e-mailing bibliographic records of technical reports. It is designed to be "compatible with E-mail", so email is the closest subject and is added as about. The other rejected tags are only used (ASCII) or mentioned (FTP, IANA, message format).

- add **email** (primary): The document is a format for e-mailing records. With no carried tag, email is the closest subject. Quote (Abstract): "This memo defines a format for E-mailing bibliographic records of technical reports."

## RFC1391 (1993) The Tao of the IETF: A Guide for New Attendees of the Internet Engineering Task Force

IETF process, user guides, RFC series, internet history → IETF process, user guides

RFC 1391 is an FYI newcomer's guide to the IETF, so IETF process and user guides are about. The RFC series section is a brief overview inside a guide, and the history is a short background paragraph. Under the survey/guide ruling these are mentions.

- remove **RFC series** (mentions): The RFCs and Internet-Drafts section is one part of a user guide, so under the guide ruling it is only a mention. Second opinion: **agrees**. The RFCs and Internet-Drafts section is one part of a user guide (FYI 17), so under the survey/guide ruling it is only a mention. It covers the RFC, IEN, FYI and STD series and I-Ds, but the document as a whole is about the IETF.
- remove **internet history** (mentions): The Humble Beginnings paragraph is brief background in a guide, not a history of the Internet or its protocols. Second opinion: **agrees**. The history is a short 'Humble Beginnings' background paragraph, plus a brief note on early RFCs/IENs, inside a newcomer's guide. The document is not a history or retrospective of the Internet, so this is only a mention.

## RFC1402 (1993) There's Gold in them thar Networks! or Searching for Treasure in all the Wrong Places

user guides, WHOIS, FTP, Gopher → user guides

RFC 1402 is an FYI user guide/catalogue of network information resources (FTP sites, CWISes, NICs, WHOIS servers). Under the ruling on surveys and catalogues, the listed subjects (WHOIS, FTP, Gopher) are only mentions; only the user-guide subject is about.

- remove **WHOIS** (mentions): WHOIS is one listed resource with a section of server listings in a catalogue, so it is a mention. Second opinion: **agrees**. RFC 1402 is a catalogue/user guide; WHOIS is one listed resource with server lists, so under the ruling on catalogues it is a mention.
- remove **FTP** (mentions): Anonymous FTP is the access method for listed resources and a catalogued section; the document only lists FTP sites and does not analyse FTP. Second opinion: **agrees**. Anonymous FTP is the access method for listed resources and a catalogue section; the document only lists sites and explains basic use, so it is a mention.
- remove **Gopher** (mentions): Gopher gets a short catalogue entry among many resources. Second opinion: **agrees**. Gopher gets a short catalogue entry among many resources; under the catalogue ruling it is a mention.

## RFC1470 (1993) FYI on a Network Management Tool Catalog: Tools for Monitoring and Debugging TCP/IP Internets and Interconnected Devices

network management, SNMP, traceroute, benchmarking, packet capture → network management

RFC 1470 is a catalog of network management tools (FYI 2); under the ruling, subjects listed in a catalog are mentions, and only the document's whole subject (network management tools) is about. SNMP, traceroute, benchmarking and packet capture are recurring entries and keyword categories, so they are mentions.

- remove **SNMP** (mentions): SNMP tools are many catalog entries, but catalog-listed subjects are mentions. Second opinion: **agrees**. The document is a tool catalog; SNMP agents, managers and libraries are many of its entries, but under the review's ruling subjects a catalog lists are mentions. The catalog is about network management tools as a whole.
- remove **traceroute** (mentions): Traceroute is one catalog entry among many, so only a mention. Second opinion: **agrees**. Traceroute and hopcheck are individual entries in a catalog. Listed subjects are mentions, and the catalog is not about traceroute.
- remove **benchmarking** (mentions): Benchmark tools are a keyword category and a few entries in a catalog, so a mention. Second opinion: **agrees**. Benchmark is one keyword category, with a handful of entries such as ttcp, LADDIS and spray. Under the catalog ruling these are mentions. The document does not define benchmarking methodology.
- remove **packet capture** (mentions): Packet capture tools are catalog entries, not the document's subject. Second opinion: **agrees**. tcpdump, etherfind and Sniffer are catalog entries. The document does not specify capture or trace file formats, so packet capture is only a listed subject and therefore a mention.

## RFC1482 (1993) Aggregation Support in the NSFNET Policy-Based Routing Database

CIDR, BGP, RPSL → CIDR

The memo is about deploying CIDR aggregation on the NSFNET and proposing a CIDR Aggregate Registry, so CIDR is about. BGP-4 is the protocol used to exchange aggregates, so it is uses. The registry is a policy database that only suggests RIPE-81 syntax, so RPSL is a mention.

- remove **BGP** (uses): BGP-4 is the protocol over which aggregates are accepted and announced; the document does not change or specify BGP itself. Second opinion: **keep**. The memo is a BGP-4 deployment document (bgpdepl WG) that specifies how the backbone accepts, proxy-generates and announces aggregates with BGP peers, along with the related policy configuration. That is BGP operations and policy, not mere use of the protocol.
- remove **RPSL** (mentions): The RIPE-81 syntax is noted only as one way to represent registry entries, and the registry is not an RPSL specification. Second opinion: **keep**. Section 3 proposes a CIDR Aggregate Registry, a community routing-policy registry of aggregate announcements and AS topology. It is meant to interwork with the RIPE routing database, and the tag covers Internet routing registries. A reader browsing that subject would expect this RFC.

## RFC1486 (1993) An Experiment in Remote Printing

fax, media types, ENUM → fax, ENUM

The RFC defines remote printing to G3 fax devices over Internet mail, with telephone numbers mapped into DNS names under tpc.int. Fax and the number-to-DNS mapping are the subject. The media type registrations are ordinary use of MIME, so media types is uses.

- remove **media types** (uses): It registers its own application/remote-printing type and image/tiff, which is the ordinary registration a MIME-based protocol needs, not work on media type rules. Second opinion: **agrees**. The document defines application/remote-printing and registers image/tiff only as the ordinary type registrations its MIME-based protocol needs; it does not work on media type rules, so this is uses.

## RFC1496 (1993) Rules for downgrading messages from X.400/88 to X.400/84 when MIME content-types are present in the messages

X.400, MIME → X.400

The document is about downgrading X.400(88) to X.400(84) and updating RFC 1328, so X.400 is about. MIME content is only encapsulated inside an IA5 body part and converted per RFC 1494; it is used as designed, not specified or changed here. SMTP and message format appear only as endpoints or placement notes.

- remove **MIME** (uses): MIME headers and content types are carried inside an IA5 body part, with conversion delegated to RFC 1494; MIME is used as designed, not defined or changed. Second opinion: **keep**. The document defines a MIME encapsulation format (MIME-version, Content-type, Content-transfer-encoding headers in an IA5 body part) and the rules for gateways handling MIME content-types; its title and purpose are about MIME content-types in downgrading, so MIME readers would expect it. It is more than simple use of MIME as designed.

## RFC1520 (1993) Exchanging Routing Information Across Provider Boundaries in the CIDR Environment

CIDR, BGP → CIDR

The document is operational guidance for the transition to CIDR: how CIDR-capable and incapable providers exchange routes, aggregate and de-aggregate. It's about CIDR. BGP is only the protocol used (BGP-4 deployment, internal BGP, ATOMIC_AGGREGATE) and the document specifies nothing new about BGP, so BGP is uses.

- remove **BGP** (uses): BGP-4 and internal BGP are used as the inter-domain protocol in the scenarios; the document does not change, extend or analyse BGP itself. Second opinion: **keep**. The document is operational guidance on inter-domain route exchange (aggregation, controlled de-aggregation, ATOMIC_AGGREGATE handling) and on the effect of running BGP-4/IDRP and internal BGP on interior routing. That is deploying and operating BGP, not just using it, and BGP readers would want it. It is also doubtful enough that I keep the tag.

## RFC1569 (1994) Principles of Operation for the TPC.INT Subdomain: Radio Paging -- Technical Procedures

paging, ENUM, SMTP → paging, SMTP

The document specifies radio paging via Internet mail: mapping telephone numbers to tpc.int names, routed with wildcard MX records, using SMTP MAIL/SEND. Paging is about; the SMTP section (MAIL vs SEND, latency) is a real treatment of SMTP semantics in this setting and is kept. ENUM is a different mechanism (this predates it), and DNS wildcard MX is only used as designed.

- remove **ENUM** (wrong-meaning): ENUM is the later E.164-in-DNS standard (e164.arpa); this is the separate tpc.int telephone-number-to-domain mapping, not ENUM. Second opinion: **keep**. The taxonomy defines ENUM as telephone numbers in the DNS. Section 2.1 defines its own mapping of E.164 numbers to DNS names (reversed digits under tpc.int) and section 2.2 routes them with wildcard MX records. It is an ENUM precursor that a reader browsing that page would want, and it is not a use of the later e164.arpa standard.

## RFC1576 (1994) TN3270 Current Practices

TN3270, Telnet → TN3270

The document describes TN3270 practice: 3270 terminal emulation carried over Telnet with existing options. It says "TN3270 makes use of existing Telnet options and does not define any additional options or commands", so Telnet is used as designed and TN3270 is the subject.

- remove **Telnet** (uses): TN3270 maps onto existing Telnet options and commands and defines nothing new for Telnet, so this is use as designed. Second opinion: **agrees**. RFC 1576 says "TN3270 makes use of existing Telnet options and does not define any additional options or commands." It only describes how existing options (BINARY, TERMINAL-TYPE, EOR, ECHO, TIMING-MARK) and commands (BREAK, IP, NOP) are negotiated and mapped for 3270 emulation. That is use of Telnet as a substrate, and TN3270 is the subject.

## RFC1580 (1994) Guide to Network Resource Tools

user guides, Gopher, WAIS, WHOIS, X.500, Netnews, mailing lists, IRC, FTP → user guides

RFC 1580 is an FYI user guide that surveys many network resource tools. Under ruling 3, the tools it lists (Gopher, WAIS, WHOIS, X.500, Netnews, LISTSERV, IRC, FTP) are mentions. Only the document-wide subject, user guides, is about.

- remove **Gopher** (mentions): Gopher is one of many tools surveyed in this guide, so it is a mention even with its own section. Second opinion: **agrees**. The guide is a user guide surveying many tools; under the ruling that subjects listed in a survey or user guide are mentions, Gopher having its own section does not make the document about it.
- remove **WAIS** (mentions): WAIS is one surveyed tool in a user guide, so it is a mention. Second opinion: **agrees**. WAIS is one of many tools covered in a user guide, so it is a mention even with a full section.
- remove **WHOIS** (mentions): WHOIS is one surveyed tool in a user guide, so it is a mention. Second opinion: **agrees**. WHOIS is one surveyed tool in the guide; a section on its usage does not make the whole document about it.
- remove **X.500** (mentions): X.500 is one surveyed tool in a user guide, so it is a mention. Second opinion: **agrees**. X.500 is one surveyed tool in the user guide, so it is a mention despite its section.
- remove **Netnews** (mentions): Netnews is one surveyed tool in a user guide, so it is a mention. Second opinion: **agrees**. Netnews is one of the surveyed tools in a user guide, so it is a mention.
- remove **mailing lists** (mentions): LISTSERV is one surveyed tool in a user guide, so it is a mention. Second opinion: **agrees**. LISTSERV is one surveyed tool, so mailing lists are only a mention.
- remove **IRC** (mentions): IRC gets a brief entry among the other tools, so it is a mention. Second opinion: **agrees**. IRC gets only a brief entry under 'other tools', which is a mention.
- remove **FTP** (mentions): FTP is the underlying access mechanism for Archie, BITFTP and Trickle, and the guide explicitly leaves it out of scope. Second opinion: **agrees**. The guide explicitly leaves FTP out of scope and only describes tools that reach FTP archives, so FTP is a mention.

## RFC1614 (1994) Network Access to Multimedia Information

Gopher, WAIS, web, HTTP, HTML, URI, SGML, MIME → web

The document is a survey and evaluation report on networked multimedia access that ends by recommending the World-Wide Web (section 6.3). Under the survey ruling, the systems and standards it reviews (Gopher, WAIS, HTTP, HTML, URI, SGML, MIME) are mentions. Only `web` is about the document as a whole.

- remove **Gopher** (mentions): Gopher is one of several systems surveyed, so even with its own section it is a mention under the survey ruling. Second opinion: **agrees**. The report is a requirements survey that evaluates Gopher, WAIS and WWW (plus research systems and standards) against user needs. Under the survey ruling, a surveyed system is a mention even with its own section. It specifies nothing new for Gopher.
- remove **WAIS** (mentions): WAIS is one surveyed system with its own section, which the survey ruling treats as a mention. Second opinion: **agrees**. WAIS is one of three surveyed systems, described in section 3.2 and judged against requirements. The ruling treats that as a mention, and the document adds nothing to WAIS itself.
- remove **HTTP** (mentions): HTTP and HTTP2 are described as components of one surveyed system, not as the subject of the report. Second opinion: **agrees**. HTTP and the proposed HTTP2 are described as components of the surveyed WWW system. The report neither defines nor extends HTTP; it only recommends work on WWW generally. The 'web' tag already covers that focus.
- remove **HTML** (mentions): HTML is described as part of the surveyed WWW system, so it is a mention. Second opinion: **agrees**. HTML and HTML2 appear as part of the surveyed WWW system, with the proposed enhancements reported rather than specified. This is a mention under the survey ruling.
- remove **URI** (mentions): URL and URN syntax is explained as part of the surveyed WWW system, so it is a mention. Second opinion: **agrees**. URL and URN syntax is explained briefly as one part of the WWW system being surveyed. The document does not define or extend it, so it is a mention.
- remove **SGML** (mentions): SGML is one of several hypermedia standards catalogued in section 5. Second opinion: **agrees**. SGML is one of several hypermedia structuring standards catalogued in section 5 (alongside HyTime, MHEG, ODA, PREMO and Acrobat). The ruling treats catalogued items as mentions.
- remove **MIME** (mentions): MIME is described as one of the other standards listed in section 5.3. Second opinion: **agrees**. MIME is one entry in the 'Other Standards' catalogue (5.3). The report notes that it separates media type from encoding, but it does not define or extend MIME, so it is a mention.
- note: flag: removes Gopher, the tagger's primary tag
- note: flag: removes WAIS, the tagger's primary tag

## RFC1632 (1994) A Revised Catalog of Available X.500 Implementations

X.500, LDAP → X.500

RFC 1632 is a catalogue of X.500 implementations, so under the catalogue ruling only the document's whole subject, X.500, is about; the products it lists are mentions. LDAP is one keyword and several entries among 26, so it is mentioned and not about.

- remove **LDAP** (mentions): LDAP is one of the subjects the catalogue lists (a keyword and several product entries), not the subject of the document as a whole. Second opinion: **agrees**. RFC 1632 is a catalogue of X.500 implementations. Under the ruling that subjects a catalogue lists are mentions, LDAP is only one keyword and a few product entries (U-M LDAP, maX.500, DOS-DE). The subject of the document as a whole is X.500, not LDAP.

## RFC1635 (1994) How to Use Anonymous FTP

FTP, user guides, compression → FTP, user guides

RFC 1635 is an FYI user guide to anonymous FTP for novices. FTP is the document's subject and stays about, and user guides is about because the document is itself an FYI guide. Under the survey/user-guide ruling, the packaging utilities it lists (compress, gzip and others) are mentions. Compression is only one themed section, so it is a mention.

- remove **compression** (mentions): The compression formats are a catalogue of utilities within a user guide, so they are mentions under the ruling. Second opinion: **agrees**. RFC 1635 is a user guide to anonymous FTP. Its list of compress, tar, zip, gzip and similar utilities is a non-exhaustive catalogue, and the ruling counts catalogued subjects as mentions. The document defines and changes no compression format.

## RFC1636 (1994) Report of IAB Workshop on Security in the Internet Architecture - February 8-10, 1994

security, firewall, QoS, authentication → security

RFC 1636 is an IAB workshop report on Internet security architecture. Under the ruling on workshop reports, only the workshop's own subject (security) is about; the listed topics (firewall, QoS, authentication) are mentions, even with their own sections. I judge them mentions and keep security.

- remove **firewall** (mentions): Firewall architecture is a section in a workshop report; listed subjects in a workshop report are mentions. Second opinion: **agrees**. This is an IAB workshop report; under the ruling, subjects it reports on are mentions. Firewall architecture is one section, not the subject of the whole document, which is general Internet security.
- remove **QoS** (mentions): Secure QoS forwarding is one workshop topic with its own section, which the ruling treats as a mention. Second opinion: **agrees**. Secure QoS forwarding is one workshop topic with its own section (Section 4). Under the workshop-report ruling that is a mention, not the subject of the document as a whole.
- remove **authentication** (mentions): The authentication service is one reported topic among several, so it is a mention under the workshop-report ruling. Second opinion: **agrees**. The authentication service (Section 5) is one reported topic among several. Under the workshop-report ruling it is a mention; the report as a whole is about security architecture, which the security tag already covers.

## RFC1642 (1994) UTF-7 - A Mail-Safe Transformation Format of Unicode

Unicode, character sets, MIME → Unicode, character sets

RFC 1642 defines UTF-7, a Unicode transformation format, and registers it as a MIME charset (UNICODE-1-1-UTF-7). Unicode and character sets are about; MIME is only used, since the document uses Content-Type, content transfer encodings and RFC 1522 headers as designed. Modified Base64 is a component of the encoding, but the document does not define Base64 itself.

- remove **MIME** (uses): It uses MIME's charset parameter, content transfer encodings and header encoding as designed, without extending MIME itself. Second opinion: **keep**. RFC 1642 defines a new MIME charset (UNICODE-1-1-UTF-7), a Modified Base64 variant designed for RFC 1522 header Q-encoding, and has a section on use within MIME. This is registration and extension of MIME's charset mechanism, not ordinary use. A reader on the MIME page would expect it.

## RFC1689 (1994) A Status Report on Networked Information Retrieval: Tools and Groups

Gopher, WAIS, WHOIS, X.500, HTTP, URI, directory services → Gopher

RFC 1689 is a status report/catalogue of NIR tools and groups (FYI 25). Under the survey/catalogue ruling, the tools it lists (Gopher, WAIS, WHOIS, X.500, HTTP, URI, directory services) are mentions. No tag covers the document as a whole; the strongest carried tag stays only to satisfy the one-tag minimum.

- remove **WAIS** (mentions): WAIS is a catalogued tool entry in a status report, so a mention. Second opinion: **agrees**. RFC 1689 is a status report cataloguing NIR tools; under the survey/catalogue ruling WAIS is a listed entry, so it is a mention. The report does not specify or extend WAIS.
- remove **WHOIS** (mentions): WHOIS is one listed tool and the WNILS group is one listed group; the report only catalogues them. Second opinion: **agrees**. WHOIS is one catalogued tool and WNILS one catalogued group; under the survey ruling both are mentions, not the subject of the document as a whole.
- remove **X.500** (mentions): X.500 White Pages is a catalogue entry; the report does not specify or analyse it. Second opinion: **agrees**. X.500 White Pages is one tool entry in the catalogue and is only listed and reported on, not specified or analysed. Survey ruling makes it a mention.
- remove **HTTP** (mentions): HTTP appears only within the World-Wide Web catalogue entry; not the subject of the report. Second opinion: **agrees**. HTTP appears only inside the World-Wide Web catalogue entry. The report neither specifies nor extends HTTP, so it is a mention.
- remove **URI** (mentions): The URI working group is one entry among many groups reported on. Second opinion: **agrees**. The URI working group is one group entry in the catalogue. Per the survey ruling it is a mention, and the report defines nothing about URIs.
- remove **directory services** (mentions): Directory services is a grouping within the overview of listed tools, not the document's subject. Second opinion: **agrees**. Directory services is only a grouping in the overview section of a catalogue. The document's subject is networked information retrieval tools as a whole, so it is a mention.
- note: flag: every tag judged uses/mentions/wrong-meaning; Gopher kept so that a tag remains (R7)
- note: flag: removes WAIS, the tagger's primary tag
- note: flag: removes WHOIS, the tagger's primary tag

## RFC1700 (1994) Assigned Numbers

IANA, media types, character sets, MIB → IANA

RFC 1700 is a registry listing (Assigned Numbers) whose subject is the IANA registry itself. Under the ruling on registry listings, the subjects it lists (media types, character sets, MIB/OIDs, and the TCP, DNS, DHCP, Telnet, multicast and ICMP tables) are only mentions. Only IANA is about.

- remove **media types** (mentions): The media type table is one listed registry in a registry listing, so it is a mention. Second opinion: **agrees**. RFC 1700 is a registry listing (Assigned Numbers); under the ruling on catalogues and registry listings, the media types section is one listed registry, so it is a mention. Only the registry as a whole (IANA) is about.
- remove **character sets** (mentions): The character set registry is one section of the listing, so it is a mention even though it is long. Second opinion: **agrees**. The character set registry is one long section of an Assigned Numbers listing. The ruling says subjects listed in such a registry are mentions even when long.
- remove **MIB** (mentions): The SMI/MIB OID assignments are one registry among many in the listing. Second opinion: **agrees**. The SMI/MIB OID and enterprise number assignments are one registry among many in the listing, so they are a mention. The document doesn't define MIB modules.

## RFC1709 (1994) K-12 Internetworking Guidelines

user guides, network management → user guides

RFC 1709 is an FYI guide for K-12 schools on building campus TCP/IP networks, so user guides is about. Network management is only one section (NOC/NIC, SNMP monitoring, DNS administration), and the document is a guide, so under the ruling on guides its listed subjects are mentions. I judged it about only as an area the guide covers in a section; per the ruling it is demoted to mentions.

- remove **network management** (mentions): As a user guide, its section on NOC/NIC operations and monitoring is a listed subject, not the document's own subject. Second opinion: **agrees**. This is an FYI user guide whose subject as a whole is building K-12 campus TCP/IP networks. The "Network Management and Operational Monitoring" section and the NOC/NIC section are listed topics within it. Under the ruling on user guides, such subjects are mentions.

## RFC1718 (1994) The Tao of IETF - A Guide for New Attendees of the Internet Engineering Task Force

IETF process, user guides, RFC series → IETF process, user guides

RFC 1718 is a newcomers' guide (FYI 17) to the IETF, its structure and meeting practice. IETF process and user guides are about the whole document. The RFC series section covers RFC, FYI and STD sub-series, but it is one section of a user guide, so it is a mention under the ruling on guides.

- remove **RFC series** (mentions): The FYI/STD/RTR sub-series and Internet-Drafts are covered in one section of a user guide, so under the ruling on guides they are a mention. Second opinion: **agrees**. RFC 1718 is a user guide to IETF meetings; the RFC/FYI/STD/RTR sub-series and Internet-Draft material is one section ("RFCs and Internet-Drafts") plus retrieval pointers. Under the guide ruling, subjects it covers are mentions, and the document as a whole is about the IETF, not the RFC series.

## RFC1731 (1994) IMAP4 Authentication Mechanisms

IMAP, Kerberos, GSS-API, OTP → IMAP, authentication

RFC 1731 defines IMAP4 AUTHENTICATE mechanisms, so it extends IMAP and is about authenticating users to an IMAP server. Kerberos V4, GSSAPI and S/Key are the existing technologies the mechanisms are built on, used as designed, so they are uses.

- remove **Kerberos** (uses): It uses Kerberos V4 tickets and authenticators as designed to authenticate to the IMAP server, without changing or analysing Kerberos. Second opinion: **agrees**. Section 2 uses Kerberos V4 tickets and authenticators as designed to authenticate to IMAP. It does not change or analyse Kerberos, so this is use.
- remove **GSS-API** (uses): It calls GSS_Init_sec_context and GSS_Seal in the ordinary way to carry an IMAP authentication exchange. Second opinion: **keep**. Section 3 defines a complete GSSAPI authentication mechanism for IMAP, with its token exchange and protection-level bit-masks. A reader browsing GSS-API and its mechanisms would expect it, and it is doubtful enough to keep.
- remove **OTP** (uses): It uses the existing S/Key one-time-password system as an IMAP login mechanism, without defining or extending it. Second opinion: **agrees**. Section 4 only uses the existing S/Key system as an IMAP login mechanism. It defines no new OTP behaviour, so this is use.
- add **authentication** (secondary): The whole document is about user authentication and protection negotiation for IMAP. Quote (1. Introduction): "for identifying and authenticating a user to an IMAP4 server"

## RFC1739 (1994) A Primer On Internet and TCP/IP Tools

user guides, traceroute, FTP, Telnet, Finger, Gopher, WHOIS, WAIS, ICMP → user guides

RFC 1739 is an introductory user guide/tutorial covering many tools; under the ruling, subjects it surveys (FTP, Telnet, Finger, Gopher, WHOIS, WAIS, traceroute, ICMP) are mentions, and only the document as a whole (user guides) is about. Nothing specifies or analyses any one tool; each is a session walkthrough.

- remove **traceroute** (mentions): One tool among many in a user guide; its section shows usage and a brief explanation, so it is a surveyed subject. Second opinion: **agrees**. A user guide surveying many tools; under the ruling, subjects listed in a user guide are mentions, and the traceroute section is just usage plus a short technical note.
- remove **FTP** (mentions): A surveyed tool with a sample session in a user guide, not the document's subject. Second opinion: **agrees**. FTP is one surveyed tool in a user guide; the document as a whole is the primer, not about FTP.
- remove **Telnet** (mentions): A surveyed tool in a user guide; also used to reach other services. Second opinion: **agrees**. Telnet is a surveyed tool and a means of reaching other services in a user guide; it is a mention under the survey/user-guide ruling.
- remove **Finger** (mentions): One surveyed tool in the user guide. Second opinion: **agrees**. Finger is one tool among many in the guide; it only shows usage and points to RFC 1288, so it is a mention.
- remove **Gopher** (mentions): One surveyed tool in the user guide with its own section. Second opinion: **agrees**. Gopher gets its own section, but the ruling says subjects in a user guide are mentions even with their own section.
- remove **WHOIS** (mentions): A surveyed tool with its own section in a user guide. Second opinion: **agrees**. WHOIS is one surveyed lookup tool with a sample session in a user guide; it is a mention under the ruling.
- remove **WAIS** (mentions): Briefly described among other information servers in a guide. Second opinion: **agrees**. WAIS gets only a short paragraph among other information servers, so it is a mention.
- remove **ICMP** (mentions): ICMP is named as what ping and traceroute use; no ICMP content itself. Second opinion: **agrees**. ICMP is only named as what ping and traceroute use; the document says nothing about ICMP itself.

## RFC1751 (1994) A Convention for Human-Readable 128-bit Keys

key management, OTP → key management

The document defines a convention for representing 128-bit keys as English words, which is about key handling, so key management stays. It reuses S/Key's word dictionary and code as a component, but it does not specify or extend the one-time password system; OTP is uses. SNMP and MD5 are named only as motivation.

- remove **OTP** (uses): It reuses S/Key's word dictionary and conversion code as a component but does not specify or extend the one-time password system. Second opinion: **agrees**. The RFC defines a convention for writing 128-bit keys as twelve English words. It reuses S/Key's btoe/etob routines and dictionary as a component, wrapping them to handle two 64-bit halves. It doesn't change or specify the one-time password system, and the keys it handles, such as the MD5 keys for SNMPv2, aren't one-time passwords. So it is about key representation (key management) and only uses S/Key.

## RFC1810 (1995) Report on MD5 Performance

MD5, IPv6 → MD5

The report measures and analyses MD5's performance and proposes a parallel-chaining modification, so MD5 is about. IPv6 is only the context in which MD5 is the proposed default; the document does not specify or analyse IPv6 itself, so it is mentions. The document is a performance report on MD5 and does not rest on IPv6 behaviour.

- remove **IPv6** (mentions): IPv6 is only the context for MD5's proposed use as authentication option; nothing new is learnt about IPv6 itself. Second opinion: **keep**. The document is a real analysis of IPv6's default authentication mechanism: it concludes MD5 can't keep pace with high-speed networks and argues that its use as the required default in IPv6 should be reconsidered and that multiple required algorithms be specified. The Security Considerations say the whole document addresses a security mechanism for IPv6. That is a finding about IPv6's authentication design and an algorithm-choice recommendation, so IPv6 readers would want it.

## RFC1855 (1995) Netiquette Guidelines

user guides, email, mailing lists, Netnews → user guides

RFC 1855 is an FYI user guide of Netiquette for users, administrators and moderators. Under the ruling on surveys and user guides, the services it covers (email, mailing lists, NetNews, FTP, WWW, IRC) are mentions even where they have their own sections. Only "user guides" is about the document as a whole.

- remove **email** (mentions): Email etiquette is one of the services the user guide covers, and the ruling treats such subjects as mentions. Second opinion: **keep**. Sections 2.1.1 and 2.2 are extensive email user and administrator guidance, and the mail rules also underlie section 3. This is core netiquette content, not a passing mention.
- remove **mailing lists** (mentions): Mailing list etiquette has its own sections, but the ruling treats subjects a user guide covers as mentions. Second opinion: **keep**. Dedicated user (3.1.2), administrator (3.2.2) and moderator guidance for mailing lists (-request aliases, auto-replies, cross-posting) makes lists a main subject. The document is guidance on using them, not a survey that lists them.
- remove **Netnews** (mentions): NetNews etiquette has its own sections, but the ruling treats subjects a user guide covers as mentions. Second opinion: **keep**. Sections 3.1.3 and 3.2.3 plus the moderator guidance give detailed NetNews conduct rules (hierarchies, cross-posting, cancellation, moderated groups, feeds). Readers of the Netnews subject would expect this RFC, so I'm keeping it given the doubt.

## RFC1862 (1995) Report of the IAB Workshop on Internet Information Infrastructure, October 12-14, 1994

internet architecture, workshop reports, HTTP caching, URN → internet architecture, workshop reports

This is an IAB workshop report on Internet information infrastructure. Under the survey/workshop ruling, the subjects it reports on (caching, URNs, DNS, security) are mentions. Only the workshop report itself and the information architecture it argues for are about. The report's one real subject is the information architecture, so internet architecture stays.

- remove **HTTP caching** (mentions): The caching and replication discussion is generic middleware for many services, and this is a workshop report, so the reported subject is only a mention. Second opinion: **agrees**. This is a workshop report, and caching/replication is one of several breakout topics. It is a generic middleware architecture for many services, not HTTP caching itself, so the workshop-report ruling makes it a mention.
- remove **URN** (mentions): URN resolution is one topic among many reported from the breakout groups; under the workshop-report ruling it is a mention. Second opinion: **agrees**. URNs and resolution appear in the Group 2 reports (section 5.1) as one topic among many in a workshop report. The report doesn't specify URNs, so under the workshop-report ruling they are a mention.

## RFC1865 (1996) EDI Meets the Internet Frequently Asked Questions about Electronic Data Interchange (EDI) on the Internet

EDI, email, FTP → EDI

The document is an FAQ about EDI over the Internet. It is a user guide and catalogue, so the subjects it surveys (email, FTP, MIME, mailing lists, PKI and others) are mentions under the ruling. Only EDI, the subject of the document as a whole, is about.

- remove **email** (mentions): Email is one of several transports surveyed in the FAQ (SMTP, UUCP, POP, MIME, FTP, gopher and HTTP), so it is a mention under the survey ruling. Second opinion: **agrees**. This FAQ carries EDI over Internet email (SMTP/MIME) as a transport (§3.2, §5.7a) without defining or extending email. It is an introductory FAQ, so email is a mention under the survey/user-guide ruling and a use under the transport test.
- remove **FTP** (mentions): FTP is listed as one of several Internet services and transport options, and the document does not specify it. Second opinion: **agrees**. FTP appears as one of several transports (§3.3, §5.7b). The trading-partner conventions for accounts and file names are ordinary use of FTP, not a change to it. The many ftp:// URLs are only pointers to resources.

## RFC1937 (1996) "Local/Remote" Forwarding Decision in Switched Data Link Subnetworks

ATM, addressing → addressing

The memo proposes extending the IP subnet architecture so the local/remote forwarding decision is decoupled from addressing on SVC-based subnetworks, with a section on LAG address assignment. That makes addressing the subject. ATM is the main running example, but the document is generic about SVC subnetworks and uses ATM (RFC1577) as the illustration, so ATM is a mention. The other tags are passing mentions.

- remove **ATM** (mentions): ATM and RFC1577 serve as the main example of an SVC subnetwork, but the document is generic across SVC technologies and neither specifies nor analyses ATM itself. Second opinion: **keep**. The memo analyses how the RFC 1577 Classical IP over ATM LIS model constrains use of SVCs and proposes relaxing it, so it learns something new about IP over ATM. ATM is the principal SVC technology and the tag covers IP over ATM, so ATM readers would expect it. It comes from the ROLC working group, and when in doubt I keep.
- note: flag: removes ATM, the tagger's primary tag

## RFC1948 (1996) Defending Against Sequence Number Attacks

TCP, randomness → TCP, randomness, MD5

The document changes how TCP implementations choose initial sequence numbers, using a keyed hash of the connection 4-tuple, to block sequence guessing. Under ruling 1, its recommendation of MD5 for the hash F makes it about MD5 as well. Randomness stays because the secret's generation is part of the design.

- add **MD5** (secondary): The document chooses MD5 as the hash for F, and ruling 1 makes an algorithm choice for a protocol about that algorithm. Quote (The Fix): "MD5 [9] is a good choice, since the code is widely available."

## RFC1986 (1996) Experiments with a Simple File Transfer Protocol for Radio Links using Enhanced Trivial File Transfer Protocol (ETFTP)

NETBLT, TFTP, amateur radio, satellite → NETBLT, satellite

The document specifies ETFTP, a NETBLT implementation with modified message formats and timers, tested over half-duplex UHF satellite radio links. NETBLT and satellite stay. TFTP is only the code base and command-set model, and AX.25 is a link whose parameters were tuned, so both are removed.

- remove **TFTP** (mentions): TFTP source code is reused and the command set is similar, but the document does not change or specify TFTP. Second opinion: **keep**. ETFTP is built from TFTP source, named after TFTP, shares its command set and limits, and the security section says TFTP's problems are repeated. It is an enhanced TFTP variant that changes how TFTP behaves, so a reader on the TFTP page would want it. The tagger tagged it, and when in doubt, keep.
- remove **amateur radio** (uses): AX.25 is used as the link layer, with its p-persistence, slot time and TX tail parameters tuned, but the document does not extend AX.25 or analyse it in depth. Second opinion: **agrees**. AX.25 is the link layer the experiments run over. The document tunes its parameters (p-persistence, slot time, TX tail, TX delay) to fit the tactical radio, but it does not extend or specify AX.25 and learns nothing new about it. The work is on the satellite and radio link, not on amateur packet radio, so this is use.

## RFC2003 (1996) IP Encapsulation within IP

IP-in-IP, ICMP, PMTUD → IP-in-IP

RFC 2003 specifies IP-in-IP encapsulation itself (outer header fields, protocol 4, tunnel soft state), so IP-in-IP is about. ICMP relaying and tunnel MTU discovery are analyses of how ICMP and PMTUD behave inside tunnels, but they mostly say how these are used or handled by the encapsulator rather than learning something new about them, so both are judged uses.

- remove **ICMP** (uses): Sections 4-5 define how the encapsulator handles and relays ICMP messages, which uses ICMP as designed without changing or analysing ICMP itself. Second opinion: **keep**. Section 4 defines how ICMP messages are handled, translated (e.g. Code 0 to 1, Time Exceeded to Host Unreachable) or not relayed when they come from inside a tunnel. Section 5 notes that ICMP's 8-octet return limit blocks relaying. That defines ICMP behaviour in a new setting and says something new about it, so ICMP is more than used.
- remove **PMTUD** (uses): Tunnel MTU discovery applies existing Path MTU Discovery to tunnels, using it as designed rather than extending or analysing it. Second opinion: **keep**. Section 5.1 requires encapsulators to support PMTUD soft state, specifies the MTU the encapsulator reports (tunnel MTU minus the outer header), and analyses where PMTUD fails in tunnels, such as when the sender did not set DF. That defines and analyses how PMTUD behaves across tunnels, so it is more than a plain use.

## RFC2023 (1996) IP Version 6 over PPP

PPP, IPv6 → PPP

The RFC defines IPV6CP, the PPP NCP for IPv6, and encapsulation of IPv6 in PPP, so PPP is about. IPv6 is only used as the carried protocol; link-local formation is a PPP-specific mapping, so IPv6 is uses under the instructions (an IPv6 variant using usual addresses).

- remove **IPv6** (uses): Carries IPv6 over PPP and forms link-local addresses in the ordinary IPv6 format, without changing or analysing IPv6 itself. Second opinion: **keep**. The document carries IPv6 over PPP, but it also sets out how IPv6 behaves on PPP links. Section 5 defines link-local address formation from the negotiated interface token, and it recommends that DupAddrDetectTransmits default to zero when the token is negotiated. That changes IPv6 autoconfiguration behaviour in a new setting. The abstract also names IPv6 link-local addresses as a deliverable, and IPv6 readers would expect to find this RFC. The case is borderline, so I keep the tag.

## RFC2032 (1996) RTP Payload Format for H.261 Video Streams

RTP payload format, codecs, RTCP → RTP payload format, RTCP

The document specifies the H.261 RTP payload format, with its own header and fragmentation rules, plus two H.261-specific RTCP packets (FIR, NACK). The RTCP tag is kept because the document defines new RTCP packet types. The codecs tag is judged uses: the H.261 codec is overviewed, but the document only packetizes it.

- remove **codecs** (uses): H.261 is packetized, not defined or changed; the codec structure is only background for the payload format, so it is used as designed. Second opinion: **keep**. The taxonomy has no H.261 tag, and the document does more than packetize. It reviews H.261's GOB/MB/Huffman structure, discusses how its INTER-frame coding behaves under packet loss, and defines H.261-specific header hints and FIR/NACK control. A reader browsing codecs for H.261 would expect to find it, and in doubt the tag stays.

## RFC2035 (1996) RTP Payload Format for JPEG-compressed Video

RTP payload format, codecs → RTP payload format

The document is the RTP payload format for JPEG video: it defines the RTP/JPEG header, type codes, Q-derived quantization tables and fragmentation. RTP payload format is about, and RTP is implied by it. The codecs tag only names the JPEG coding that the payload carries, and the JPEG standard itself is not defined here, so codecs is uses.

- remove **codecs** (uses): The document packetizes the existing JPEG codec's output and defines no codec of its own, so it uses the codec as designed. Second opinion: **keep**. The taxonomy has no JPEG tag, and the document defines the JPEG video subset itself: type codes with sampling factors, fixed Huffman tables, quantization tables derived from Q, restart-marker handling, and code that rebuilds JPEG headers. A reader browsing codecs for JPEG/Motion-JPEG would expect it, so it is about the codec and not just a use of it.

## RFC2072 (1997) Router Renumbering Guide

renumbering, DNS, CIDR, NAT → renumbering

The document is a renumbering guide for routers, so renumbering is about. DNS, NAT and CIDR are covered as things renumbering interacts with. The document is a guide, not an analysis of those technologies, so they are mentions. The rejected routing, DHCP and SNMP tags are also mentions, and addressing is implied by renumbering.

- remove **DNS** (mentions): DNS sections describe how to use A, CNAME and PTR records during renumbering. That is practical use in a guide, not analysis of DNS. Second opinion: **keep**. Sections 5.4 and 7.3 go beyond using DNS. They analyse how DNS caching delays a flag-day cutover, how forward and reverse zones are controlled by different parties, and how to run old and new records side by side. A reader on the DNS page would want this, and it is doubtful enough to keep.
- remove **CIDR** (mentions): CIDR and classless routing are pitfalls to plan for in the guide. The document does not specify or analyse CIDR. Second opinion: **keep**. Section 6.1.1 is a real analysis of classless routing in deployment. It covers aggregation failures seen in RFC 1879/1897 tests, discontiguous networks, VLSM and router-host interactions. It shows where CIDR works and fails, which is more than just using it.
- remove **NAT** (mentions): NAT gets one subsection on its use and limits in renumbering. This is a brief survey of caveats within a guide, not an analysis of NAT. Second opinion: **keep**. Section 5.6 is a dedicated analysis of NAT's role in renumbering and its limits. It lists what NAT breaks (TCP/UDP checksums, ICMP, DNS, FTP PORT), its performance needs, and its lack of a management MIB. That tells readers something about NAT's behaviour in this setting.

## RFC2076 (1997) Common Internet Message Headers

message format, MIME, Netnews → message format

The document is a catalogue table of message headers (abstract: "a table of commonly occurring headers"), so only message format is about as the document as a whole. MIME and Netnews headers are subjects it lists, which the catalogue ruling makes mentions.

- remove **MIME** (mentions): MIME headers are some of the entries in a catalogue; under the catalogue ruling they are mentions. Second opinion: **agrees**. RFC 2076 is a catalogue of message headers. Under the catalogue ruling, the MIME headers it lists (Content-Type, Content-MD5 and so on) are mentions. The document as a whole is about the message headers themselves, not MIME.
- remove **Netnews** (mentions): Usenet headers are listed entries in the catalogue, not the document's subject. Second opinion: **agrees**. The Usenet headers (Newsgroups, Xref, Supersedes) are entries in a catalogue. It covers headers in both email and Usenet, and it says the Usenet-only ones are not standardized for email. Under the catalogue ruling they are mentions.

## RFC2079 (1997) Definition of an X.500 Attribute Type and an Object Class to Hold Uniform Resource Identifiers (URIs)

directory services, URI → directory services

The RFC defines a directory schema (the labeledURI attribute and labeledURIObject class) for LDAP and X.500 directories, so directory services is the subject. It uses URIs as attribute values and expresses the schema in the LDAP/X.500 models without changing any of them. HTML appears only in a security caveat.

- remove **URI** (uses): URIs are only the values stored in the attribute; the document does not define or change URI syntax or schemes. Second opinion: **agrees**. The document defines a directory attribute type and object class that stores URIs as values. It doesn't change URI syntax or schemes, so URI is only used as the value type. The notes on case sensitivity and encoding restate existing URL rules.

## RFC2082 (1997) RIP-2 MD5 Authentication

RIP, routing security → RIP, routing security, MD5

The document adds keyed-MD5 authentication to RIP-2 and defines the packet trailer, sequence numbers and key rollover. RIP and routing security stay. Under the algorithm-choice ruling, MD5 is added as about, because the memo makes Keyed MD5 the mandatory algorithm for RIP-2 (section 5).

- add **MD5** (secondary): The memo chooses Keyed MD5 as the mandatory algorithm for RIP-2, which is about that algorithm under the ruling on algorithm choice. Quote (2. Introduction): "Keyed MD5 is proposed as the standard authentication algorithm for RIP-2"

## RFC2095 (1997) IMAP/POP AUTHorize Extension for Simple Challenge/Response

SASL, IMAP, POP3, HMAC → SASL, IMAP, POP3, HMAC, MD5, authentication

The RFC defines CRAM-MD5, a challenge-response authentication mechanism for IMAP4 AUTHENTICATE and POP3 AUTH, and it chooses keyed-MD5 as the algorithm (Jay's ruling 1). So SASL, IMAP, POP3 and HMAC stay about, and MD5 and authentication are added. Base64 is only used, and email is implied by IMAP and POP3.

- add **MD5** (secondary): The document chooses MD5, in keyed form, as the digest algorithm and explains why, which counts as about under the algorithm ruling. Quote (2. Challenge-Response Authentication Mechanism (CRAM)): "Keyed MD5 is chosen for this application because of the greater security imparted to authentication of short messages."
- add **authentication** (secondary): The document specifies a challenge-response authentication protocol, which is squarely about authentication. Quote (Abstract): "This specification provides a simple challenge-response authentication protocol that is suitable for use with IMAP4."

## RFC2110 (1997) MIME E-mail Encapsulation of Aggregate Documents, such as HTML (MHTML)

MHTML, MIME, URI → MHTML, MIME

RFC 2110 is the MHTML specification: it defines Content-Location and Content-Base headers and rules for using multipart/related to bundle HTML with its linked objects in email. It is about MHTML and MIME. URI resolution rules are used in the headers but URIs themselves are not changed, so URI is uses. Rejected tags stay rejected, except that HTML and email are implied by MHTML.

- remove **URI** (uses): It resolves and matches URIs using existing RFC 1808/1738 rules and does not change URI syntax or semantics; the base-URI section only applies existing resolution to MIME parts. Second opinion: **agrees**. RFC 2110 defines the Content-Location and Content-Base MIME headers and applies existing RFC 1808/1738 URI resolution and cid: URLs to body parts. It doesn't change URI syntax, schemes or semantics, so it uses URI as designed. The MHTML and MIME tags cover its actual subject.

## RFC2116 (1997) X.500 Implementations Catalog-96

X.500, LDAP → X.500

RFC 2116 is a catalog of X.500 implementations, so under the ruling on catalogues only the subject of the whole document (X.500) is about. LDAP is a recurring theme and a keyword, but it is only a listed subject, so it is mentions. The rejected tags are all mentions or implied.

- remove **LDAP** (mentions): In a catalog, subjects it lists, even a recurring one like LDAP conformance, are mentions; only the document's overall subject is about. Second opinion: **agrees**. RFC 2116 is a catalog of X.500 implementations. Under the review's ruling, subjects a catalog lists, such as LDAP conformance or LDAP clients, are mentions. Only the catalog's own subject, X.500, is about.

## RFC2130 (1997) The Report of the IAB Character Set Workshop held 29 February - 1 March, 1996

character sets, UTF-8, language tags, MIME → character sets, UTF-8, language tags, MIME, workshop reports

The document is an IAB workshop report whose subject is character set handling: the CCS/CES/TES model, defaults, MIME tagging, language tagging and registration guidance. The workshop's own subject and core recommendations stay about, and the Appendix A protocol survey (email, DNS and others) is only mentions. The workshop reports genre tag fits the document as a whole.

- add **workshop reports** (secondary): The document as a whole is a report of an IAB-sponsored workshop, which is exactly what this tag covers. Quote (Abstract): "This report details the conclusions of an IAB-sponsored invitational workshop held 29 February - 1 March, 1996"

## RFC2151 (1997) A Primer On Internet and TCP/IP Tools and Utilities

user guides, traceroute, FTP, Telnet, WHOIS, Gopher, WAIS, Finger, web, ICMP, Netnews, mailing lists, DNS → user guides

RFC 2151 is an FYI user guide/tutorial surveying many tools (nslookup, ping, finger, traceroute, telnet, FTP, whois, archie, Gopher, WAIS, WWW, lists, Usenet). Under the ruling, subjects a user guide or catalogue lists are mentions; only user guides is about the document as a whole.

- remove **traceroute** (mentions): One tool among many in a user guide, so only a mention under the survey ruling. Second opinion: **agrees**. Under the survey/user-guide ruling, listed tools are mentions; traceroute is one section among many in a primer, not the document's subject.
- remove **FTP** (mentions): A listed tool in the user guide; its section does not make it the document's subject. Second opinion: **agrees**. The primer surveys FTP as one of many tools and only shows how to use it; the ruling treats listed subjects as mentions.
- remove **Telnet** (mentions): A listed tool in the user guide. Second opinion: **agrees**. Telnet is one surveyed tool with a usage session; nothing new is said about Telnet itself.
- remove **WHOIS** (mentions): A listed tool in the user guide. Second opinion: **agrees**. WHOIS/NICNAME is one surveyed lookup tool in the guide; under the user-guide ruling it is a mention.
- remove **Gopher** (mentions): A listed tool in the user guide. Second opinion: **agrees**. Gopher gets a section in a catalogue of tools, which the ruling treats as a mention even with its own section.
- remove **WAIS** (mentions): A short paragraph describing one listed tool. Second opinion: **agrees**. WAIS is a short descriptive paragraph about one listed tool; a mention.
- remove **Finger** (mentions): A listed tool in the user guide. Second opinion: **agrees**. Finger is one listed tool with a sample session; the guide only shows how to use it.
- remove **web** (mentions): The WWW is one surveyed section of the guide. Second opinion: **agrees**. The WWW is one surveyed section of the guide, not the document's subject, so a mention.
- remove **ICMP** (mentions): ICMP appears only as the mechanism behind ping in a guide section. Second opinion: **agrees**. ICMP appears only as the mechanism behind ping and traceroute; it is not the subject of the guide.
- remove **Netnews** (mentions): Usenet is one surveyed subsection. Second opinion: **agrees**. Usenet is one subsection of the discussion-list part of a survey guide; a mention.
- remove **mailing lists** (mentions): List servers are surveyed as one section of the guide. Second opinion: **agrees**. List servers (LISTSERV, Majordomo) are surveyed in one section of a user guide; the ruling makes them mentions.
- remove **DNS** (mentions): nslookup shows DNS queries only as an introduction; the guide says DNS is beyond its scope. Second opinion: **agrees**. nslookup only demonstrates DNS queries, and the text says DNS is beyond the scope of the guide; a mention.

## RFC2158 (1998) X.400 Image Body Parts

X.400, MIME → X.400

The document defines X.400 Extended Body Parts for JPEG and GIF and lists their equivalences with MIME types, so it is about X.400. MIME only supplies the existing image types and the content definition, which the document uses (its equivalence table is a mapping, not an analysis or extension of MIME), so MIME is uses.

- remove **MIME** (uses): MIME image types are referenced as the content definition and mapped to X.400 body parts without changing or analysing MIME. Second opinion: **agrees**. The document defines new X.400 extended body parts and lists their equivalence to existing MIME image/jpeg and image/gif types ("Conversion: None", content "as defined in [MIME]"). It adds nothing to MIME and learns nothing new about it, so MIME is used here, and X.400 is the subject.

## RFC2162 (1998) MaXIM-11 - Mapping between X.400 / Internet mail and  Mail-11 mail

X.400, message format → X.400

RFC 2162 specifies X.400/Mail-11 and RFC822/Mail-11 address and service-element mappings, so X.400 is its subject. The Mail-11/RFC822 header mapping is part of that interworking, and the document doesn't specify the Internet message format itself. It only maps to it, so message format is judged uses. MIME and SMTP are only mentioned, and bodypart mapping is delegated to MIXER.

- remove **message format** (uses): It maps Mail-11 elements to and from RFC822 headers and addresses, but it only uses RFC822 as a mapping target and doesn't define or extend the message format. Second opinion: **keep**. The document specifies a mapping between Mail-11 and RFC822 headers and addresses (chapters 2.4–2.6, 6, 7). It defines how Mail-11 elements like From, To, Cc, Date and Subject map to RFC822 headers, and it covers the address encodings, so it is about Internet message format and addressing. A reader on the message format page would want it, and it is more than simple use of RFC822.

## RFC2195 (1997) IMAP/POP AUTHorize Extension for Simple Challenge/Response

SASL, IMAP, POP3 → SASL, IMAP, POP3, HMAC, MD5, authentication

The document defines the CRAM-MD5 challenge-response mechanism for IMAP AUTHENTICATE and POP3 AUTH, so SASL, IMAP and POP3 stay. It chooses keyed-MD5 (HMAC-MD5) as the algorithm and justifies the choice, so under the cryptographic-algorithm ruling HMAC and MD5 are about. It is also about authentication of mail users.

- add **HMAC** (primary): The document chooses keyed-MD5 (HMAC) as the digest for CRAM, which the algorithm-choice ruling counts as about. Quote (2. Challenge-Response Authentication Mechanism (CRAM)): "Keyed MD5 is chosen for this application because of the greater security imparted to authentication of short messages."
- add **MD5** (secondary): It picks MD5 as the underlying digest and discusses its limited lifetime and replacement by SHA. Quote (4. Security Considerations): "the use of MD5 and keyed MD5 in authentication procedures probably has a limited effective lifetime"
- add **authentication** (secondary): The document is a challenge-response user authentication scheme, so a reader browsing authentication would expect it. Quote (Abstract): "This specification provides a simple challenge-response authentication protocol that is suitable for use with IMAP4."

## RFC2222 (1997) Simple Authentication and Security Layer (SASL)

SASL, GSS-API, Kerberos, OTP → SASL, GSS-API, Kerberos

RFC 2222 defines SASL itself: the profiling requirements, exchange model, security layer, registration procedure and initial mechanisms. The GSSAPI and Kerberos v4 mechanisms are defined here as SASL mechanisms, so GSS-API and Kerberos stay about. S/Key is the one mechanism defined here that only uses an algorithm another document chose, so OTP is uses.

- remove **OTP** (uses): The SKEY mechanism carries S/Key one-time passwords as RFC 1760 designed, so it is a use of OTP and not about it. Second opinion: **agrees**. The SKEY mechanism (section 7.3) only carries S/Key one-time passwords as RFC 1760 defines them. It adds nothing to OTP itself, so it is a use. SASL is the subject, and the OTP system is just one of its mechanisms.

## RFC2230 (1997) Key Exchange Delegation Record for the DNS

DNS, DNSSEC, IPsec → DNS

RFC 2230 defines the DNS KX resource record (type 36, syntax, RDATA, additional-section processing), so DNS is about. It requires signed records under Secure DNS, which is the DNSSEC dependency, but it does not extend DNSSEC. IPsec appears as the main example use of KX (section 2.1), so it is a use of IPsec, not a document about IPsec.

- remove **DNSSEC** (uses): KX records must be signed and validated per RFC 2065, but the document only relies on DNSSEC as designed and does not change or analyse it. Second opinion: **agrees**. The KX record is defined as a DNS RR and merely requires signing per RFC 2065 (Security Considerations); it neither extends nor analyses DNSSEC, so it only uses it as designed.
- remove **IPsec** (uses): IPsec is the example consumer of KX lookups to find key exchangers; the document does not change or profile IPsec. Second opinion: **keep**. Section 2.1 is a substantial walkthrough of IPsec SA setup in three scenarios (subnet-to-subnet, subnet-to-host, host-to-subnet), including identity domination and proxy identity rules. This is how IPsec key exchanger authorisation works in those settings, and it is the main motivating use. An IPsec reader would expect to find it. When in doubt, keep.

## RFC2280 (1998) Routing Policy Specification Language (RPSL)

RPSL, BGP → RPSL

RFC 2280 is the specification of RPSL itself. BGP is the protocol the policy language describes (BGP attributes, peerings), but the document does not change, profile or analyse BGP; it is a language that refers to it, so BGP is uses. The rejected tags are only mentioned or used as examples.

- remove **BGP** (uses): RPSL expresses policies over BGP attributes and peerings, but defines nothing in BGP itself; it models BGP in its dictionary. Second opinion: **keep**. RPSL's dictionary defines BGP4 as a protocol with its own peering options (asno, flap_damp) and rp-attributes for BGP path attributes (med, dpa, aspath, community), and aggregate-route handling targets BGP. This extends how BGP policy is expressed and registered, so BGP-policy readers would expect it. The text is not just running over BGP; the removal is not clearly justified, so keep.

## RFC2303 (1998) Minimal PSTN address format in Internet Mail

email, fax → email

The RFC defines an email address local-part encoding for PSTN gateways (pstn-email), so email is about. Fax is only one example service-selector in a service-generic spec, and the document is not about fax itself. PSTN interop is gateway-addressing context, but encoding PSTN addresses in email for PSTN gateways is arguably the document's subject. Weighing the 'when in doubt' rule, I keep it rejected.

- remove **fax** (mentions): FAX appears only as an example service-selector; the generic spec defers fax details to RFC 2304. Second opinion: **agrees**. RFC 2303 is a service-generic base spec for PSTN addresses in email. Fax appears only as one example service-selector (FAX=...) and as a reference to the companion RFC 2304, which holds the fax-specific definition. Fax is a mention, not the subject.

## RFC2354 (1998) Options for Repair of Streaming Media

FEC, RTP → FEC

The document is a survey of sender-involved loss repair techniques (retransmission, FEC, redundancy, interleaving) for RTP/UDP streams. FEC, the loss-recovery subject of the whole document, stays about. RTP is only the assumed framework, so it is uses, and the other subjects appear within the survey and are mentions.

- remove **RTP** (uses): RTP sequence numbers and timestamps are assumed as the framework; the document does not extend or analyse RTP itself. Second opinion: **agrees**. This is an informational survey of loss-repair techniques (retransmission, FEC, interleaving). It only assumes RTP's sequence numbers and timestamps as a framework, and it doesn't specify, extend or analyse RTP. Under the survey ruling, RTP is a mention or use, and the document as a whole is about FEC and loss repair.

## RFC2398 (1998) Some Testing Tools for TCP Implementors

TCP, benchmarking → TCP

RFC 2398 catalogues tools for testing TCP implementations (Section 1: "Available tools for testing TCP implementations are catalogued by this memo"). TCP is the subject of the catalogue as a whole, so it is about. The benchmarking tools it lists (netperf, ttcp, TReno) are catalogue entries, which are mentions under the ruling.

- remove **benchmarking** (mentions): Performance and benchmarking tools are some of the catalogued entries; in a catalogue, listed subjects are mentions. Second opinion: **agrees**. RFC 2398 is a catalogue of TCP testing tools (FYI 33); benchmarking tools such as netperf, ttcp and TReno are just some listed entries, and under the survey/catalogue ruling listed subjects are mentions. The document as a whole is about testing TCP, not benchmarking methodology.

## RFC2422 (1998) Toll Quality Voice - 32 kbit/s ADPCM MIME Sub-type Registration

media types, codecs, VPIM → media types, codecs

The document registers the audio/32KADPCM media type, so media types is about. It defines the G.726 payload bit packing for a codec, so codecs stays; VPIM is only referenced as the main user (section 3.2 defers to the VPIM spec), so it is a use. MIME, X.400, G.711, G.722 and Base64 are not what the document is about.

- remove **VPIM** (uses): Section 3.2 only says the type is a component of VPIM and refers to the VPIM specification for usage; it does not define or extend VPIM. Second opinion: **agrees**. The document registers audio/32KADPCM and only notes in Section 3.2 that the type is a component of VPIM (little-endian only, refer to the VPIM spec). It adds nothing to VPIM itself, so VPIM is used, not the subject. The only other VPIM link is that it obsoletes RFC 1911's sub-type registration.

## RFC2424 (1998) Content Duration MIME Header Definition

MIME, VPIM → MIME

The RFC defines a new MIME header field (Content-Duration), so MIME is about. VPIM appears only as a use case in a short section noting that VPIM messages must carry it; the document uses the header for VPIM rather than being about VPIM. Message format is implied by MIME; email is only the substrate.

- remove **VPIM** (mentions): Section 3 only notes that VPIM messages require this header; the document is a general MIME header definition, not about VPIM. Second opinion: **agrees**. The document defines a general Content-Duration MIME header for any timed media. Section 3 only notes that VPIM messages must carry it, which is a use of the header and not a change to VPIM. Section 3 is a short note and the document is not a VPIM extension.

## RFC2428 (1998) FTP Extensions for IPv6 and NATs

FTP, IPv6, NAT → FTP, NAT

The RFC extends FTP with EPRT/EPSV and new reply codes (522, 229), so FTP is about. IPv6 is only used as an address family in the extended commands, so it is uses; NAT is kept because Section 4 and `EPSV ALL` are designed around NAT behaviour, and the title names it.

- remove **IPv6** (uses): FTP carries IPv6 addresses in the ordinary format via address family numbers; nothing about IPv6 itself is changed or analysed. Second opinion: **keep**. The document exists to move FTP from 32-bit IPv4 addressing to IPv6 and multi-protocol use during the IPv4/IPv6 transition. The title names IPv6, and the text defines how IPv6 addresses and the address family number are carried. That is transition work for IPv6, not just ordinary use. I'm not confident enough that it is only a use to remove the tag.

## RFC2491 (1999) IPv6 over Non-Broadcast Multiple Access (NBMA) networks

ATM, NHRP, neighbor discovery, IPv6 → ATM, neighbor discovery, IPv6

RFC 2491 is the general architecture for IPv6 over NBMA networks: Logical Links, MARS-based multicast for ND, and NHRP between routers, with new ND behaviour (shortcut limit option, redirects). It extends IPv6 ND, so ND and IPv6 are about; ATM is only an example technology handled by companion RFC 2492 and ancestor of NHRP. NHRP is used as designed between routers (with translation rules), so it is judged uses.

- remove **NHRP** (uses): The document uses NHRP in NHS-to-NHS mode as designed to resolve shortcut addresses, adding only translation rules to ND, without changing NHRP itself. Second opinion: **keep**. Section 3.2.3 and its subsections specify how NHRP is used in router-to-router NHS mode, with NHRP/ND translation rules for fields (ar$hopcnt, Q/S/U flags, CIEs, holding time, MTU) and purge handling. Abstract says shortcuts are achieved through inter-router NHRP. This goes beyond plain use and profiles NHRP for IPv6/NBMA, so it is about NHRP.

## RFC2556 (1999) OSI connectionless transport services on top of UDP Applicability Statement for Historic Status

OSI, UDP → OSI

The document is an applicability statement that moves RFC 1240 (OSI transport over UDP) to Historic, so it is about that OSI-over-UDP technology. UDP is the substrate that RFC 1240 ran over and is named only in the congestion discussion. The document does not analyse UDP, so UDP is mentions. Congestion control is cited as a reason but not analysed.

- remove **UDP** (mentions): UDP is only the substrate RFC 1240 used; the document makes a brief general remark about UDP-based protocols and does not analyse or specify UDP. Second opinion: **keep**. The abstract and section 2 give a second ground for Historic status: UDP-based protocols risk congestion collapse because users invent their own reliability and congestion control. That is usage-guideline analysis of UDP, which the taxonomy's UDP tag covers, and a reader of UDP usage guidance would want this RFC. It is more than a passing mention or a use of UDP.

## RFC2590 (1999) Transmission of IPv6 Packets over Frame Relay Networks Specification

frame relay, neighbor discovery, SLAAC → frame relay, neighbor discovery

RFC 2590 is an IPv6-over-Frame-Relay specification, so frame relay is about. It defines the Frame Relay-specific ND/IND link-layer address option formats and a Frame Relay interface identifier. The SLAAC section only says how interface identifiers are formed for the existing autoconfiguration mechanism and uses DAD as specified in RFC 2462; it adds no change to SLAAC, so SLAAC is uses.

- remove **SLAAC** (uses): It defines a link-specific interface identifier for use with the standard stateless autoconfiguration and DAD without changing SLAAC itself. Second opinion: **agrees**. Section 4 only defines a Frame Relay-specific interface identifier and link-local address and applies standard RFC 2462 autoconfiguration and DAD unchanged. It adds no new learning about SLAAC itself, so SLAAC is used, not the subject.

## RFC2623 (1999) NFS Version 2 and Version 3 Security Issues and the NFS Protocol's Use of RPCSEC_GSS and Kerberos V5

NFS, GSS-API, Kerberos → NFS

The document specifies NFS v2/v3 security behaviour and NFS's use of RPCSEC_GSS with Kerberos V5, defining pseudo flavors krb5/krb5i/krb5p. NFS is the subject. Kerberos is only used as the mechanism, and GSS-API is used through RPCSEC_GSS, since the document states it does not specify GSS-API. DES is named only as the algorithm RFC 1964 defines, so under the rulings it is a mention rather than a choice made here. The RFC does narrow Kerberos V5 to DES MAC MD5 and 56-bit DES, so DES stays as uses at most.

- remove **GSS-API** (uses): NFS builds on GSS-API via RPCSEC_GSS and the document explicitly does not specify GSS-API or its mechanisms. Second opinion: **keep**. Section 3 specifies how NFS uses RPCSEC_GSS/GSS-API: server principal naming (GSS_C_NT_HOSTBASED_SERVICE), pseudo flavors mapped to <mechanism, QOP, service> triples, QOP locking, and a registration scheme for GSS-API mechanism OIDs and algorithms. It also analyses GSS-API QOP ambiguity (default QOP 0), so it is about GSS-API use, not just a user of it.
- remove **Kerberos** (uses): Kerberos V5 is used as a GSS-API mechanism through RPC; the document maps pseudo flavors onto it but doesn't change or analyse Kerberos itself. Second opinion: **keep**. Section 4 and its title cover the NFS protocol over Kerberos V5. It chooses the integrity and privacy algorithms (DES MAC MD5 required, 56-bit DES), analyses Kerberos V5 QOP issues in RFC 1964 implementations, and registers krb5/krb5i/krb5p. Under the algorithm-choice and real-analysis rulings this is about Kerberos.

## RFC2637 (1999) Point-to-Point Tunneling Protocol (PPTP)

PPP, GRE, VPN → PPP, GRE

RFC 2637 specifies PPTP, a PPP tunneling protocol, with its TCP control connection and an enhanced GRE header (Section 4.1) that adds an acknowledgment number and flow control, so PPP and GRE are about. VPN is only a motivating use case mentioned in the abstract and Section 1.1, so it is a mention. TCP is used as a substrate for the control connection. Tunneling is the ancestor of the carried GRE tag.

- remove **VPN** (mentions): VPNs are named as a motivating application, but the document specifies a PPP tunneling protocol, not provider-provisioned VPN architecture. Second opinion: **agrees**. The VPN tag means provider-provisioned VPNs (L3VPN/L2VPN over BGP/MPLS). PPTP is a PPP tunneling protocol, and its text only names VPNs as a motivating use in the abstract and in section 1.1. It has no VPN architecture and teaches nothing new about VPNs, so VPN is a mention.

## RFC2654 (1999) A Tagged Index Object for use in the Common Indexing Protocol

directory services, LDAP → directory services

The RFC defines the Tagged Index Object format for CIP, used among directory servers (LDAP, X.500, Whois++). It is about directory services as a topic. LDAP is only the data model and referral motivation, with LDIF and LDAP URLs used as given, so it is uses. The MIME, S/MIME and media type tags are uses or mentions.

- remove **LDAP** (uses): LDAP supplies the motivating referral use case, attributes, LDIF and URLs, but the document does not change or specify LDAP itself. Second opinion: **agrees**. The document defines a CIP index object format for any information server (LDAP, X.500, Whois++, CSO). LDAP supplies only the motivating referral case, attribute names, LDIF examples and LDAP URLs. It doesn't change or specify LDAP, so LDAP is used here, not the subject. The primary directory services tag still covers the RFC.

## RFC2686 (1999) The Multi-Class Extension to Multi-Link PPP

PPP, header compression → PPP

The RFC extends PPP Multilink with class bits and defines two new LCP options, so PPP is about. Prefix elision is a byte-prefix optimisation that the text says is "not a replacement for header compression", so header compression is only mentioned. The QoS, Intserv and RTP motivations are background.

- remove **header compression** (mentions): Prefix elision is a separate optimisation that the document explicitly says is not header compression, so it is only mentioned. Second opinion: **keep**. The document defines Prefix Elision, a new LCP option with its own section titled "Compressing common header bytes". It strips common protocol-ID prefix bytes per class on low-speed links, which is a header-overhead reduction technique. The text says it is not a replacement for header compression, but it does the same job in a complementary way. A reader of the header compression page would likely want it, so I'm keeping the tag given the doubt.

## RFC2689 (1999) Providing Integrated Services over Low-bitrate Links

CRTP, QoS, RSVP, PPP → CRTP, QoS, RSVP, PPP, Intserv

RFC 2689 is an architecture for integrated services (QoS) over low-bitrate links, combining real-time PPP encapsulation, RTP/UDP/IP header compression, and RSVP announcements. It proposes new RSVP objects and PPP negotiation elements, so RSVP and PPP stay about. Intserv is the framing, and its title names it, so it is added. IPHC is only a baseline.

- add **Intserv** (primary): The title and abstract make integrated services over low-bitrate links the subject, and the document defines how Intserv works there. Quote (Abstract): "This document describes an architecture for providing integrated services over low-bitrate links"

## RFC2695 (1999) Authentication Mechanisms for ONC RPC

ONC RPC, Kerberos, authentication → ONC RPC, authentication, DES

The RFC specifies two ONC RPC authentication flavors, AUTH_DH and AUTH_KERB4, with their XDR credential and verifier structures. That keeps ONC RPC and authentication as about. AUTH_KERB4 only builds on Kerberos v4 tickets as designed, so Kerberos is uses. The document chooses DES (CBC and ECB modes) for the timestamps and conversation keys, so under the algorithm-choice ruling DES is about.

- remove **Kerberos** (uses): AUTH_KERB4 consumes Kerberos v4 tickets and session keys as designed; the document says it does not describe Kerberos itself. Second opinion: **agrees**. AUTH_KERB4 only consumes Kerberos v4 tickets and session keys as designed to build an ONC RPC flavor. Section 3 says the RFC does not describe Kerberos names, protocols or ticket formats, and the added status codes belong to RPC's own auth_stat. The document does not extend or change Kerberos.
- add **DES** (secondary): The document picks DES (CBC for full credentials, ECB for nicknames and for the conversation key) as the cipher of the mechanism, which the algorithm-choice ruling counts as about. Quote (2.4.1 The Full Network Name Credential and Verifier (Client)): "These 128 bits of data are then encrypted in the DES CBC mode, using the conversation key for the session, and with an initialization vector of 0."
- note: uses_also: 'XDR' is not a tag

## RFC2708 (1999) Job Submission Protocol Mapping Recommendations for the Job Monitoring MIB

MIB, LPD, IPP → MIB

The document as a whole is a catalogue of recommended mappings from many job submission protocols into Job Monitoring MIB objects, so only the MIB is about. Under the catalogue ruling, the listed protocols (LPR/LPD, IPP, AppleTalk, SMB) are mentions even with their own sections.

- remove **LPD** (mentions): LPR/LPD is one of a dozen protocols in a catalogue of mappings; its section does not make the document about LPD. Second opinion: **agrees**. The document is a catalogue of mappings from a dozen job submission protocols into the Job Monitoring MIB. Under the catalogue ruling, LPR/LPD is one listed subject with its own section and is a mention. It adds nothing new to LPD.
- remove **IPP** (mentions): IPP is one of many listed protocols in the mapping catalogue, so its section is a mention under the catalogue ruling. Second opinion: **agrees**. IPP is one of many protocols in the mapping catalogue, and its section only maps IPP job attributes onto MIB objects. Under the catalogue ruling that is a mention. The document is about the Job MIB, not IPP.

## RFC2716 (1999) PPP EAP TLS Authentication Protocol

EAP, PPP, TLS → EAP, PPP

RFC 2716 specifies the EAP-TLS method (EAP type 13, packet formats, fragmentation, key derivation) for PPP. EAP and PPP stay about; TLS is carried inside EAP and used as designed, so it is uses. The rejected tags are mentions or uses.

- remove **TLS** (uses): Carries the unmodified TLS handshake in EAP and derives keys from the master secret, using TLS as designed rather than changing or analysing it. Second opinion: **agrees**. EAP-TLS carries the standard TLS handshake records unmodified inside EAP and derives keys from the TLS master secret with TLS's own PRF. It defines no TLS extension, option or change, so TLS is used as designed. The document is about EAP, and PPP stays as a tag.

## RFC2724 (1999) RTFM: New Attributes for Traffic Flow Measurement

performance measurement, QoS → performance measurement

The document extends the RTFM traffic meter with new flow attributes (distributions, short-term rates, turnaround times) for network performance measurement, so performance measurement is about. The QoS/IIS attributes are measured quantities of RSVP-reserved flows rather than a QoS architecture or signalling, so QoS is only mentioned. Diffserv, Intserv, RSVP, SNMP, MIB and RMON are named in passing or as things the meter observes.

- remove **QoS** (mentions): QoS parameters are only attributes the meter records for RSVP-reserved flows; the document does not define or change any QoS mechanism. Second opinion: **keep**. The abstract names Integrated Services QoS parameters as one of the document's extensions. It defines a set of QoS attributes (QoSService, QoSStyle, QoSTokenBucketRate and others) with attribute numbers 98-106, for metering RSVP-reserved flows. That is measuring QoS itself, not a passing mention, and I'm not confident enough to remove the tag.

## RFC2747 (2000) RSVP Cryptographic Authentication

RSVP, HMAC, key management → RSVP, HMAC, key management, authentication

The document extends RSVP with an INTEGRITY object, Challenge/Response messages and modified processing, and it chooses HMAC-MD5 as the mandatory algorithm and specifies key management. Its subject is also authentication of RSVP messages, so authentication is added. Kerberos, IPsec, NTP and Intserv are only used or mentioned.

- add **authentication** (secondary): The document's subject is hop-by-hop authentication and integrity of RSVP messages. Quote (Abstract): "provide hop-by-hop integrity and authentication of RSVP messages"

## RFC2768 (2000) Network Policy and Services: A Report of a Workshop on Middleware

policy management, QoS, AAA, directory services, service discovery, internet architecture, workshop reports → policy management, internet architecture, workshop reports

RFC 2768 is a workshop report defining and surveying middleware components. Under ruling 3, the surveyed components (QoS, AAA, directories, service discovery) are mentions; only the workshop report and its middleware-architecture framing are about. Policy is the one component that gets sustained, in-depth treatment, so it is kept.

- remove **QoS** (mentions): QoS is one surveyed component with its own section, which ruling 3 makes a mention in a workshop report. Second opinion: **agrees**. This is a workshop report, and QoS is one surveyed component with its own section (Section 11). Ruling 3 makes listed subjects mentions, and the workshop's own subject is middleware.
- remove **AAA** (mentions): AAA is one surveyed component with its own sections, so it is a mention in a workshop report. Second opinion: **agrees**. AAA is one of the middleware components the workshop surveyed (Sections 6 and 12). Under ruling 3 it is a mention, not the subject of the report as a whole.
- remove **directory services** (mentions): Directories are one surveyed component with a section, so they are a mention under the survey ruling. Second opinion: **agrees**. Directories are a surveyed component with a section (Section 8). The report doesn't specify or extend directory services, so ruling 3 makes this a mention.
- remove **service discovery** (mentions): Information discovery is one surveyed component, so it is a mention under the survey ruling. Second opinion: **agrees**. Networked information discovery is one surveyed component (Section 10). The report's subject is middleware, so discovery is a mention under ruling 3.

## RFC2791 (2000) Scalable Routing Design Principles

routing architecture, BGP, route reflection, route server, OSPF, IS-IS → routing architecture, BGP, route server, OSPF, IS-IS

The RFC analyses what limits routing scalability in large ISP networks and gives design principles. Its IGP and BGP scaling analysis (LSA flooding, SPF cost, I-BGP full mesh, flapping) teaches something about OSPF, IS-IS and BGP, so those stay about. Route servers are proposed in a new role in Appendix A, so that stays about. Route reflection is only named as an existing remedy, so it becomes mentions.

- remove **route reflection** (mentions): Route reflectors are named as an existing hierarchy mechanism, with no analysis of reflection itself. Second opinion: **agrees**. The document is about routing scalability design. Route reflectors and confederations are named in a few places (5.2, 6.1, Appendix A) as existing ways to avoid a full I-BGP mesh. The document gives a brief note on multi-level reflector hierarchies but no analysis of reflection itself, so this is a mention of a tool. BGP and route server stay as tags.

## RFC2792 (2000) DSA and RSA Key and Signature Encoding for the KeyNote Trust Management System

trust management, RSA → trust management, RSA, SHA, MD5

The document is a KeyNote companion spec defining RSA and DSA key and signature encodings, so trust management stays about. Under ruling 1, it chooses the RSA/DSA algorithms and the allowed hashes (MD5 or SHA1 for RSA, SHA1 only for DSA, "sig-rsa-sha1-base64"), so RSA stays about and MD5 and SHA become about. ASN.1 and Base64 are only used as encodings.

- add **SHA** (secondary): The document chooses SHA1 as the hash for DSA and RSA signatures and defines the algorithm identifiers, which is an algorithm choice. Quote (4.1 DSA Signature Computation and Encoding): ""sha1", for the SHA1 [SHA1-95] hash function is currently the only hash function that may be used with DSA"
- add **MD5** (secondary): The document chooses MD5 as an allowed hash for RSA signatures and reserves the sig-rsa-md5 identifiers. Quote (4.2 RSA Signature Computation and Encoding): ""md5" or "sha1", for the MD5 [Riv92] and SHA1 [SHA1-95] hash algorithms respectively, may be used with RSA"

## RFC2839 (2000) Internet Kermit Service

Telnet, FTP → Telnet

RFC 2839 describes the Internet Kermit Service, a Kermit file transfer service run over a Telnet connection, positioned as an FTP alternative. Telnet is used as a substrate with its options, so it is uses, not about. FTP is the nearest comparable service, but the document only compares against it, so it is mentions. The Kermit service is not in the taxonomy, so nothing else fits as about. Telnet is the strongest tag and will be kept as the fallback.

- remove **FTP** (mentions): FTP is only the comparison point and the model for anonymous login; the document neither specifies nor uses FTP. Second opinion: **agrees**. The document specifies a Kermit-over-Telnet service. FTP is only the comparison point and the model for anonymous login. It neither extends, profiles nor uses FTP, and the comparison teaches nothing new about FTP, so FTP is only mentioned.
- note: flag: every tag judged uses/mentions/wrong-meaning; Telnet kept so that a tag remains (R7)

## RFC2850 (2000) Charter of the Internet Architecture Board (IAB)

IETF process, RFC series, IANA, internet architecture → IETF process, internet architecture

RFC 2850 is the IAB charter: membership, selection, roles and organization. IETF process is about; internet architecture is kept as the architectural oversight role. RFC series and IANA appear only as oversight/appointment responsibilities and liaison seats, so they are mentions.

- remove **RFC series** (mentions): Only one responsibility (d) says the IAB approves the RFC Editor appointment; the series itself is not the subject. Second opinion: **keep**. Responsibility (d) is headed "RFC Series and IANA". It describes the RFC series and sets IAB approval of the RFC Editor appointment and its general policy. The revised text on the RFC Editor is also listed as a change from RFC 1601. That is oversight of the series itself, so it is more than a passing mention.
- remove **IANA** (mentions): IANA appears only as an appointment-approval duty and a liaison seat, not as a subject of the charter. Second opinion: **keep**. The same section is headed "RFC Series and IANA". It sets IAB approval of the IANA operator and IESG technical direction of IANA, and the document adds an IANA liaison seat. That is IANA stewardship, and the tag's scope includes stewardship. I'm keeping it because I have doubt.

## RFC2869 (2000) RADIUS Extensions

RADIUS, EAP → RADIUS, EAP, HMAC, MD5

RFC 2869 extends RADIUS with new attributes (interim accounting, ARAP, EAP-Message, Message-Authenticator), so RADIUS is about. The EAP section specifies how EAP is encapsulated in RADIUS and includes an EAP security analysis (section 7.2), so EAP is kept. HMAC-MD5 for Message-Authenticator is chosen by this document, so HMAC and MD5 become about under ruling 1. ARAP is mapped to RADIUS attributes, which is a use of AppleTalk's remote access, not about AppleTalk itself.

- add **HMAC** (secondary): The document chooses HMAC-MD5 as the Message-Authenticator algorithm and specifies exactly how it is computed, which is an algorithm choice for the protocol. Quote (5.14 Message-Authenticator): "Message-Authenticator = HMAC-MD5 (Type, Identifier, Length, Request Authenticator, Attributes)"
- add **MD5** (secondary): MD5 is the hash chosen for the Message-Authenticator's HMAC-MD5, so the algorithm choice makes it a subject. Quote (5.14 Message-Authenticator): "Message-Authenticator is an HMAC-MD5 [9] checksum of the entire Access-Request packet"

## RFC2880 (2000) Internet Fax T.30 Feature Mapping

fax, content negotiation → fax

The RFC maps T.30 capability bits to Internet fax feature set expressions; its subject is Internet fax capability identification, so fax is about. The media feature set framework (RFC 2533/2506) is used as the notation for the mappings, not itself analysed or changed, so content negotiation is uses. Email, MIME and media types are only background.

- remove **content negotiation** (uses): It uses the media feature set expression syntax of RFC 2533 as designed to describe capabilities, without extending or analysing the framework. Second opinion: **agrees**. The document maps T.30 capability bits into feature set expressions defined by RFC 2533 and the fax schema. It uses that syntax as designed (feature tags, &/| combinations, the matching algorithm) and doesn't extend or analyse the framework, so it is about fax capability mapping and only uses content negotiation.

## RFC2888 (2000) Secure Remote Access with L2TP

L2TP, IPsec, RADIUS → IPsec, RADIUS

The document proposes a combined LNS/IPsec security gateway (SRAS) and defines three new RADIUS attributes; it analyses L2TP's limits for secure remote access (section 6). RADIUS is extended with new attributes and IANA values (about). IPsec use is mandated at the SRAS (about). L2TP is the substrate and is only used, so it is uses.

- remove **L2TP** (uses): The document uses L2TP LAC/LNS tunnelling as designed and defines no L2TP change; its limitations section concerns the combined overhead and authentication, not new findings on L2TP. Second opinion: **keep**. The title and abstract make L2TP central: the document builds the SRAS on an L2TP LNS, discusses L2TP session monitoring translating to IPsec SA monitoring, and has a section on limitations of secure remote access using L2TP. The document is substantially about extending L2TP-based remote access, and a reader browsing L2TP would expect it; when in doubt, keep.
- note: flag: removes L2TP, the tagger's primary tag

## RFC2901 (2000) Guide to Administrative Procedures of the Internet Infrastructure

addressing, user guides, RPSL, domain registration, CIDR → addressing, user guides

RFC 2901 is FYI 37, a user guide to the administrative procedures for joining the Internet, so the subjects it walks through (RPSL/IRR, domain registration, CIDR) are mentions under the survey/user-guide ruling. Only the document as a whole (user guides) and the address-registration core (addressing) are about; the rejected tags stay rejected.

- remove **RPSL** (mentions): The IRR/RADB registration is one step in a user guide; RPSL is only named as the completed transition, so it is a listed subject. Second opinion: **agrees**. The guide covers registering maintainer, aut-num and route objects in the IRR/RADB. RPSL is named only in one sentence saying the transition is complete, so it is a listed step in a user guide and not a subject of the document.
- remove **domain registration** (mentions): ccTLD and IN-ADDR.ARPA registration are sections of a user guide covering many procedures, so they are listed subjects. Second opinion: **keep**. The abstract names domain name registration as one of the guide's three core procedures. It has its own ccTLD section (V) and IN-ADDR.ARPA section (VI) covering registry and IANA procedures and forms, which is the registry-procedure subject the tag describes. The tag is a topic, and in doubt I keep it.
- remove **CIDR** (mentions): CIDR is explained in a short section of the guide but is one listed topic, not the document's subject. Second opinion: **agrees**. CIDR gets one short explanatory section with a prefix table and a brief routing note. It is a listed subject in a user guide, and the guide as a whole is about administrative procedures, not about CIDR. Addressing already covers the allocation content.

## RFC2902 (2000) Overview of the 1998 IAB Routing Workshop

routing architecture, multicast, NAT, routing security, anycast, RPSL → routing architecture, workshop reports

RFC 2902 is an IAB workshop report. Under ruling 3, the subjects it lists (multicast, NAT, routing security, anycast, RPSL) are mentions. Only the workshop's own subject, routing architecture and scaling, is about. The rejected workshop reports tag describes the document as a whole, so it is added.

- remove **multicast** (mentions): Multicast is one listed topic section in a workshop report, so it is a mention. Second opinion: **agrees**. This is a workshop report, and under the ruling its listed topics are mentions. Multicast is one section among many. The workshop's own subject is routing scaling and architecture, not multicast.
- remove **NAT** (mentions): NAT is one listed topic section in a workshop report, so it is a mention. Second opinion: **agrees**. NAT is one listed topic section in a workshop report, so it is a mention under the ruling on surveys and workshop reports. The document as a whole is not about NAT.
- remove **routing security** (mentions): Routing security is one listed topic in a workshop report, and the Security Considerations say no summary was published. Second opinion: **agrees**. Routing security is one listed section in a workshop report. The Security Considerations say no summary of the security discussions was published. That makes it a mention.
- remove **anycast** (mentions): Anycast is a short listed topic in a workshop report, so it is a mention. Second opinion: **agrees**. Anycast is a brief subsection under 'Shorter Topics' in a workshop report. It is a mention under the ruling.
- remove **RPSL** (mentions): RPSL appears only as a concern to pass on to the RPS working group, so it is a mention. Second opinion: **agrees**. RPSL appears only as a concern to forward to the RPS working group. The report does not analyse it, so it is a mention.
- add **workshop reports** (primary): The document as a whole is an IAB workshop report, and the workshop reports tag applies to it directly. Quote (Abstract): "This document is an overview of a Routing workshop held by the Internet Architecture Board (IAB) during March 25-27, 1998."

## RFC2905 (2000) AAA Authorization Application Examples

AAA, Mobile IPv4, QoS, e-commerce → AAA, authorization

The memo is a set of application examples used to derive generic AAA authorization requirements, so AAA and authorization are the subjects. Mobile IPv4, QoS and e-commerce are example applications within a catalogue and are mentions under ruling 3.

- remove **Mobile IPv4** (mentions): Mobile-IP is one of several example applications in a catalogue; the section describes how it uses AAA rather than analysing Mobile IP itself. Second opinion: **agrees**. The Mobile-IP section is one of several example applications in an informational memo that explicitly says it is not authoritative for any of them. It describes how Mobile IP uses AAA and adds no new Mobile IP behaviour or analysis, so it is a mention under the catalogue ruling.
- remove **QoS** (mentions): The Bandwidth Broker section is one example in a catalogue of applications, not the document's subject. Second opinion: **agrees**. The Bandwidth Broker section is one example application among several, modelled on the AAA framework. The document as a whole is about AAA authorization requirements, so QoS is only touched, not the subject.
- remove **e-commerce** (mentions): The SET section is one example in a catalogue of applications, not the document's subject. Second opinion: **agrees**. The SET section is one example application in a catalogue, examined only to derive AAA authorization requirements. The memo explicitly says it is not proposing SET or defining e-commerce protocols, so e-commerce is a mention.
- add **authorization** (secondary): The document's subject is authorization requirements for applications and a generic authorization protocol. Quote (Abstract): "This memo describes several examples of applications requiring authorization."

## RFC2915 (2000) The Naming Authority Pointer (NAPTR) DNS Resource Record

DNS, ENUM, URN → DNS

RFC 2915 defines the NAPTR DNS RR itself (fields, flags, regex grammar, algorithm, wire format), so DNS is about. ENUM and URN appear only as application examples (Section 7); the document says it does not define applications, so they are uses/mentions.

- remove **ENUM** (uses): ENUM is one example application of NAPTR in Example 3; the document explicitly does not define applications. Second opinion: **agrees**. ENUM appears only as Example 3 of an application of NAPTR. The document says it does not define applications, and ENUM's own rules are left to another specification.
- remove **URN** (uses): URN resolver discovery is the original motivation and Example 1, but the document defines only the generic record, leaving applications to other documents. Second opinion: **keep**. The record was built by the URN WG for URN resolver discovery, and the document updates RFC 2168 on URI resolution. Its Service field is described as oriented toward URN resolvers, and the administrator advice covers regexps over canonical URNs. Readers on the URN page would be glad to find it, and I'm not confident enough to remove it.

## RFC2956 (2000) Overview of 1999 IAB Network Layer Workshop

workshop reports, NAT, IPv6 transition, renumbering, internet architecture, routing architecture, IPsec → workshop reports, internet architecture

The document is a workshop report on Internet network layer architecture. Under the ruling on workshop reports, only the workshop's own subject is about (workshop reports, internet architecture). NAT, IPv6 transition, renumbering, routing, IPsec, DNS and the other topics are items it reports on and recommends about, so they are mentions.

- remove **NAT** (mentions): NAT is one of the subjects the workshop reported on (sections 2.2, 2.8), and the ruling treats such subjects as mentions. Second opinion: **agrees**. The report covers NAT and RSIP in sections 2.2 and 2.8, but the workshop's own subject is the network layer. Under the ruling on workshop reports, NAT is a reported subject and so a mention.
- remove **IPv6 transition** (mentions): Transition is one reported topic, with recommendations in 3.3.2, but the workshop's own subject is the network layer. Second opinion: **agrees**. IPv6 deployment and transition are one reported topic (2.9, 2.10, 3.3). The document is a workshop report and does not itself specify or analyse a transition mechanism, so this is a mention.
- remove **renumbering** (mentions): Renumbering is a recurring theme in the report, and the ruling makes recurring themes mentions. Second opinion: **agrees**. Renumbering recurs through the report (2.5, 2.10, 3.3.1), but the ruling says recurring themes in a workshop report are mentions, not the report's subject.
- remove **routing architecture** (mentions): Routing scaling is one reported topic with a recommendation, not the workshop's subject as a whole. Second opinion: **agrees**. Routing scaling is one section (2.5) and one recommendation (3.6) among many in the report. The workshop's subject is not routing architecture, so this is a mention.
- remove **IPsec** (mentions): IPsec identifiers are one of the recommendation areas the workshop reports, not its subject. Second opinion: **agrees**. IPsec identifiers are one recommendation area (3.4). Under the ruling, a subject with its own section in a workshop report is still a mention, and the Security Considerations say security was not addressed as a topic.
- note: flag: removes NAT, the tagger's primary tag

## RFC2959 (2000) Real-Time Transport Protocol Management Information Base

MIB, RTP, RTCP → MIB, RTP

RFC 2959 defines the RTP-MIB SMIv2 module for managing RTP systems, so MIB is about, and the MIB is RTP's own management data model, so RTP is kept. RTCP is a source of data for the MIB (SR/RR/BYE counters) and the document does not extend or analyse RTCP, so it is uses. SNMP is implied by MIB.

- remove **RTCP** (uses): Objects are populated from RTCP reports and BYEs as RTCP was designed, with no change to or analysis of RTCP. Second opinion: **keep**. The RTP-MIB is a management/monitoring module for RTP systems, and RTCP is part of what it manages. It has objects for RTCP SR/RR counts and times, BYEs, RTT and jitter, and its monitors work from RTCP reports. An RTCP reader would want it, and the call is doubtful, so I keep the tag.

## RFC2985 (2000) PKCS #9: Selected Object Classes and Attribute Types Version 2.0

CMS, LDAP, PKI, ASN.1 → CMS, LDAP, PKI, X.500

The document defines PKCS #9 attribute types and two auxiliary object classes, with an LDAP schema in Appendix B and an ASN.1 module in Appendix A. It is about LDAP/X.500 directory schema and about attributes for CMS signed data. PKI is also about, since it defines PKCS #10, #12 and #15 attributes (challengePassword, extensionRequest). ASN.1 is only the notation used, so it is uses. S/MIME and X.509 are mentions.

- remove **ASN.1** (uses): ASN.1 is the notation in which the definitions are written. The document does not define or extend ASN.1. Second opinion: **agrees**. The document defines LDAP/X.500 object classes and attributes, and ASN.1 is only the notation and module they are written in. It adds nothing to ASN.1 itself, so the use is ordinary.
- add **X.500** (secondary): The object classes and attributes are designed for X.500 directories as well as LDAP. They use ISO 9594 types and matching rules, so the document is about the X.500 schema. Quote (4.1 The pkcsEntity auxiliary object class): "designed for use within directory services based on the LDAP protocol [22] and the X.500 family of protocols"

## RFC2995 (2000) Pre-Spirits Implementations of PSTN-initiated Services

SPIRITS, PINT, SIP → SPIRITS

RFC 2995 is a survey of four existing SPIRITS-like implementations (mainly Internet Call Waiting), written to inform the SPIRITS working group. Under the survey ruling only SPIRITS, the subject of the whole document, is about. PINT and SIP are surveyed subjects, so they are mentions even where one has its own section.

- remove **PINT** (mentions): PINT is one surveyed implementation's protocol (Korea Telecom section) in a survey document, so it is a mention under the survey ruling. Second opinion: **agrees**. The document is a survey of implementations. PINT is the protocol used in one of the four (Korea Telecom), with its own section, and the survey ruling makes such listed subjects mentions. The document does not extend or analyse PINT.
- remove **SIP** (mentions): SIP is the base protocol in several surveyed implementations, which is a recurring theme in a survey and so a mention. Second opinion: **agrees**. This is a survey of pre-SPIRITS implementations. SIP is the base protocol in several of them, a recurring theme, and under the survey ruling that is a mention. The document only uses SIP as designed and does not extend or analyse it.

## RFC3002 (2000) Overview of 2000 IAB Wireless Internetworking Workshop

cellular, IP mobility, IPv6, TCP, header compression, QoS, internet architecture, workshop reports → workshop reports

RFC 3002 is an IAB workshop report on wireless internetworking. Under the ruling on surveys and workshop reports, the technologies it discusses (cellular, mobility, IPv6, TCP, header compression, QoS, BGP and others) are mentions, even where they have their own sections. Only workshop reports is about the document as a whole.

- remove **cellular** (mentions): Cellular systems are one of several wireless topics reported on (alongside WLAN, Bluetooth and near-space), not the subject of the workshop as a whole. Second opinion: **keep**. The workshop's own subject is IP over wireless, and cellular systems (3GPP, 3G.IP, GPRS, IS-95, the carrier walled-garden model) are the core of it. No generic wireless tag exists, so cellular is the closest fit for the workshop as a whole. When in doubt, keep.
- remove **IP mobility** (mentions): Mobility and roaming are a discussion theme and recommendation section in a workshop report, so they are mentions. Second opinion: **agrees**. Under the workshop-report ruling, mobility and roaming (sections 3.2, 4.4) are one listed discussion theme, so they are a mention. The report specifies and analyses nothing new about Mobile IP itself.
- remove **IPv6** (mentions): IPv6 adoption is one recurring theme in the report, which is mentioned rather than its subject. Second opinion: **agrees**. IPv6 adoption (sections 3.10, 4.3, 4.14) is one theme among many in the report. A subject listed in a workshop report is a mention.
- remove **TCP** (mentions): TCP over wireless is one discussion topic in the report, so it is a mention. Second opinion: **agrees**. TCP over wireless (sections 3.4, 4.5) is one discussion area of the workshop. Under the ruling, listed subjects are mentions, and the report defines no TCP change.
- remove **header compression** (mentions): Header compression gets a section in the report but is only one listed topic. Second opinion: **agrees**. Section 3.7 is one section on a listed topic, and the report only relays the ROHC work. This is a mention.
- remove **QoS** (mentions): QoS is one listed discussion topic in the workshop report. Second opinion: **agrees**. Sections 3.6 and 4.7 cover QoS as one discussion topic among many in the report. This is a mention.
- remove **internet architecture** (mentions): End-to-end and walled-garden concerns recur across the report, but they are themes within it, not its subject. Second opinion: **agrees**. End-to-end, proxy and walled-garden concerns run through the report as themes. The document as a whole is about wireless internetworking, not Internet architectural principles.
- note: flag: removes cellular, the tagger's primary tag

## RFC3006 (2000) Integrated Services in the Presence of Compressible Flows

Intserv, RSVP, header compression → Intserv

RFC 3006 extends the Intserv sender TSpec with a Compression_Hint parameter, so it is about Intserv itself. The hint is carried in the RSVP SENDER_TSPEC and uses RSVP's rules as designed, and it only names header compression schemes defined in other RFCs, so RSVP and header compression are uses.

- remove **RSVP** (uses): The hint rides in the RSVP SENDER_TSPEC object, and the document applies RSVP's TSpec combination, policing and PathErr rules without changing RSVP. Second opinion: **agrees**. The document extends the intserv TSpec, which it argues is opaque to RSVP and deliberately avoids changing RSVP message processing. RSVP is only the carrier, with its existing TSpec, policing and PathErr rules applied as designed.
- remove **header compression** (uses): It names existing header compression schemes (RFC 1144, 2507, 2508) as hint values and does not define or change them. Second opinion: **agrees**. The document does not define or change any header compression scheme. It names RFC 1144, 2507 and 2508 as hint values and scales admission control for them. The subject is intserv resource accounting, and header compression is only what the hint refers to.

## RFC3016 (2000) RTP Payload Format for MPEG-4 Audio/Visual Streams

RTP payload format, media types, SDP, codecs → RTP payload format, codecs

The RFC defines RTP payload formats for MPEG-4 Audio/Visual (header field use, fragmentation), which makes RTP payload format and the codecs tag about. Media types is only the registration that such a payload format ordinarily requires. SDP is used as designed to describe the streams, so both are uses.

- remove **media types** (uses): The video/MP4V-ES and audio/MP4A-LATM registrations are the ordinary registrations required by a payload format, not a subject in themselves. Second opinion: **agrees**. The video/MP4V-ES and audio/MP4A-LATM registrations are the ordinary registrations a payload format requires; the document does not define or change media-type registry rules, so it is a use.
- remove **SDP** (uses): It maps the media types onto SDP m=, a=rtpmap and a=fmtp lines as SDP was designed to be used, without extending SDP. Second opinion: **agrees**. Section 5.2/5.4 only map the media type parameters onto m=, a=rtpmap and a=fmtp lines as SDP is ordinarily used. It does not extend SDP or analyse it.

## RFC3027 (2001) Protocol Complications with the IP Network Address Translator

NAT, IPsec, Kerberos → NAT

RFC 3027 is a catalogue of protocols and applications that break with a NAT enroute, as its abstract says: "identify the protocols and applications that break with NAT enroute". Only NAT is the subject of the whole document. Under the survey/catalogue ruling, IPsec and Kerberos are mentions despite their own sections, and the rejected protocols stay mentions.

- remove **IPsec** (mentions): One entry in a catalogue of broken protocols; under the survey ruling it is a mention even with its own section. Second opinion: **agrees**. The RFC is a catalogue of protocols that break under NAT (its own words: 'list applications... by no means comprehensive'). Under the survey/catalogue ruling, IPsec/IKE is a listed entry, so it is a mention even with its own section 3.1.
- remove **Kerberos** (mentions): Kerberos 4 and 5 are catalogue entries; under the survey ruling they are mentions. Second opinion: **agrees**. Kerberos 4 and 5 are two entries in the same catalogue of NAT-broken protocols (sections 3.2 and 3.3). The survey ruling makes listed subjects mentions, and the document as a whole is about NAT.

## RFC3075 (2001) XML-Signature Syntax and Processing

XML signatures, XML → XML signatures, SHA, RSA, HMAC

The document specifies the XML Signature format and processing (Signature, SignedInfo, Reference, KeyInfo) and, in section 6, chooses the digest, MAC and signature algorithms it requires or recommends. Under the algorithm-choice ruling SHA, RSA and HMAC are about. XML is only the notation the structures are expressed in, so it is uses.

- remove **XML** (uses): Defines structures in XML/schema/DTD and uses canonicalization, XPath and XSLT; this is use of XML rather than a specification of XML itself. Second opinion: **agrees**. RFC 3075 defines a signature syntax expressed in XML/schema/DTD and uses Canonical XML, XPath and XSLT as designed. Section 7 on canonicalization and DOM/SAX constraints serves signature verification and does not change XML, so the document is about XML signatures, not XML itself.
- add **SHA** (secondary): Section 6 chooses SHA-1 as the REQUIRED digest algorithm and specifies its identifier and encoding. Quote (6.2.1 SHA-1): "The SHA-1 algorithm [SHA-1] takes no explicit parameters."
- add **RSA** (secondary): The document specifies RSA/PKCS1 signature use and the RSAKeyValue encoding as a RECOMMENDED algorithm. Quote (6.4.2 PKCS1): "RSASSA-PKCS1-v1_5 algorithm described in RFC 2437"
- add **HMAC** (secondary): The document chooses HMAC-SHA1 as the REQUIRED MAC and defines its parameters and output encoding. Quote (6.3.1 HMAC): "The HMAC algorithm (RFC2104 [HMAC]) takes the truncation length in bits as a parameter"

## RFC3102 (2001) Realm Specific IP: Framework

NAT, tunneling, IPsec → NAT, IPsec

RFC 3102 is the framework for RSIP, a NAT alternative, so NAT is about. Tunnelling is how RSIP is built, which is ordinary use. The IPsec section (5.1) is a short overview of how SPI and IKE cookies work as demultiplexing fields, but it does show where IPsec works and what it needs, so IPsec stays. Diffserv, RSVP, multicast, Mobile IP, DNS and IPv6 transition are overview-level interaction sections in a framework and are not analyses.

- remove **tunneling** (uses): RSIP hosts tunnel packets to the gateway in the ordinary way; the document does not change or analyse tunnelling itself. Second opinion: **keep**. Tunnelling is the core of the RSIP architecture: hosts and gateways MUST support tunnel endpoints, and §5.3 analyses DSCP handling at tunnel ingress/egress and RSVP over Type 1/2/3 tunnels. That goes beyond ordinary use, and readers of the tunneling page would want this document.

## RFC3104 (2001) RSIP Support for End-to-end IPsec

NAT, IPsec, IKE → IPsec, IKE

The RFC extends the RSIP protocol (new messages, SPI parameter, errors) so end-to-end IPsec and IKE work through an RSIP gateway. IPsec and IKE are kept as about because the document defines how they must be handled (IKE cookie demultiplexing, SPI allocation). NAT is not the subject, since RSIP is an alternative to NAT and the document does not change NAT.

- remove **NAT** (mentions): RSIP is an alternative to NAT; the document extends RSIP and only mentions NAT/NAPT as context, with no NAT specification or analysis. Second opinion: **keep**. RSIP is an alternative to NAT for sharing one address, and the document handles end-to-end IPsec through a shared-address gateway (SPI and cookie demultiplexing, an NAPT gateway scenario, comparison with NAT in Security Considerations). No RSIP tag exists, so NAT readers are the natural audience. This is the tagger's primary tag.
- note: flag: removes NAT, the tagger's primary tag

## RFC3105 (2001) Finding an RSIP Server with SLP

SLP, NAT → SLP

The document defines an SLP service type template (service:rsip) and guidance for using SLP scopes and load balancing to find RSIP servers, so SLP is the subject. RSIP is the thing being discovered and has no tag in the taxonomy. NAT is only the broader area RSIP belongs to, and the document does not change or analyse NAT, so it is a mention.

- remove **NAT** (mentions): RSIP is a NAT alternative, but the document only covers server discovery and says nothing about NAT behaviour or deployment. Second opinion: **agrees**. The document is an SLP service template and guidance for discovering RSIP servers (scopes, load balancing). It never discusses NAT behaviour, requirements or deployment, and the word NAT doesn't appear. SLP is the subject, and RSIP is only the service being advertised.

## RFC3110 (2001) RSA/SHA-1 SIGs and RSA KEYs in the Domain Name System (DNS)

DNSSEC, RSA → DNSSEC, RSA, SHA, MD5

RFC 3110 defines an RSA/SHA-1 DNSSEC signature algorithm and RSA KEY format, replacing RSA/MD5. Under the algorithm-choice ruling, choosing SHA-1 for DNS signatures and moving from MD5 to SHA-1 make SHA and MD5 about; the document specifies the move ("The use of the previously specified weaker mechanism is deprecated"). DNS is implied by DNSSEC, and EDNS is only cited.

- add **SHA** (primary): The document chooses SHA-1 as the hash for DNS SIG RRs, moving from MD5, which the algorithm-choice ruling counts as about the algorithm. Quote (1. Introduction): "This document describes how to produce RSA/SHA1 SIG RRs in Section 3"
- add **MD5** (secondary): The document moves DNS signatures from MD5 to SHA-1 and deprecates RSA/MD5, so the algorithm choice makes MD5 a subject. Quote (1. Introduction): "The generation of RSA/MD5 SIG RRs as described in RFC 2537 is NOT RECOMMENDED."

## RFC3125 (2001) Electronic Signature Policies

CMS, X.509 → CMS

RFC 3125 defines signature policies for CMS-based electronic signatures and their ASN.1 policy structure. CMS is about because the signer and verifier rules specify CMS attributes. X.509 is only used for path validation, so it is uses. OCSP and ASN.1 are used as designed. Algorithm constraints (section 3.10) only carry OIDs and minimum key lengths, so no algorithm is chosen.

- remove **X.509** (uses): Trust points, name constraints and path length follow the RFC 2459 path validation procedure, and the document adds nothing to X.509 itself. Second opinion: **agrees**. The document defines signature policies in ASN.1 over CMS signatures. Its trust points, name constraints, path length and CRL/OCSP rules only parameterise RFC 2459 path validation, and it adds no X.509 extensions or profile. It imports X.509 types and uses X.509 as designed, so the tag is uses.

## RFC3168 (2001) The Addition of Explicit Congestion Notification (ECN) to IP

ECN, TCP, IPsec, tunneling, AQM → ECN, TCP, IPsec, tunneling

RFC 3168 defines ECN itself and updates TCP (ECE/CWR flags, negotiation), IPsec tunnel processing (SAD field, SA attribute) and IP tunnel ECN handling, so those tags stay about. It is not a spec for AQM, and it states that "this document does not attempt to specify a particular mechanism for active queue management", so AQM is only used as context. Several rejected tags are mentions or implied.

- remove **AQM** (mentions): AQM is the motivating context, but the document explicitly declines to specify any AQM mechanism, and it only says when a router may mark instead of drop. Second opinion: **keep**. The document has a dedicated Section 4 on AQM and defines how an AQM router uses CE marking instead of dropping. It sets rules on when marking is allowed (mark only when it would otherwise drop, drop under heavy congestion), so it changes how AQM behaves. It declines to specify an AQM mechanism, but it is still about AQM and ECN together, and a reader on the AQM page would expect it.

## RFC3175 (2001) Aggregation of RSVP for IPv4 and IPv6 Reservations

RSVP, Diffserv → RSVP

The document extends RSVP with aggregation procedures, new protocol number, error code and session objects, so RSVP is about. Diffserv is used as the classification mechanism for aggregates, as designed, so it is uses; Intserv and router alert are used in the ordinary way too.

- remove **Diffserv** (uses): Uses DSCPs and PHBs to classify aggregate traffic as designed; does not change or analyse Diffserv. Second opinion: **keep**. The document defines how aggregate RSVP reservations are keyed by DSCP (the SESSION object carries the DSCP), and it discusses PHB service mapping, shared capacity with provisioned Diffserv, and Diffserv-aware routing. That is a real interworking specification for Diffserv clouds, so Diffserv readers would expect it. When in doubt, keep.

## RFC3191 (2001) Minimal GSTN address format in Internet Mail

email, fax → email

RFC 3191 defines an email address encoding for GSTN numbers and an IANA registration mechanism for service selectors, so email is about. Fax is only one example service-selector (the fax-specific format is in RFC 3192), so it is a mention. SMS appears only as an example, and SMTP, message format and ABNF are used or merely refined.

- remove **fax** (mentions): FAX is only one example service-selector; the fax-specific format is defined in a separate RFC (3192). Second opinion: **keep**. This is the generic base specification for email-to-GSTN gateway addressing that RFC 3192 (minimal FAX address) builds on. It was produced in the fax working group and its examples include FAX with a T33S qualifier. A reader browsing fax would likely want it, and the case for removal is not clear, so I'm keeping the tag.

## RFC3234 (2002) Middleboxes: Taxonomy and Issues

internet architecture, NAT, firewall → internet architecture

RFC 3234 is a taxonomy/catalogue of middleboxes with architectural conclusions (end-to-end principle), so internet architecture is the subject. Under the ruling on surveys and catalogues, the listed middlebox types (NAT, firewalls, SOCKS, caches, tunnels, OPES) are mentions, even though NAT and firewalls get their own entries.

- remove **NAT** (mentions): NAT is one catalogue entry among 22 in a taxonomy, so it is a mention under the survey/catalogue ruling. Second opinion: **agrees**. RFC 3234 is a catalogue of 22 middlebox types, and NAT is the first entry. Under the catalogue ruling, listed subjects are mentions even when they are a recurring theme. The document as a whole is about middleboxes, and it adds nothing new about NAT itself.
- remove **firewall** (mentions): Firewalls are two catalogue entries among 22 middlebox types, so they are mentions under the catalogue ruling. Second opinion: **agrees**. IP firewalls, application firewalls and SOCKS are separate entries in the middlebox catalogue. The document defers to RFC 2979 for firewall analysis. Under the catalogue ruling they are mentions, since the document as a whole is about middleboxes.

## RFC3266 (2002) Support for IPv6 in Session Description Protocol (SDP)

SDP, IPv6 → SDP

The document updates SDP's own syntax (ABNF for IP6 address type, IANA addrtype update), so SDP is about. IPv6 is only used as the address family SDP carries; it defines nothing new about IPv6, apart from a brief implementor note, so IPv6 is uses.

- remove **IPv6** (uses): It expresses IPv6 addresses in SDP fields using the existing IPv6 text syntax, without changing or analysing IPv6 itself. Second opinion: **agrees**. The document extends SDP's ABNF so IPv6 addresses can appear in the o= and c= fields, using the address text syntax from RFC 2373 and RFC 2732 as designed. It doesn't change or analyse IPv6. The IPv4-mapped address note is a one-line implementor warning, not new learning about IPv6.

## RFC3272 (2002) Overview and Principles of Internet Traffic Engineering

traffic engineering, MPLS, BGP, Diffserv → traffic engineering

RFC 3272 is an overview and principles document about Internet traffic engineering as a whole. It surveys MPLS, BGP and Diffserv as TE tools (Sections 4.5, 6.5-6.6, 7, 8) but does not define or extend them. Under the survey/overview ruling, MPLS, BGP and Diffserv are mentions, and traffic engineering is the only subject the document is about.

- remove **MPLS** (mentions): MPLS TE is a focus within a general TE overview and survey, but the document neither specifies nor extends MPLS; it is treated as one TE tool. Second opinion: **keep**. The scope section says the document "focuses more on traffic engineering with MPLS". It has a dedicated survivability section (6.5.1, link/node/path/segment protection and m:n options), and constraint-based routing is tied to explicit LSPs. Readers of the MPLS page would expect this RFC.
- remove **BGP** (mentions): BGP attributes are described as an inter-domain TE tool in an overview; the document does not change or specify BGP. Second opinion: **keep**. Section 7 and much of Section 8 analyse inter-domain TE with BGP. They cover which attributes (MED, local-pref, communities) work, what is ineffective for controlling inbound traffic, and BGP's lack of topology propagation. That is a real analysis of how BGP behaves for TE, so it is more than a mention.
- remove **Diffserv** (mentions): Diffserv-aware TE is one recommendation section within a broad overview; Diffserv itself is only surveyed. Second opinion: **agrees**. Diffserv appears as one recommendations subsection (6.6), a survey paragraph in 4.5.3, and scattered references. The document does not define, extend or analyse Diffserv itself. It defers the detailed Diffserv-aware TE requirements to other documents, so Diffserv is a mention.

## RFC3287 (2002) Remote Monitoring MIB Extensions for Differentiated Services

MIB, RMON, Diffserv → MIB, RMON

RFC 3287 defines the DSMON MIB, a MIB module extending RMON-2 and HC-RMON to count traffic per DSCP. It is about MIB and RMON. Diffserv is only the thing being monitored, so it is a mention. The document does not analyse Diffserv or learn anything new about it.

- remove **Diffserv** (mentions): DSCP values are what the probe counts. The document says Diffserv is not specified here and that it is a product of RMONMIB, not DIFFSERV, and it adds nothing new about Diffserv. Second opinion: **agrees**. DSMON is an RMON-2 extension that counts packets per DSCP. It says it is an RMONMIB product, not DIFFSERV, and it only observes DSCP values. It doesn't change, extend or analyse Diffserv, so Diffserv is mentioned or used, not the subject.

## RFC3290 (2002) An Informal Management Model for Diffserv Routers

Diffserv, policy management, AQM → Diffserv, policy management

RFC 3290 defines an abstract management model of Diffserv routers (classifiers, meters, actions, queues, droppers, schedulers, TCBs), so Diffserv is about and policy management is kept as a configuration/management model. The dropper section only describes algorithmic droppers as model elements and gives RED parameters as examples; it is not about AQM itself.

- remove **AQM** (mentions): Algorithmic droppers are modelled as generic elements with RED/RIO named as example disciplines; the document does not specify or analyse AQM. Second opinion: **agrees**. Algorithmic droppers are one generic element in a router management model; RED, RIO and drop-on-threshold appear only as example disciplines with sample parameters. The document neither specifies nor analyses AQM, so it is a mention.

## RFC3370 (2002) Cryptographic Message Syntax (CMS) Algorithms

CMS, RSA, DES, HMAC, PBKDF2 → CMS, RSA, DES, HMAC, PBKDF2, SHA, MD5

RFC 3370 specifies which cryptographic algorithms CMS uses and how, including identifiers and parameters. Under the ruling that algorithm choice is about the algorithm, the carried algorithm tags stay and the digests SHA-1 and MD5 (Section 2) are added.

- add **SHA** (secondary): SHA-1 is the primary digest chosen for CMS (also used with DSA, RSA and HMAC), and the document specifies its identifier and parameter encoding. Quote (2 Message Digest Algorithms): "This section specifies the conventions employed by CMS implementations that support SHA-1 or MD5."
- add **MD5** (secondary): MD5 is a chosen digest algorithm with its own subsection specifying its identifier and parameter rules for CMS. Quote (2.2 MD5): "The MD5 digest algorithm is defined in RFC 1321 [MD5]."

## RFC3398 (2002) Integrated Services Digital Network (ISDN) User Part (ISUP) to Session Initiation Protocol (SIP) Mapping

SIP-T, SIP, tel URI → SIP-T

RFC 3398 is the ISUP-to-SIP mapping specification, so SIP-T (ISUP/SIP interworking) is about, and PSTN interop is its ancestor. SIP is only used as the target of the mapping, and the tel URI section only constructs URIs from ISUP numbers using existing tel parameters (RFC 2806 and the number-portability draft), so both are uses.

- remove **SIP** (uses): It maps ISUP onto ordinary SIP messages and headers (INVITE, CANCEL, BYE, INFO, status codes) without changing or extending SIP itself. Second opinion: **keep**. The document is an interworking spec between SIP and ISUP; SIP is one of the two protocols mapped, with detailed SIP-side procedures (status codes, INFO, CANCEL, early media, hold). Readers browsing SIP would expect this PSTN interworking RFC, and the tagger's secondary tag is reasonable. When in doubt, keep.
- remove **tel URI** (uses): Section 12 builds tel URLs from ISUP number formats using the existing tel URL and its npdi/rn/cic parameters, which are defined elsewhere, so tel URI is used as designed. Second opinion: **keep**. Section 12 is a full section on constructing tel URLs from ISUP number formats and back, including npdi, rn and cic parameters, with its own treatment of E.164 and NoA/NPI conversion. This is a substantial mapping of tel URI content, so readers of the tel URI page would want it. When in doubt, keep.

## RFC3404 (2002) Dynamic Delegation Discovery System (DDDS) Part Four: The Uniform Resource Identifiers (URI)

URI, URN, DNS → URI, URN

RFC 3404 specifies the URI/URN Resolution DDDS Application: its rewrite rules, flags, service fields and use of uri.arpa./urn.arpa. So URI and URN are about. The DNS is only the database in which NAPTR/SRV records are looked up, which is use as designed, so DNS is uses.

- remove **DNS** (uses): NAPTR and SRV records in DNS are used as the DDDS database in the ordinary way; the DNS itself is not changed or analysed. Second opinion: **agrees**. The document defines a DDDS application for URI/URN resolution. It uses NAPTR and SRV records in DNS as the DDDS database in the ordinary way, with the uri.arpa. and urn.arpa. zones. It doesn't change, extend or analyse DNS, and RFC 3403 owns the DNS database. The Services and Flags registries it mentions belong to this application, not to DNS.

## RFC3405 (2002) Dynamic Delegation Discovery System (DDDS) Part Five: URI.ARPA Assignment Procedures

URI, URN, DNS → URI, URN, IANA

RFC 3405 sets the policies and procedures for registering NAPTR hints in the URI.ARPA and URN.ARPA zones. It is about URI scheme and URN namespace registration (Sections 3, 6, 8), so URI and URN stay. The DNS tag is carried on the strength of the TTL and zone-delegation requirements (Section 4), but those are ordinary DNS use. DNS is judged uses, and IANA is added as about because IANA runs the zones and the registration process (Sections 5 and 9).

- remove **DNS** (uses): It stores NAPTR records in DNS zones with long TTLs and delegation as DNS is designed to be used, without changing or analysing DNS. Second opinion: **keep**. The document sets operating rules for the URI.ARPA and URN.ARPA DNS zones. It requires very long TTLs, delegation of unstable rules to other zones, and IANA zone management, and its security section covers attacks on these zones. This is about operating those DNS zones, not just storing records in DNS.
- add **IANA** (primary): The document sets up an IANA-run registration procedure and zone creation, and names IANA as the registration authority, so it is registry procedure at its core. Quote (5. Submission Procedure): "The registration authority is the Internet Assigned Numbers Authority (IANA)."

## RFC3414 (2002) User-based Security Model (USM) for version 3 of the Simple Network Management Protocol (SNMPv3)

SNMP, MIB, HMAC, DES → SNMP, MIB, HMAC, DES, MD5, SHA

RFC 3414 specifies USM for SNMPv3, including its MIB and the choice of HMAC-MD5-96, HMAC-SHA-96 and CBC-DES as the authentication and privacy protocols (Sections 6-8). Under the algorithm-choice ruling, MD5 and SHA are about, because the document chooses and applies them for authentication and key localization. ASN.1, authentication, key management and time synchronization are not about it.

- add **MD5** (secondary): The document chooses MD5 as the hash for HMAC-MD5-96 and for password-to-key and KeyChange, which is algorithm choice for the protocol. Quote (6. HMAC-MD5-96 Authentication Protocol): "It uses MD5 hash-function which is described in [RFC1321], in HMAC mode described in [RFC2104], truncating the output to 96 bits."
- add **SHA** (secondary): The document chooses SHA-1 as the hash for HMAC-SHA-96 and for key localization, which is algorithm choice for the protocol. Quote (7. HMAC-SHA-96 Authentication Protocol): "This protocol uses the SHA hash-function which is described in [SHA-NIST], in HMAC mode described in [RFC2104], truncating the output to 96 bits."

## RFC3436 (2002) Transport Layer Security over Stream Control Transmission Protocol

TLS, SCTP → SCTP, transport mapping

RFC 3436 specifies how TLS is run over SCTP, mapping TLS connections to SCTP bi-directional streams and requiring SCTP fragmentation and ordered delivery. It is a transport mapping that changes neither protocol. TLS is therefore used as designed (uses), while SCTP is constrained as a profile (about). The transport mapping topic is about, as the document's own subject.

- remove **TLS** (uses): The document states that it requires no changes to TLS; it runs unmodified TLS handshakes and resumption over SCTP streams, which is ordinary use of TLS as a protocol over a transport. Second opinion: **keep**. The title and abstract make TLS the subject: the document defines how TLS behaves in a new setting (a TLS connection per bi-directional SCTP stream, per-stream handshakes, session resumption across streams and associations). It also profiles TLS by mandating TLS_RSA_WITH_AES_128_CBC_SHA, so a reader browsing TLS would expect it.
- add **transport mapping** (primary): The whole document is a binding that carries TLS over SCTP streams, exactly what this topic covers. Quote (1.1. Overview): "This document describes the usage of the Transport Layer Security (TLS) protocol, as defined in RFC 2246, over the Stream Control Transmission Protocol (SCTP)"
- note: flag: removes TLS, the tagger's primary tag

## RFC3444 (2003) On the Difference between Information Models and Data Models

network management, MIB, terminology → network management, terminology

The document is an NMRG workshop report that defines and contrasts Information Models and Data Models for network management. Its subject is modelling terminology and the whole network management topic. MIB/SMI, SPPI, GDMO and CIM are examples listed in a report-style analysis, so under the ruling on workshop reports they are mentions. SNMP, ASN.1 and Diffserv are also mentions.

- remove **MIB** (mentions): MIB modules and SMI appear as one of several example data-model languages (alongside PIB, GDMO, CIM) in a workshop report, so they are only mentions. Second opinion: **keep**. The document is not a catalogue. It explains Information Models versus Data Models, and IETF MIB modules and SMI are the main worked example. It says what an IETF MIB module contains as a data model (OID assignments, INDEX clauses, MAX-ACCESS/STATUS, conformance), compares MIBs with CIM, and discusses SMIng and SMIv3. Someone writing or studying MIB modules would want it, so I'm keeping the tag.

## RFC3449 (2002) TCP Performance Implications of Network Path Asymmetry

TCP, header compression, link layer → TCP, link layer

The RFC analyses how path asymmetry affects TCP (ACK clocking, delayed ACKs, byte counting) and recommends TCP and link-level mitigations, so TCP is about. Header compression is one of several surveyed mitigations (Type 0), reported with recommendations, so it is mentioned under the survey ruling. The link layer tag is kept because MAC and PHY asymmetry is central. Rejected tags are only used or mentioned.

- remove **header compression** (mentions): It is one of several surveyed mitigations (Type 0) among ACK filtering, reconstruction and scheduling, so under the survey ruling it is only mentioned. Second opinion: **keep**. This is a BCP with recommendations, not just a catalogue. Header compression is a headline mitigation: the abstract names it, section 5.1 is dedicated to it (VJ and robust header compression), and it recommends use by asymmetry level (k<10). Section 5.1.1 also assesses where it fails, with options, loss, tunnels and per-packet MAC overhead. With real doubt, I keep it.

## RFC3457 (2003) Requirements for IPsec Remote Access Scenarios

IPsec, NAT → IPsec

The document is a requirements document for IPsec remote access scenarios, so IPsec is about. NAT/NAPT traversal is one requirements category, but it only states that NAPT breaks AH and ESP port handling and that some mechanism is needed. It specifies no NAT behaviour and learns nothing new about NAT, so NAT is mentions.

- remove **NAT** (mentions): NAPT appears only as an intermediary to traverse, with a brief statement of why it breaks AH and ESP, and the document makes no analysis of NAT itself. Second opinion: **keep**. Intermediary traversal (NAPT and firewalls) is one of five requirement categories, with a section 2.5 and a subsection in every scenario. Section 2.5 explains why NAPT breaks AH and ESP and requires a traversal mechanism, so the document says something about how NAT behaves with IPsec. That is the kind of analysis ruling 2 keeps, and a reader on the NAT page would want it. Doubt favours keeping.

## RFC3458 (2003) Message Context for Internet Mail

message format, VPIM → message format, IANA

The RFC defines a new top-level Message-Context header for Internet mail and an IANA registry of context classes, so message format is about and email is implied. VPIM is only cited as an example (multipart/voice-message) and the voice class is one value among several, so it is a mention. The IANA registry it creates is part of the specification, so IANA is added as secondary.

- remove **VPIM** (mentions): VPIM's multipart/voice-message is cited only as a considered and rejected alternative, and the document does not specify any part of VPIM. Second opinion: **agrees**. The document defines a general Message-Context header for Internet mail; it was produced by the VPIM WG, but VPIM appears only as the multipart/voice-message alternative that was considered and rejected (Section 5) and as an informative reference. It specifies no part of VPIM, so VPIM is only mentioned.
- add **IANA** (secondary): The document creates the 'Internet Message Context Types' registry with its policy, initial values and registration template, which is IANA registry definition and a substantial part of the document. Quote (8. IANA Considerations): "The IANA has created a repository for context types called "Internet Message Context Types"."

## RFC3507 (2003) Internet Content Adaptation Protocol (ICAP)

OPES, HTTP → OPES

RFC 3507 specifies ICAP, an HTTP-like protocol for intermediary content adaptation, tied to OPES by the IESG note, so OPES is about. ICAP defines its own protocol that encapsulates HTTP messages, but it is not an HTTP extension, and it uses HTTP semantics, headers and chunking as a component, so HTTP is uses. The icap URI scheme is defined as a new scheme, which is a small but real extension of URI.

- remove **HTTP** (uses): ICAP states it is not HTTP; it reuses HTTP semantics, headers and chunking and encapsulates HTTP messages without changing HTTP. Second opinion: **agrees**. ICAP states it is not HTTP and does not change or extend HTTP. It defines its own protocol (ICAP/1.0, own methods, port, scheme) that encapsulates HTTP messages and reuses HTTP syntax and semantics, so HTTP is used here, not the subject. The "X-ICAP" header convention for HTTP messages is only a suggested hint, not an extension of HTTP. The OPES tag already carries the document's subject.

## RFC3529 (2003) Using Extensible Markup Language-Remote Procedure Calling (XML-RPC) in Blocks Extensible Exchange Protocol (BEEP)

BEEP, URI → BEEP

The RFC defines a BEEP profile for XML-RPC and registers two URL schemes (xmlrpc.beep, xmlrpc.beeps) that use generic URI syntax. BEEP is the subject; URI is only used in the ordinary way, with new schemes built on generic syntax, so it is uses. XML, TLS, DNS, HTTP, SASL and media types are used or mentioned only.

- remove **URI** (uses): The new schemes use the generic URI syntax in the ordinary way and are registered as the profile requires, with no change to URI itself. Second opinion: **keep**. The document defines two new URL schemes (xmlrpc.beep, xmlrpc.beeps) with scheme-specific path mapping and SRV-based resolution, and registers them in the URI scheme registry. The taxonomy puts schemes and resolution under URI, so this is about URI and not just use of generic syntax.

## RFC3535 (2003) Overview of the 2002 IAB Network Management Workshop

network management, SNMP, COPS → network management, workshop reports

RFC 3535 is a workshop report on network management. Under ruling 3, the technologies it surveys (SNMP, COPS-PR, CIM, CLI, HTTP, XML) are mentions, and only the document's overall subject, network management, is about. The workshop-reports tag is the report type of the whole document, so it is added.

- remove **SNMP** (mentions): SNMP is the most prominent subject reviewed, but under the workshop-report ruling it is a mention, since the subject of the document as a whole is network management. Second opinion: **agrees**. This is a workshop report whose subject as a whole is network management. Under the ruling, technologies it assesses are mentions even with their own section (2.1, 4) or as a recurring theme, so SNMP is a mention.
- remove **COPS** (mentions): COPS-PR is one of several technologies the workshop assessed, which makes it a mention under the workshop-report ruling. Second opinion: **agrees**. COPS-PR is one of six technologies assessed in Section 2.2 and gets a brief note in the recommendations. The workshop-report ruling treats that as a mention, and the document is not about COPS itself.
- add **workshop reports** (primary): The document is itself a report of an IAB workshop, so the workshop-reports subject is about the document as a whole. Quote (Abstract): "This report summarizes the discussions and lists the conclusions and recommendations to the Internet Engineering Task Force (IETF) community."

## RFC3537 (2003) Wrapping a Hashed Message Authentication Code (HMAC) key with a Triple-Data Encryption Standard (DES) Key or an Advanced Encryption Standard (AES) Key

HMAC, AES, DES → HMAC, AES, DES, key management

The RFC specifies HMAC key wrap algorithms with Triple-DES and AES, with algorithm identifiers and test vectors. Under the ruling that choosing a cryptographic algorithm is about that algorithm, HMAC, AES and DES stay about. The rejected key management tag is about too, because key wrapping is key protection. CMS, ASN.1 and randomness are only mentioned or used.

- add **key management** (secondary): The whole document defines how to wrap and unwrap keys with a key-encryption key, which is key protection and distribution. Quote (1. Introduction): "This document specifies a mechanism for the encryption of an HMAC key of arbitrary length by a 3DES KEK or an AES KEK."

## RFC3555 (2003) MIME Type Registration of RTP Payload Formats

media types, RTP payload format, SDP → media types, RTP payload format

The document defines the procedure for registering RTP payload formats as media types and registers the RFC 3551 formats, so media types and RTP payload format are what it is about. The SDP mapping in Section 3 only uses SDP's existing fields as intended. The codecs appear only as entries in a catalogue of registrations.

- remove **SDP** (uses): Section 3 maps media type parameters onto existing SDP fields (m=, a=rtpmap, a=fmtp) as designed, without analysing or extending SDP. Second opinion: **agrees**. The document is about media type registration for RTP payload formats. Section 3 only maps media type parameters onto existing SDP fields (m=, a=rtpmap, a=fmtp, a=ptime) as SDP was designed to be used. It adds no SDP extension or analysis, so SDP is only used.

## RFC3562 (2003) Key Management Considerations for the TCP MD5 Signature Option

TCP, key management, MD5, BGP → TCP, key management, MD5

The document gives key length, sharing and lifetime guidance for the TCP MD5 Signature Option's keys, with an MD5 key-guessing analysis. Key management and the TCP option are about. MD5 is about because the analysis is of MD5's strength and the choice of key size for it. BGP is only the main user, so it is uses.

- remove **BGP** (uses): BGP is the main user of the option, but the document does not change or analyse BGP itself. Second opinion: **agrees**. The document is about keying material for the TCP MD5 option; BGP is only the main user, and it neither changes nor analyses BGP itself. Its BGP content (don't share keys across peerings, a BGP packet-size note) is incidental.

## RFC3567 (2003) Intermediate System to Intermediate System (IS-IS) Cryptographic Authentication

IS-IS, HMAC → IS-IS, HMAC, MD5, routing security

The RFC extends IS-IS with a new HMAC-MD5 authentication type and PDU handling changes, so IS-IS is about. Under the ruling on algorithm choice, selecting HMAC-MD5 for IS-IS makes the document about HMAC, and MD5 as the chosen hash is also about. Routing security fits because the whole document secures a routing protocol.

- add **MD5** (secondary): The document chooses MD5 as the hash for IS-IS authentication, so the algorithm choice is about MD5 under the ruling. Quote (Abstract): "using the Hashed Message Authentication Codes - Message Digest 5 (HMAC-MD5) algorithm"
- add **routing security** (secondary): The document secures a routing protocol against false information injection and hostile purges, which is routing security. Quote (3. Security Considerations): "This document enhances the security of the IS-IS routing protocol."

## RFC3568 (2003) Known Content Network (CN) Request-Routing Mechanisms

CDN, DNS, anycast → CDN

The document is a survey of request-routing techniques used in content delivery networks, so under ruling 3 only its overall subject, CDN request routing, is about. DNS and anycast are surveyed techniques with their own sections and are mentions. The rejected tags are only named in passing and stay rejected.

- remove **DNS** (mentions): DNS-based routing is one surveyed technique class in a survey, so it is a mention even with its own section. Second opinion: **agrees**. RFC 3568 is a survey of request-routing techniques whose subject as a whole is CDN request routing. Its DNS section, with NS and CNAME redirection and limitations, is one of three surveyed classes. Under the survey ruling that makes DNS a mention, not the document's subject.
- remove **anycast** (mentions): Anycast is one surveyed technique in a subsection of a survey document. Second opinion: **agrees**. Anycast is one subsection (2.4) of the survey, listed as a technique with its drawbacks. The document defines nothing new about anycast. Under the survey ruling it is a mention.

## RFC3569 (2003) An Overview of Source-Specific Multicast (SSM)

SSM, PIM-SM, IGMP, MLD → SSM

RFC 3569 is an informational overview of the SSM service model and its deployment, so SSM is about. It is an overview document, and under ruling 3 the protocols it surveys (PIM-SM, IGMP, MLD, MSDP, BGP) are mentions. The IGMPv3/MLDv2 and PIM-SM sections only say what those protocols must provide or change for SSM, and cite other documents for the details.

- remove **PIM-SM** (mentions): The document is an overview that lists the PIM-SM changes SSM needs but defers to other documents for the specification, so PIM-SM is a mention under the overview ruling. Second opinion: **keep**. Section 6.5 lists the PIM-SM changes required for SSM compliance (DR always sends (S,G) joins, no (*,G) propagation, RPs refuse Registers in the SSM range) and the PIM-SM subset SSM needs. That defines how PIM-SM behaves in a new setting, so the document is about PIM-SM. The document is a framework overview of SSM, not a survey of subjects.
- remove **IGMP** (mentions): IGMPv3 is described as the host-reporting element of the SSM framework, but the overview defers details to another document, so it is a mention. Second opinion: **keep**. Section 6.4 is a dedicated section on IGMPv3 host reporting and querier behaviour, and explains IGMPv3 source filtering as the mechanism for SSM channel subscription. Channel subscription is core to the framework. The document is not a survey, so the mentions ruling doesn't apply. In doubt, keep.
- remove **MLD** (mentions): MLDv2 is described as the IPv6 counterpart of IGMPv3 within the framework overview and is not itself analysed. Second opinion: **keep**. MLDv2 is treated together with IGMPv3 in Section 6.4 and in the framework figure as the IPv6 channel-subscription mechanism, with its own explanation of MLDv1 versus MLDv2 source-filtering. It is part of the SSM framework the document is about. In doubt, keep.

## RFC3580 (2003) IEEE 802.1X Remote Authentication Dial In User Service (RADIUS) Usage Guidelines

RADIUS, Ethernet, WiFi, EAP → RADIUS, WiFi, RC4

The document profiles RADIUS attribute usage for 802.1X Authenticators and describes the RC4 EAPOL-Key frame with an analysis of its weaknesses and of 802.11 integration (Sections 4, 5.6, 5.7). RADIUS and WiFi stay about; Ethernet is only a listed medium and EAP is only used through EAP-Message. RC4 is added as about because the document specifies the frame's RC4 encryption and critiques it.

- remove **Ethernet** (mentions): Ethernet is one of several 802 media listed (e.g. in the Framed-MTU table); the document is not about IP over Ethernet. Second opinion: **agrees**. Ethernet appears only as one of many 802 media in the Framed-MTU and NAS-Port-Type lists. The document is about RADIUS use by 802.1X authenticators, not IP over Ethernet, so this is a mention.
- remove **EAP** (uses): EAP is carried in EAP-Message attributes as 802.1X intends; EAP itself is not extended or analysed here. Second opinion: **keep**. The document goes beyond carrying EAP. It covers EAP-Message and Message-Authenticator handling, EAP/RADIUS outcome mismatches, and key derivation from EAP methods. It also describes the EAPOL-Key frame distributed after EAP authentication. This is EAP-related material that readers of the EAP page would want.
- add **RC4** (secondary): The document specifies the RC4 EAPOL-Key frame's RC4 key encryption and analyses RC4 weaknesses in it, so the algorithm choice is a subject. Quote (5.7 Key Management Issues): "As with WEP, the RC4 stream cipher is used to encrypt the key."

## RFC3634 (2003) Key Distribution Center (KDC) Server Address Sub-option for the Dynamic Host Configuration Protocol (DHCP) CableLabs Client Configuration (CCC) Option

DHCP, Kerberos → DHCP

The RFC defines a new sub-option (code 10) of the DHCP CCC option, carrying IPv4 addresses of KDC servers. DHCP is extended, so it stays about. Kerberos is the purpose of the address but the document neither specifies nor analyses Kerberos; it only tells clients where KDCs are, so it is uses.

- remove **Kerberos** (uses): The sub-option only conveys KDC addresses to clients that use Kerberos; it does not change, profile or analyse Kerberos itself. Second opinion: **agrees**. The RFC only defines a DHCP CCC sub-option (code 10) carrying KDC IPv4 addresses. It doesn't change, profile or analyse Kerberos, so Kerberos is only used, and the document is about DHCP.

## RFC3642 (2003) Common Elements of Generic String Encoding Rules (GSER) Encodings

ASN.1, ABNF, LDAP → ASN.1

The document supplies ABNF equivalents of GSER encodings for ASN.1 types, so ASN.1 is about (it specifies value-encoding formats for ASN.1 types). ABNF is only the notation applied, and LDAP is a context for the encoded directory types, not the protocol being specified.

- remove **ABNF** (uses): ABNF is the notation used to write the encoding rules; the document does not define or extend ABNF. Second opinion: **agrees**. The document only writes its encodings in ABNF. It defines no ABNF constructs and does not extend or profile ABNF, so this is ordinary use of the notation.
- remove **LDAP** (mentions): LDAP syntaxes motivate the selection of types, but the document does not specify LDAP; it only encodes ASN.1 types that occur in LDAP and X.500. Second opinion: **keep**. The abstract says the document exists to give GSER encodings for ASN.1 types that commonly occur in LDAP syntaxes. Section 6 covers LDAP and X.500 types (DirectoryString, RDNSequence, AttributeType) and refers to RFC 2253 DN strings. It is aimed at LDAP syntax authors, who would expect to find it on the LDAP page, and the case is borderline, so I keep it.

## RFC3647 (2003) Internet X.509 Public Key Infrastructure Certificate Policy and Certification Practices Framework

PKI, X.509 → PKI

RFC 3647 is a framework and checklist of topics for writing a CP or CPS for a PKI, so PKI is about. X.509 is only the certificate format the framework assumes and its policy extensions are described in Section 3.3 as background; the document extends and profiles nothing in X.509, so it is uses. The rejected tags are checklist items only.

- remove **X.509** (uses): It explains how existing X.509 v3 policy extensions are used to carry CPs but does not change, profile or analyse X.509; the framework is meant to be adaptable to other certificate formats. Second opinion: **keep**. The framework is a CP/CPS framework for X.509 PKI, and it is built around X.509's own certificate-policy concept. Section 3.3 explains the Certificate Policies, Policy Mappings and Policy Constraints extensions and policy qualifiers. Section 4.7 and outline section 7 cover certificate, CRL and OCSP profile contents. A reader browsing X.509 would expect it. The scope's note about adaptability to other certificate formats doesn't change that. When in doubt, keep.

## RFC3681 (2004) Delegation of E.F.F.3.IP6.ARPA

DNS, IPv6 → DNS

The document asks IANA to delegate the E.F.F.3.IP6.ARPA reverse DNS zone to the 6bone, so it is about DNS delegation, which is DNS's own operation. IPv6 is only the address space being served: it covers 3ffe::/16 test addresses and the 6bone's phaseout, but it does not change or extend IPv6. The document defines no IPv6 behaviour and is mainly about the DNS zone, so IPv6 is a mention. IANA is only the party asked to make the delegation.

- remove **IPv6** (mentions): IPv6 is the context (6bone test addresses 3ffe::/16), but the document does not change, extend or operate IPv6 itself, only a DNS zone for those addresses. Second opinion: **keep**. The document is about reverse-lookup service for the 6bone's 3ffe::/16 IPv6 test address space under IP6.ARPA, with delegation following that address allocation to the pTLAs. That is operating and deploying IPv6 address space, not just using IPv6 as context. A reader of the IPv6 page would want it, and the case is borderline, so keep.

## RFC3682 (2004) The Generalized TTL Security Mechanism (GTSM)

routing security, BGP → routing security

RFC 3682 defines GTSM, a TTL-255 check that protects router control planes from forged-packet attacks, so routing security is about. BGP is the motivating protocol, but the document generalizes the mechanism and only names BGP as one protocol it could protect (it also names MSDP, LDP and BFD), so BGP is uses. The IPv6, MPLS, tunneling, TCP, ICMP and LDP tags are mentions or uses.

- remove **BGP** (uses): BGP is one protocol GTSM can protect (alongside MSDP, LDP, BFD); the document neither changes nor specifies BGP, though iBGP peers are discussed in passing. Second opinion: **keep**. GTSM began as a BGP-specific session-protection technique (the acknowledgments say so). The text is framed around BGP peerings (iBGP handling, multi-hop peers, route servers, a comparison with S-BGP and the TCP MD5 option). That makes it a way of securing BGP sessions, so a reader on the BGP page would want it, even though it is generalized to MSDP, LDP and BFD.

## RFC3770 (2004) Certificate Extensions and Attributes Supporting Authentication in Point-to-Point Protocol (PPP) and Wireless Local Area Networks (WLAN)

X.509, EAP, WiFi → X.509, EAP

The document defines new X.509 extensions, an attribute certificate attribute and EAP extended key usage values; it extends X.509 and is about it. EAP is about as the EKU values name EAP environments. WiFi: SSID extension is only a data item for WLANs, not analysis of WiFi, so it is uses. PPP is only named in an EKU value.

- remove **WiFi** (uses): WLAN SSIDs are carried as data in a certificate extension; nothing is specified or analysed about 802.11 itself. Second opinion: **agrees**. The document defines X.509 extensions and EAP key purposes. SSIDs are only data carried in a certificate extension, and nothing is specified or analysed about 802.11 or IP over Wi-Fi. WiFi is a use of the substrate, not the subject.

## RFC3791 (2004) Survey of IPv4 Addresses in Currently Deployed IETF Routing Area Standards Track and Experimental Documents

IPv6 transition, BGP, OSPF, RIP → IPv6 transition

RFC 3791 is a survey that catalogues IPv4 dependencies in Routing Area RFCs to assess IPv6 readiness (Sections 3-7). Under the survey ruling, the protocols it lists (BGP, OSPF, RIP, and the rejected ones) are mentions. Only IPv6 transition is the document's subject.

- remove **BGP** (mentions): BGP RFCs are entries in a catalogue; the survey ruling makes the listed subjects mentions. Second opinion: **agrees**. RFC 3791 is a survey/catalogue of routing-area RFCs; under the ruling that listed subjects in surveys are mentions, BGP entries are just items assessed for IPv4 dependency.
- remove **OSPF** (mentions): OSPF RFCs are entries in a catalogue; the survey ruling makes the listed subjects mentions. Second opinion: **agrees**. OSPF RFCs are catalogue entries in a survey; the document as a whole is about IPv4 dependencies/IPv6 readiness, so OSPF is only mentioned.
- remove **RIP** (mentions): RIP RFCs are entries in a catalogue; the survey ruling makes the listed subjects mentions. Second opinion: **agrees**. RIP RFCs are brief survey entries ("only intended for IPv4"); under the survey ruling the listed subjects are mentions, not the document's subject.

## RFC3792 (2004) Survey of IPv4 Addresses in Currently Deployed IETF Security Area Standards Track and Experimental Documents

IPv6 transition, RADIUS, IPsec → IPv6 transition

RFC 3792 is a survey of IPv4 address dependencies in Security Area RFCs, assessing IPv6 readiness (Abstract, Section 7). Under the survey ruling, only IPv6 transition, the subject of the document as a whole, is about; RADIUS and IPsec are surveyed items and so are mentions.

- remove **RADIUS** (mentions): RADIUS is one surveyed RFC among about 124; the survey ruling makes listed subjects mentions even with a longer section. Second opinion: **agrees**. The document is a survey of 124 RFCs for IPv4 dependencies; under the survey ruling, listed subjects are mentions even when RADIUS gets the longest section and a summary entry. It adds nothing new about RADIUS itself.
- remove **IPsec** (mentions): IPsec RFCs are surveyed entries with one-line findings, so they are mentions. Second opinion: **agrees**. IPsec RFCs (AH, ESP, IKE, ISAKMP) appear only as one-line survey entries judged IP-version independent. Under the survey ruling they are mentions, and the document as a whole is about IPv4 dependencies.

## RFC3793 (2004) Survey of IPv4 Addresses in Currently Deployed IETF Sub-IP Area Standards Track and Experimental Documents

IPv4, MPLS → IPv4

RFC 3793 is a survey of IPv4 address dependencies in Sub-IP area RFCs (all MPLS documents), reported item by item as "no IPv4 dependencies". Under the survey ruling, the surveyed subjects (MPLS, LDP, ATM) are mentions. IPv4 is the survey's own subject, so it stays about.

- remove **MPLS** (mentions): MPLS specifications are only listed items in a survey, each given a one-line verdict, so MPLS is a mention under the survey ruling. Second opinion: **agrees**. This is a survey of IPv4 dependencies; the MPLS RFCs are only listed items with one-line verdicts. Under the survey ruling, listed subjects are mentions, and the document as a whole is about IPv4 addresses, not MPLS.

## RFC3796 (2004) Survey of IPv4 Addresses in Currently Deployed IETF Operations & Management Area Standards Track and Experimental Documents

MIB, IPv6 → IPv6

RFC 3796 is a survey of IPv4 address dependencies across many Operations & Management standards, mostly MIB modules. Under the survey ruling, the subjects it lists are mentions; only the document as a whole is about IPv4-to-IPv6 readiness. MIB, SNMP and IPv4 are surveyed items and so mentions, and IPv6 is kept as the subject of the readiness assessment.

- remove **MIB** (mentions): MIB modules are the catalogue entries being surveyed one by one, not the document's own subject, so under the survey ruling they are mentions. Second opinion: **agrees**. The document is a survey/catalogue of IPv4 dependencies across many RFCs; per the survey ruling, the MIB modules it lists one by one are mentions. It defines no MIB itself, and its subject as a whole is IPv4 address dependence and IPv6 readiness.
- note: flag: removes MIB, the tagger's primary tag

## RFC3826 (2004) The Advanced Encryption Standard (AES) Cipher Algorithm in the SNMP User-based Security Model

AES, SNMP, MIB → AES, SNMP

The RFC picks AES-128 in CFB128 mode as an SNMPv3 USM privacy protocol, so under ruling 1 it is about AES, and it extends USM, so it is about SNMP. The MIB module only registers the protocol OID, which is a use of SMI/MIB. DES, HMAC and the other rejected tags are only referenced.

- remove **MIB** (uses): The MIB module only registers an OBJECT-IDENTITY for the protocol OID, which is the ordinary use of SMIv2 and not about MIBs themselves. Second opinion: **agrees**. The document's only MIB content is a small SMIv2 module registering one OBJECT-IDENTITY OID for the privacy protocol, which is ordinary use of SMI. The document is about AES in USM, not about MIB modules or SMI, so a reader browsing MIB would not expect it.

## RFC3832 (2004) Remote Service Discovery in the Service Location Protocol (SLP) via DNS SRV

SLP, DNS → SLP

The document extends SLP with DA discovery via DNS SRV, defining the _slpda SRV name and registering it with IANA. The DNS SRV RR is used in the ordinary way as designed by RFC 2782, so DNS is uses rather than about. DNS-SD is not used. DNSSEC and DHCP are only mentioned.

- remove **DNS** (uses): It uses ordinary DNS SRV records with a new service name as RFC 2782 intends, without changing DNS itself. Second opinion: **agrees**. The RFC only defines a new SRV service name (_slpda) and has a UA query it exactly as RFC 2782 intends. It adds no new DNS behaviour, RR type or registry beyond the ordinary service-name registration, so SLP is the subject and DNS is only used.

## RFC3846 (2004) Mobile IPv4 Extension for Carrying Network Access Identifiers

Mobile IPv4, AAA → Mobile IPv4

The RFC defines a new Mobile IPv4 extension (type 136, with subtypes) carrying NAIs, so it extends Mobile IPv4 itself. AAA is the reason for the extension. The document only conveys AAA server identities and defines nothing in AAA, so it is not about AAA. Diameter and DNS are only mentioned, and the IANA section is the registration the extension needs.

- remove **AAA** (mentions): AAA is the motivating context, but the document only carries AAAH identities in Mobile IP messages and specifies nothing about AAA. Second opinion: **agrees**. The document defines a Mobile IPv4 extension carrying NAIs. It adds no AAA protocol behaviour and changes nothing in AAA's own specs or registries. It only has the FA pass identities into the AAA infrastructure "if the AAA protocol used can carry the information". AAA is the motivating context, so it counts as a mention or use.

## RFC3853 (2004) S/MIME Advanced Encryption Standard (AES) Requirement for the Session Initiation Protocol (SIP)

SIP, S/MIME, AES → SIP, S/MIME, AES, DES, RSA

The document chooses the S/MIME algorithm set for SIP: AES, RSA and SHA1 become mandatory, and 3DES, DH and DSS are demoted to RECOMMENDED. Under the ruling on algorithm choice, the algorithms it picks (AES, RSA, and the demoted DES) are about. SIP and S/MIME stay about. TLS is only motivation, and CMS is the underlying specification the document cites.

- add **DES** (secondary): The document deliberately chooses to demote 3DES from mandatory to RECOMMENDED, which is an algorithm choice and counts as about under the ruling. Quote (3. S/MIME Ciphersuite Requirements for SIP): "In the SIP profile of S/MIME, support for 3DES, DH and DSS is RECOMMENDED but not required."
- add **RSA** (secondary): The document mandates RSA for signatures and for key transport, which is an algorithm choice and counts as about under the ruling. Quote (3. S/MIME Ciphersuite Requirements for SIP): "S/MIME implementations MUST at a minimum support RSA as a digital signature algorithm and SHA1 as a digest algorithm"

## RFC3875 (2004) The Common Gateway Interface (CGI) Version 1.1

web, HTTP → web

RFC 3875 specifies CGI/1.1, the server-to-script interface. It is a web-gateway interface, so "web" is about. HTTP is only the protocol CGI maps onto (HTTP_ variables, NPH responses, status codes); that is use as designed, not a change or analysis of HTTP.

- remove **HTTP** (uses): CGI maps HTTP requests and responses onto meta-variables and script output without changing or analysing HTTP itself. Second opinion: **keep**. CGI/1.1 is specified as the interface between an HTTP server and its scripts. It defines HTTP-specific meta-variables (HTTP_*, AUTH_TYPE, REQUEST_METHOD), NPH scripts that return full HTTP responses, and Status and Location handling. It does not change HTTP, but it defines how an HTTP server behaves when it hands requests to programs. A reader browsing HTTP would likely want it, and the case for removal is not clear.

## RFC3890 (2004) A Transport Independent Bandwidth Modifier for the Session Description Protocol (SDP)

SDP, RTP, RTCP → SDP

The RFC defines the SDP TIAS bandwidth modifier and maxprate attribute (Sections 6.2, 6.3, 9), so SDP is about. RTP and RTCP are used: the document maps TIAS onto RTP session bandwidth and derives RTCP bandwidth, but changes neither protocol. The fairness discussion in 6.5.1 is incidental to deriving the value, not a real analysis of RTCP.

- remove **RTP** (uses): Defines how the SDP value is applied to an RTP session's bandwidth, but does not change or specify RTP itself. Second opinion: **agrees**. The document extends SDP; RTP is only where the TIAS value is applied (session bandwidth, payload counting) and nothing in RTP itself is changed or newly analysed.
- remove **RTCP** (uses): Gives a rule to derive RTCP bandwidth from the RTP session bandwidth using the existing 5% rule; the IPv4/IPv6 fairness remarks are motivation, not a new analysis of RTCP. Second opinion: **keep**. Sections 3.4 and 6.5.1 analyse RTCP across IPv4/IPv6 translators: up to 25% more RTCP bandwidth, 15-20% sending-rate unfairness and about 1% of session bandwidth. This is a real analysis that teaches something new about RTCP, and section 6.5 specifies how to derive RTCP bandwidth.
- note: uses_also: IANA is a topic, not a technology

## RFC3927 (2005) Dynamic Configuration of IPv4 Link-Local Addresses

IPv4, ARP, addressing → IPv4, addressing

RFC 3927 defines IPv4 link-local address configuration in 169.254/16 (selection, ARP probing, defense, forwarding rules, router behaviour, IANA allocation), so IPv4 and addressing are about. ARP is only used as the conflict-detection mechanism as designed, so it is uses. Rejected tags are mentions or implied.

- remove **ARP** (uses): It uses ARP Probes and Announcements for conflict detection as ARP was designed, without changing ARP itself. Second opinion: **keep**. RFC 3927 does more than use ARP as designed. It defines the ARP Probe (all-zero sender IP) and ARP Announcement. It requires ARP replies with a link-local sender address to be sent by broadcast, and it sets conflict-detection and defense behaviour for ARP packets. That specifies how ARP itself behaves in a new setting, and ARP conflict handling is central to the protocol, so readers browsing ARP would expect it.

## RFC3944 (2004) H.350 Directory Services

LDAP, SIP, H.323 → LDAP, SIP

The document republishes H.350 and H.350.4, defining an LDAP schema (commObject, commURI, SIPIdentity) with LDIF files and indexing profiles, so LDAP is the subject. SIP is about as well: H.350.4 defines the SIPIdentity schema as half the text. H.323 is only named as a sibling recommendation and as a conferencing protocol that H.350 covers generically.

- remove **H.323** (mentions): H.323 appears only in the list of sibling Recommendations (H.350.1) and as an example protocol, and the document reproduces no H.323-specific text. Second opinion: **agrees**. The RFC reproduces only the generic H.350 commObject schema and the SIP-specific H.350.4 schema. H.323 appears only as a sibling Recommendation (H.350.1), an example endpoint type and a security note. The document defines no H.323-specific schema, so H.323 is mentioned, not the subject.
- note: verdict 'keep' but the judgements change

## RFC3945 (2004) Generalized Multi-Protocol Label Switching (GMPLS) Architecture

GMPLS, traffic engineering, SONET → GMPLS, traffic engineering

RFC 3945 is the GMPLS architecture, so GMPLS is about. Traffic engineering is a core theme (TE links, TE extensions, bandwidth accounting) and stays. SONET is a technology layer GMPLS controls and is covered in the traffic parameters, but the document does not specify SONET itself, so it is a mention. RSVP-TE, CR-LDP, OSPF and IS-IS are extended elsewhere and only named here.

- remove **SONET** (mentions): SONET/SDH is a switching layer GMPLS controls, with traffic parameters defined in RFC 3946; this document does not specify or analyse SONET itself. Second opinion: **agrees**. GMPLS architecture controls SONET/SDH as one switching layer. It refers to RFC 3946 for the SONET/SDH traffic parameters, so it neither specifies nor analyses SONET itself. Under the survey/architecture test SONET is a mention here.

## RFC3961 (2005) Encryption and Checksum Specifications for Kerberos 5

Kerberos, DES, MD5, CRC → Kerberos, DES, MD5, CRC, HMAC, SHA

RFC 3961 defines the Kerberos 5 encryption and checksum framework and chooses the algorithms (DES, triple-DES, MD4/MD5, CRC-32, HMAC-SHA1) for it. Under the ruling that choosing a cryptographic algorithm for a protocol is about that algorithm, DES, MD5, CRC, HMAC and SHA are about. AES is only referenced, ASN.1 is a passing mention, and IANA and key management are not the subject.

- add **HMAC** (secondary): HMAC-SHA1 is the chosen integrity algorithm of the simplified profile and the triple-DES types, and the Security Considerations discuss its weaknesses, so the algorithm choice is a subject. Quote (6.3. Triple-DES Based Encryption and Checksum Types): "This encryption and checksum type pair is based on the Triple DES cryptosystem in Outer-CBC mode and on the HMAC-SHA1 message authentication algorithm."
- add **SHA** (secondary): SHA-1 is chosen as the hash function of the triple-DES profile (hash function SHA-1, 160-bit output), and the Security Considerations comment on SHA-1's suitability for keyed use. Quote (6.3. Triple-DES Based Encryption and Checksum Types): "hash function           SHA-1"

## RFC3974 (2005) SMTP Operational Experience in Mixed IPv4/v6 Environments

SMTP, IPv6 transition, DNS → SMTP, IPv6 transition

The RFC is an operational analysis of SMTP MX-based delivery in dual-stack IPv4/IPv6 networks: it gives a sender algorithm and MX/A/AAAA guidance, and it reports real problems (unreachable MX hosts, SERVFAIL on AAAA lookups). SMTP and IPv6 transition are about. DNS is only used for MX/A/AAAA records and is not itself analysed or changed, so DNS is uses.

- remove **DNS** (uses): Uses MX, A and AAAA records as designed; the broken-server note is incidental and DNS itself is not changed or analysed. Second opinion: **keep**. The document sets operational requirements for how MX, A and AAAA records must be configured in dual-stack domains. It also reports how broken DNS servers answer AAAA queries with SERVFAIL (Section 5). That goes beyond simply using DNS, and I'm not confident enough to call it only uses.

## RFC3976 (2005) Interworking SIP and Intelligent Network (IN) Applications

PSTN interop, SIP → PSTN interop

The document is about interworking SIP entities with PSTN Intelligent Network services by mapping the SIP state machine onto the IN BCSM and querying an SCP via INAP. PSTN interop is the subject. SIP is only the thing being mapped and the document says "This document does not propose any extensions to SIP", so it uses SIP rather than being about it. The rejected tags are mentioned only in passing or cover other directions of interworking.

- remove **SIP** (uses): It maps SIP's existing state machine and proxy/B2BUA roles to IN call models without extending, profiling or analysing SIP, so SIP is used as designed. Second opinion: **keep**. The document defines how a SIP entity (proxy or B2BUA) behaves as an IN SSP. It maps SIP's Calling, Proceeding and Completed states and response codes onto BCSM detection points. Section 3 also looks at SIP limits, such as call-stateful proxies, media access and mid-call signalling, so it does more than use SIP as designed. Since it is in doubt, keep.

## RFC4029 (2005) Scenarios and Analysis for Introducing IPv6 into ISP Networks

IPv6 transition, 6to4, Teredo → IPv6 transition, 6to4, Teredo, IS-IS

The document analyses ISP IPv6 introduction stages and evaluates transition mechanisms (tunnels, 6to4, Teredo) for different site types. That supports the three carried tags. Appendix A and Section 4.3.1 analyse how single-topology IS-IS behaves with IPv6, which learns something new about IS-IS, so I add it. BGP, MPLS and DHCPv6 are used as the deployment requires, and OSPFv3 and multihoming are only mentioned.

- add **IS-IS** (secondary): Appendix A and Section 4.3.1 analyse how single-topology IS-IS fails with incongruent IPv4/IPv6 topologies (convexity), which is new learning about IS-IS in dual-stack. Quote (Appendix A): "any IP-independent path from an IPv6 router to any other IPv6 router must only go through routers which are IPv6-capable"

## RFC4051 (2005) Additional XML Security Uniform Resource Identifiers (URIs)

XML signatures, RC4, Camellia → XML signatures, RC4, Camellia, HMAC, ECDSA, MD5, RSA

The document specifies additional algorithm identifiers and KeyInfo types for XML Signature and XML Encryption. Under the ruling on algorithm choice, the algorithms it selects (MD5, HMAC, RSA-PKCS#1, ECDSA, ARCFOUR, Camellia) are about, while URI and XML are only the identifier form and substrate.

- add **HMAC** (secondary): It chooses HMAC-MD5 and HMAC-SHA variants as signature methods, specifying the output-length parameter and encoding. Quote (2.2.1. HMAC-MD5): "The HMAC algorithm [RFC2104] takes the truncation length in bits as a parameter"
- add **ECDSA** (secondary): It chooses ECDSA-SHA* as signature algorithms for XML Signature, though the details are deferred to RFC 4050. Quote (2.3.6. ECDSA-SHA*): "The Elliptic Curve Digital Signature Algorithm (ECDSA) [FIPS-186-2] is the elliptic curve analogue of the DSA (DSS) signature method."
- add **MD5** (secondary): It defines an MD5 DigestMethod and RSA-MD5, and its security considerations advise against MD5. Quote (2.1.1. MD5): "The MD5 algorithm [RFC1321] takes no explicit parameters."
- add **RSA** (secondary): It chooses RSA signatures with PKCS#1 v1.5 padding and specifies the encoding for each RSA-hash variant. Quote (2.3.1. RSA-MD5): "RSA-MD5 implies the PKCS#1 v1.5 padding algorithm described in [RFC3447]."

## RFC4058 (2005) Protocol for Carrying Authentication for Network Access (PANA) Requirements

PANA, EAP → PANA, authentication

This is a requirements document for PANA, a carrier protocol for network access authentication. PANA is about; EAP is only the payload PANA carries (4.1.1 says PANA "would be a carrier protocol for EAP", and 4.3 defers to RFC 3748), so EAP is uses. The subject of client-to-network authentication is itself the topic, so authentication is added.

- remove **EAP** (uses): PANA carries EAP as its payload; the document does not analyse or extend EAP and defers its lower-layer requirements to RFC 3748. Second opinion: **agrees**. The document sets requirements for PANA as a carrier of EAP. It says PANA must not define new security protocols, and section 4.3 only defers EAP's lower-layer requirements to RFC 3748. It extends and analyses nothing about EAP, so EAP is used, not the subject.
- add **authentication** (secondary): It is not an ancestor of PANA in the taxonomy; the document is about authentication of hosts to networks for network access. Quote (Abstract): "identify the requirements for a link-layer agnostic protocol that allows a host and a network to authenticate each other for network access"

## RFC4075 (2005) Simple Network Time Protocol (SNTP) Configuration Option for DHCPv6

DHCPv6, NTP → DHCPv6

The RFC defines a new DHCPv6 option (OPTION_SNTP_SERVERS) with its format and permitted messages, so DHCPv6 is about. It only delivers SNTP server addresses and does not change or analyse SNTP or NTP, so NTP is uses.

- remove **NTP** (uses): The option only carries SNTP server addresses for clients to use; it does not change, profile or analyse SNTP/NTP. Second opinion: **agrees**. The RFC only defines a DHCPv6 option that carries SNTP server addresses. It uses SNTP as designed and doesn't change, profile or analyse SNTP/NTP, so it is a use and not about NTP.

## RFC4124 (2005) Protocol Extensions for Support of Diffserv-aware MPLS Traffic Engineering

RSVP-TE, traffic engineering, OSPF, IS-IS, Diffserv → RSVP-TE, traffic engineering, OSPF, IS-IS

RFC 4124 specifies DS-TE extensions: a new CLASSTYPE RSVP object and error codes, plus a new Bandwidth Constraints sub-TLV and generalized semantics for existing sub-TLVs in OSPF and IS-IS. RSVP-TE, OSPF and IS-IS are extended in their own formats and registries, so they are about. Diffserv is only tied to Class-Types and consistency checks, which is use of Diffserv, not a change to it.

- remove **Diffserv** (uses): DS-TE relates Class-Types to Diffserv PSCs/PHBs and the DIFFSERV object, but does not change or analyse Diffserv itself; it builds on it as intended. Second opinion: **keep**. The document goes beyond using Diffserv as designed: it defines how Class-Types relate to PSCs/PHBs, adds PathErr checks of signaled DIFFSERV object consistency against the CLASSTYPE object, and lets the Diffserv scheduler's resources be adjusted by CT (Section 9). Its Introduction explicitly contrasts DS-TE with Diffserv, so a reader on the Diffserv page would expect it. When in doubt, keep.

## RFC4128 (2005) Bandwidth Constraints Models for Differentiated Services (Diffserv)-aware MPLS Traffic Engineering: Performance Evaluation

traffic engineering, MPLS, Diffserv → traffic engineering, MPLS

The document is a performance analysis of the MAM and RDM bandwidth constraints models for DS-TE, which is traffic engineering of MPLS LSPs. It analyses LSP admission, blocking and preemption on MPLS links, so traffic engineering is about and MPLS is implied by it. Diffserv is the context for the classes and is only used. The analysis is not about Diffserv itself.

- remove **Diffserv** (uses): Diffserv classes provide the per-class context, but the document analyses LSP blocking and preemption and learns nothing new about Diffserv itself. Second opinion: **agrees**. The document is a Markov-chain performance evaluation of LSP blocking and preemption under MAM and RDM bandwidth constraints models. Diffserv classes only supply the per-class context. Its remarks on the Diffserv scheduler assume that Diffserv QoS enforcement is a given, so nothing new is learnt about Diffserv itself.

## RFC4163 (2005) RObust Header Compression (ROHC): Requirements on TCP/IP Header Compression

ROHC, TCP → ROHC

The document is a requirements statement for a ROHC TCP/IP header compression profile, so ROHC is about. TCP is the compressed protocol; the document compresses TCP headers and options as requirements but does not analyse or extend TCP itself, so TCP is uses. The rejected tags are only mentioned or are not the subject.

- remove **TCP** (uses): TCP headers are the thing compressed; the document does not change, profile or analyse TCP itself, only requires the scheme to handle TCP as it is. Second opinion: **keep**. This is a requirements document for TCP/IP header compression. It sets requirements for handling TCP fields, flags, options (SACK, Timestamp), short-lived transfers, misordering and loss, and how compression affects TCP loss recovery and error detection. A reader browsing TCP would expect it, and I'm in doubt, so I keep the tag.

## RFC4170 (2005) Tunneling Multiplexed Compressed RTP (TCRTP)

CRTP, L2TP, PPP, RTP → CRTP, L2TP, PPP

TCRTP combines ECRTP, PPP Multiplexing and L2TP, and the document specifies how they are combined, including PPPMUX transmitter modifications and the negotiation. CRTP, PPP and L2TP are about; RTP is the carried payload, so it is uses. No rejected tag is added.

- remove **RTP** (uses): The RTP streams are the traffic being compressed and carried; RTP itself is not changed or analysed. Second opinion: **keep**. RTP is the carried application, not the substrate: the document is about making RTP streams cheaper to carry (RTP header compression, multiplexing and tunnelling of RTP flows, with bandwidth analysis for voice and video RTP). The first reviewer has the roles reversed, and RTP readers would want it.

## RFC4173 (2005) Bootstrapping Clients using the Internet Small Computer System Interface (iSCSI) Protocol

iSCSI, DHCP, SLP → iSCSI

The document specifies iSCSI boot: how a client obtains the information to open an iSCSI session. DHCP (Root Path option carrying an "iscsi:" string) and SLP (querying the existing iSCSI Target service template) are used as designed, not extended or analysed, so they are uses.

- remove **DHCP** (uses): It carries iSCSI boot parameters in the existing Root Path option without changing DHCP itself. Second opinion: **agrees**. The document uses the existing BOOTP/DHCP Root Path option with an "iscsi:" string and defines no new DHCP option, code point or behaviour, so it only uses DHCP as designed.
- remove **SLP** (uses): It queries SLP with an existing iSCSI service template in the ordinary way. Second opinion: **agrees**. The discovery stage queries SLP with query strings from an existing iSCSI service template defined in another RFC (4018). That is ordinary use of SLP, and this document adds nothing to SLP itself.

## RFC4182 (2005) Removing a Restriction on the use of MPLS Explicit NULL

MPLS, Diffserv → MPLS

The RFC updates RFC 3032's MPLS label stack encoding so Explicit NULL may appear anywhere in the stack, which is about MPLS itself. Diffserv appears only as the motivation: Section 3 cites the RFC 3270 Pipe Model. The change does not extend Diffserv, and it adds nothing new about Diffserv, so Diffserv is uses.

- remove **Diffserv** (uses): The Pipe Model of RFC 3270 is the motivation and the use case; the document does not change or analyse Diffserv itself. Second opinion: **agrees**. The document changes MPLS Explicit NULL label semantics in RFC 3032. The Diffserv Pipe Model of RFC 3270 is only the motivation and use case, and the text adds nothing new about Diffserv itself, so it is uses.

## RFC4186 (2006) Extensible Authentication Protocol Method for Global System for Mobile Communications (GSM) Subscriber Identity Modules (EAP-SIM)

EAP, GSM → EAP, GSM, HMAC, AES, SHA

RFC 4186 specifies the EAP-SIM method, so EAP is about. GSM is the SIM credential and triplet source it builds on and extends (combining triplets, GSM weaknesses in Section 12), so GSM stays. Under the algorithm ruling, HMAC-SHA1-128 for AT_MAC, AES-CBC for AT_ENCR_DATA and SHA-1 key derivation are chosen by this document itself, so HMAC, AES and SHA are about. Privacy, AAA and cellular stay out.

- add **HMAC** (secondary): The document chooses HMAC-SHA1-128 as the AT_MAC algorithm, which the algorithm-choice ruling counts as about. Quote (10.14. AT_MAC): "The MAC algorithm is an HMAC-SHA1-128 [RFC2104] keyed hash value."
- add **AES** (secondary): The document selects AES-128 in CBC mode for AT_ENCR_DATA, an algorithm choice for its protocol. Quote (10.12. AT_IV, AT_ENCR_DATA, and AT_PADDING): "encrypted using the Advanced Encryption Standard (AES) [AES] with a 128-bit key in the Cipher Block Chaining (CBC) mode of operation"
- add **SHA** (secondary): The document specifies SHA-1 for deriving the Master Key and the fast re-authentication seed, an algorithm choice for its key hierarchy. Quote (7. Key Generation): "MK = SHA1(Identity|n*Kc| NONCE_MT| Version List| Selected Version)"

## RFC4201 (2005) Link Bundling in MPLS Traffic Engineering (TE)

GMPLS, RSVP-TE, traffic engineering → GMPLS, traffic engineering

RFC 4201 defines the link bundling construct for GMPLS/MPLS-TE: bundled TE link, advertised TE parameters, bandwidth accounting, and component-link identification in signaling. GMPLS and traffic engineering are about; RSVP-TE is used to carry component link IDs as defined by RFC 3473, and this document only says which TLV types to use. The "Security Considerations" confirm it only uses procedures defined elsewhere.

- remove **RSVP-TE** (uses): Component link identifiers are carried in RSVP messages using RFC 3473's existing objects; the document does not extend RSVP-TE itself, only chooses which TLV types to use. Second opinion: **keep**. The document updates GMPLS signaling: it says which Interface Identification TLV types (1, 2, 3 vs deprecated 4, 5) to use in IF_ID RSVP_HOP and ERROR_SPEC objects. It also changes IANA registry entries and states how errored components are reported. That goes beyond using RSVP-TE as designed, and it "Updates: 3473".

## RFC4241 (2005) A Model of IPv6/IPv4 Dual Stack Internet Access Service

DHCPv6, PPPoE, IPv6 transition, DSL → DHCPv6, IPv6 transition, DSL

The memo models NTT's dual-stack ADSL access service, specifying how DHCPv6 prefix delegation and DNS options configure the CPE over a PPP link (Sections 2.3 and 2.6). DHCPv6, IPv6 transition and DSL remain about. PPPoE is only the encapsulation the service runs over, so it is uses.

- remove **PPPoE** (uses): PPPoE is used as designed to discover the PE and carry PPP; the document does not extend or analyse it. Second opinion: **agrees**. The document uses PPPoE as designed (PADI/PADO discovery, then PPP) as the access substrate. It adds no PPPoE extension and no analysis of PPPoE. The subject is dual stack service with DHCPv6 prefix delegation.

## RFC4280 (2005) Dynamic Host Configuration Protocol (DHCP) Options for Broadcast and Multicast Control Servers

DHCP, DHCPv6, cdma2000 → DHCP, DHCPv6

The RFC defines new DHCPv4 and DHCPv6 options (codes 88, 89, 33, 34) for BCMCS controller discovery, so DHCP and DHCPv6 are about. The cdma2000 tag rests on a reference title and a short overview; the document only serves that network and does not specify cdma2000 itself, so it is a mention. DNS, IPv6 and multicast are used or named only in passing.

- remove **cdma2000** (mentions): The 3GPP2 BCMCS network is only the context, described briefly in the overview and cited in a reference title; nothing in cdma2000 itself is specified or analysed. Second opinion: **agrees**. The document defines DHCP options for discovering a BCMCS controller. cdma2000/3GPP2 is only the deployment context, covered in a brief overview and a reference title. Nothing in cdma2000 is specified, extended or analysed, so this is a mention.

## RFC4287 (2005) The Atom Syndication Format

Atom, XML, media types, web linking → Atom, web linking

RFC 4287 defines the Atom format itself, an XML vocabulary, so Atom is about. XML is only the carrier. The document does not define or extend XML, so XML is uses. media types is uses, because it registers application/atom+xml as any format must. web linking is about, because it defines the link relation registry and its initial values. The rejected tags are all reuse or passing mentions.

- remove **XML** (uses): Atom is expressed in XML as XML was designed to be used, with namespaces, xml:base and xml:lang; the document does not extend XML itself. Second opinion: **agrees**. Atom is an XML application (namespaces, xml:base, xml:lang, RELAX NG schema) used as XML was designed. The document does not extend or profile XML itself, and the XML signature and encryption sections only apply existing W3C mechanisms.
- remove **media types** (uses): The registration of application/atom+xml is the ordinary registration a new format needs, and the document is not about media type rules. Second opinion: **agrees**. The application/atom+xml registration is the ordinary one a new format needs. The document does not define media type rules or the media type registry, and its use of media types in atom:content and atom:link is plain use.

## RFC4304 (2005) Extended Sequence Number (ESN) Addendum to IPsec Domain of Interpretation (DOI) for Internet Security Association and Key Management Protocol (ISAKMP)

IKE, ESP → IKE

RFC 4304 adds an ESN attribute to the IPsec DOI for ISAKMP/IKE Phase II, so IKE is the subject. ESP is only the protocol using the negotiated option, and DES is cited once as an unsuitable cipher, so both are mentions.

- remove **ESP** (mentions): ESP is only the protocol whose ESN option is negotiated; the document defines nothing in ESP itself and only advises on cipher choice in passing. Second opinion: **keep**. The document defines the ESN option negotiation for AH and ESP SAs, and its security considerations discuss ESN's implications for ESP, including cipher-mode limits at very large data volumes. That makes it an extension of how ESP is used and negotiated, not a mere use of ESP. The tagger also chose ESP as a deliberate secondary tag. When in doubt, keep.

## RFC4322 (2005) Opportunistic Encryption using the Internet Key Exchange (IKE)

IKE, DNSSEC, DNS → IKE

The RFC specifies opportunistic IPsec tunnel setup through IKE: required phase 1 and 2 proposals, IDs and IKE daemon changes (Section 4). DNS KEY and TXT records and DNSSEC validation are used as designed to publish and authenticate keys, so DNS and DNSSEC are uses. The TXT record format is data defined in DNS, not a change to DNS.

- remove **DNSSEC** (uses): DNSSEC-validated records are relied on for peer authentication; Section 4.5 only says a DNSSEC-capable resolver is used, with nothing new learnt about DNSSEC. Second opinion: **agrees**. The document relies on DNSSEC-validated KEY and TXT records for peer authentication. Section 4.5 only says the implementation uses a trusted path to a DNSSEC-capable resolver, so nothing new is learnt about DNSSEC and it is only used.
- remove **DNS** (uses): It stores keys and authorization in KEY and TXT records, which is ordinary use of DNS data and lookups rather than a change to DNS. Second opinion: **keep**. Beyond storing data in DNS, Section 5 is titled "DNS Issues". It defines a TXT delegation record format in the reverse map, weighs TXT against KEY, OPT, CERT and KX records, and works through key roll-over against SOA MINIMUM caching. Section 9.1 covers DNS failure modes. This is substantial DNS-specific analysis and definition, so I'd keep it when in doubt.

## RFC4342 (2006) Profile for Datagram Congestion Control Protocol (DCCP) Congestion Control ID 3: TCP-Friendly Rate Control (TFRC)

TFRC, DCCP, ECN → TFRC, DCCP

RFC 4342 is the profile of DCCP CCID 3, which applies TFRC within DCCP, so TFRC and DCCP are about. The ECN content (Nonce Echo in Loss Intervals, Section 9 verification) is the use of ECN as designed, in a DCCP-specific mechanism. It is not a new analysis of ECN, so ECN is uses.

- remove **ECN** (uses): It uses ECN and the ECN Nonce as designed, to report and verify marks; it does not change or analyse ECN. Second opinion: **keep**. The document goes beyond using ECN as designed. It specifies how the ECN Nonce Echo is carried in the new Loss Intervals option and how the sender verifies it (Sections 7, 8.6, 9), and it treats ECN-marked packets as loss events. Its Section 9 title is 'Verifying Congestion Control Compliance with ECN', and ECN is a stated secondary subject, so a reader browsing ECN would want it.

## RFC4344 (2006) The Secure Shell (SSH) Transport Layer Encryption Modes

SSH, AES → SSH, AES, DES

RFC 4344 extends SSH's transport with new counter-mode encryption methods and rekeying rules (Sections 3–4). Under the ruling on algorithm choice, it is about AES, which it recommends as aes128/192/256-ctr, and also about DES, because it chooses 3des-ctr as a RECOMMENDED method. HMAC is only discussed as a leakage source, and key management and cryptography are not subjects of their own.

- add **DES** (secondary): Under the algorithm-choice ruling, it specifies and RECOMMENDS 3des-ctr as one of the chosen methods. Quote (4. Encryption Modes): "3des-ctr         RECOMMENDED       Three-key 3DES in SDCTR mode"

## RFC4356 (2006) Mapping Between the Multimedia Messaging Service (MMS) and Internet Mail

email, SMS, VPIM → email, VPIM

The RFC specifies a gateway mapping between MMS and Internet mail (X-Mms-* headers to message headers, SMTP envelope, DSN/MDN reports), so it is about email. SMS is named only as another MM3 use the document excludes (wrong-meaning). VPIM is supported by a specific mapping (Sensitivity, status 5.6.0), so it stays.

- remove **SMS** (wrong-meaning): MMS is not SMS; the document names SMS only as another MM3 use it explicitly does not address. Second opinion: **agrees**. The document maps MMS to Internet mail and says explicitly that it does not address MM3 use for SMS interworking. SMS is only mentioned, and MMS is not SMS.
- note: uses_also: IANA is a topic, not a technology

## RFC4359 (2006) The Use of RSA/SHA-1 Signatures within Encapsulating Security Payload (ESP) and Authentication Header (AH)

ESP, RSA, multicast security → ESP, RSA, multicast security, SHA

The document specifies RSA/SHA-1 signatures as an ESP/AH authentication transform, so under the algorithm-choice ruling it is about ESP, RSA and SHA-1 (it mandates SHA-1 as the hash). Multicast security stays as the motivating use case. GDOI, IKE and HMAC are only mentioned.

- add **SHA** (secondary): Under the algorithm-choice ruling, the document chooses SHA-1 as the mandatory signature hash and discusses its phase-out. Quote (2. Algorithm and Mode): "SHA-1 [SHA] MUST be used as the signature hash algorithm used by the RSA digital signature algorithm."

## RFC4368 (2006) Multiprotocol Label Switching (MPLS) Label-Controlled Asynchronous Transfer Mode (ATM) and Frame-Relay Management Interface Definition

MIB, MPLS, ATM, frame relay → MIB, MPLS

The RFC defines two SMIv2 MIB modules sparsely extending the MPLS LSR MIB interface table for LC-ATM and LC-FR interfaces, so MIB and MPLS are about. ATM and Frame Relay only appear as the interface types being managed (VPI/VCI and DLCI objects imported from existing ATM and FR MIBs); they are not extended or analysed, so these are uses. SNMP is only the framework carrying the MIB.

- remove **ATM** (uses): It models VPI/VCI settings for LC-ATM interfaces using existing ATM textual conventions, without changing or analysing ATM itself. Second opinion: **keep**. The whole document is about managing LC-ATM interfaces: it defines a MIB of ATM-specific attributes (control and unlabeled VPI/VCI, VC merge, direct or VP-connected) for them. A reader browsing ATM would plausibly want it, and it is doubtful that this is mere use of ATM.
- remove **frame relay** (uses): It models DLCI ranges using the DLCI type from the existing Frame Relay MIB, without extending Frame Relay itself. Second opinion: **keep**. Half of the document, the MPLS-LC-FR-STD-MIB, defines managed objects for label-controlled Frame Relay interfaces (traffic and control DLCI ranges). That makes the LC-FR interface itself the subject, so Frame Relay readers would reasonably expect it, and it is doubtful that this is mere use.

## RFC4386 (2006) Internet X.509 Public Key Infrastructure Repository Locator Service

PKI, DNS, service discovery → PKI, service discovery

The document defines a PKIXREP SRV-based locator for PKI repositories, so it is about PKI, DNS SRV use and service discovery. DNS is only used as designed (a new SRV service label), not extended or analysed, so DNS is uses. LDAP, HTTP, OCSP and X.509 appear only as protocol prefixes or references.

- remove **DNS** (uses): It uses existing DNS SRV records per RFC 2782 in the ordinary way to publish a service location, without changing DNS itself. Second opinion: **agrees**. The document uses the existing SRV RR from RFC 2782 as designed. It defines a _PKIXREP service label and protocol prefixes, plus an IANA registry the document itself owns, and it changes nothing in DNS. PKI and service discovery tags still cover its subject.

## RFC4432 (2006) RSA Key Exchange for the Secure Shell (SSH) Transport Layer Protocol

SSH, RSA → SSH, RSA, key management, SHA

The document extends SSH's transport layer with RSA-based key-exchange methods, so SSH and RSA stay about. Each method is defined by the hash it chooses (SHA-1 or SHA-256), which makes SHA about under the algorithm-choice ruling. The key establishment itself makes key management about.

- add **key management** (secondary): The document defines a key-establishment method that produces the session keys, and key exchange is the subject of the whole document. Quote (Abstract): "This memo describes a key-exchange method for the Secure Shell (SSH) protocol based on Rivest-Shamir-Adleman (RSA) public-key encryption."
- add **SHA** (secondary): Choosing SHA-1 or SHA-256 is what distinguishes the two methods, and the security section discusses hash strength, so the algorithm choice counts as a subject. Quote (6. rsa2048-sha256): "HASH     SHA-256, as defined in [FIPS-180-2]"

## RFC4441 (2006) The IEEE 802/IETF Relationship

MIB, EAP, RADIUS, IETF process → IETF process

RFC 4441 describes the IETF/IEEE 802 liaison relationship: its procedures (liaisons, new work review, document access) and its history. It is a status/history account of that process, so IETF process is about. MIB, EAP and RADIUS are areas of cooperation it reports on and are mentions, not subjects of the document as a whole.

- remove **MIB** (mentions): MIB review and MIB history are listed areas of cooperation in a relationship report, and the document does not specify or analyse MIBs. Second opinion: **keep**. The abstract names SNMP MIBs as one of the two core areas of cooperation. Section 1.4 sets a MIB policy: IEEE 802 MIBs follow RFC 4181 and get MIB Doctor review. Appendix A.1 spends several pages on MIB development, so this is more than a passing mention.
- remove **EAP** (mentions): EAP review is one of the cooperation areas reported on, and the report adds nothing new about EAP itself. Second opinion: **keep**. Section 1.5 gives guidance on EAP: IEEE 802 should not develop its own EAP methods or key management extensions, and should ask the IETF to review. Appendix A.2 covers EAP's revision, the EAP state machine, and the lessons learned about EAP's limitations. That makes EAP a main theme, not a listed area.
- remove **RADIUS** (mentions): RADIUS attribute and VSA guidance is one reported area of the relationship, so RADIUS is mentioned and not the document's subject. Second opinion: **keep**. Section 1.6 gives guidance on RADIUS extensions: prefer the standard attribute space to VSAs, and use a uniform VSA format. Section 2 and A.2.3 analyse the weaknesses of the RADIUS specification and the 802.11F extensions, and explain the revised RADIUS IANA considerations. This is substantive material about RADIUS itself.

## RFC4473 (2006) Requirements for Internet Media Guides (IMGs)

service discovery, multicast → service discovery

The RFC is a requirements document for Internet Media Guides: delivery of media metadata to large audiences and to receivers that join sessions. That fits service discovery. Multicast is a delivery mode and a use case, not the subject, so it is a mention. The other rejected tags are cited as background or as existing mechanisms, so they stay rejected.

- remove **multicast** (mentions): Multicast is one delivery option for guide metadata. The document specifies requirements for IMGs, not for IP multicast routing or group membership. Second opinion: **agrees**. The document sets requirements for Internet Media Guide metadata delivery, and multicast is only one of the transports it allows (it also requires unicast push and pull). It says nothing about multicast routing, group membership or deployment, so a reader on the multicast page wouldn't expect it.

## RFC4509 (2006) Use of SHA-256 in DNSSEC Delegation Signer (DS) Resource Records (RRs)

DNSSEC → DNSSEC, SHA

The document extends DNSSEC DS records with a new digest type, and chooses SHA-256 over SHA-1 for DS records, including a section on SHA-1 vs SHA-256 and a mandatory-to-implement requirement. Under the ruling on algorithm choice, SHA is about; DNS is only an ancestor of DNSSEC; the IANA section is routine registration.

- add **SHA** (primary): The document chooses SHA-256 as the DS digest algorithm and discusses moving from SHA-1 to SHA-256, which the algorithm-choice ruling counts as about. Quote (6.2. SHA-1 vs. SHA-256 Considerations for DS Records): "it is believed (at the time of this writing) that SHA-256 is the better choice for use in DS records."

## RFC4513 (2006) Lightweight Directory Access Protocol (LDAP): Authentication Methods and Security Mechanisms

LDAP, SASL, TLS → LDAP, TLS, authentication

The RFC specifies LDAP's authentication methods and security mechanisms: Bind (simple and SASL), StartTLS, authorization state and mandatory-to-implement requirements. TLS is about because it fixes the server identity check and ciphersuite requirements. SASL is only the framework LDAP's profile plugs into, so it is uses, and authentication is added as the document's topic.

- remove **SASL** (uses): Section 5.2.1 supplies the profile SASL requires of any protocol that uses it, and EXTERNAL is applied as designed; this maps LDAP onto SASL rather than changing SASL. Second opinion: **keep**. The document specifies LDAP's SASL Bind method: a full section covers the SASL protocol profile, authzId forms, layer rules, the EXTERNAL mechanism and the downgrade-detection guidance in 6.4. Its abstract names the SASL Bind method and EXTERNAL as subjects, and SASL readers would be glad to find it. The first reviewer is right that the profile is one SASL itself requires. But the rest of the SASL material, including the security considerations, goes beyond using SASL as designed.
- add **authentication** (secondary): The title and abstract are about authentication methods, and Section 5 covers the Bind authentication mechanisms in detail. Quote (Abstract): "This document describes authentication methods and security mechanisms of the Lightweight Directory Access Protocol (LDAP)."

## RFC4552 (2006) Authentication/Confidentiality for OSPFv3

OSPFv3, IPsec → OSPFv3, IPsec, ESP, routing security, key management

The document profiles IPsec AH/ESP for OSPFv3 and changes OSPFv3 behaviour, such as virtual-link address selection (section 9). It also constrains IPsec for this use: mandatory manual keying, SA granularity, SPD rules and a ban on stream ciphers. Under the amended test, the IKE and rekeying discussion is about IPsec and key management, and routing security is the subject of the whole document. ESP is also profiled (mandatory support, with AH optional), so it is about.

- add **ESP** (secondary): It mandates ESP support, with AH optional, and requires ESP for confidentiality. It also restricts the ESP algorithms (no stream ciphers) and the encapsulation (no UDP encapsulation), which profiles ESP for this use. Quote (3. Authentication): "In order to provide authentication to OSPFv3, implementations MUST support ESP and MAY support AH."
- add **routing security** (primary): The whole document is about securing a routing protocol, which matches the topic directly. Quote (Abstract): "This document describes means and mechanisms to provide authentication/confidentiality to OSPFv3"
- add **key management** (secondary): Sections 7, 10 and 12 specify manual keying, the rekeying procedure and the entropy of manual keys, which is key management for this use. Quote (7. Key Management): "This specification mandates the usage of Manual Keying with current IPsec implementations."

## RFC4557 (2006) Online Certificate Status Protocol (OCSP) Support for Public Key Cryptography for Initial Authentication in Kerberos (PKINIT)

OCSP, Kerberos → Kerberos

The document defines a new Kerberos pre-authentication type (PA-PK-OCSP-RESPONSE) extending PKINIT, so it is about Kerberos. It carries OCSP responses in-band and defines no change to OCSP itself, so OCSP is uses. The document names RFC 2560 as the OCSP response format and as the source of OCSP processing.

- remove **OCSP** (uses): It carries standard OCSP responses as RFC 2560 defines them inside a Kerberos padata element, without changing OCSP or analysing it. Second opinion: **agrees**. The document defines a Kerberos padata type that carries unmodified RFC 2560 OCSP responses; it adds nothing to OCSP itself (no new fields, profile or analysis). That is ordinary use of OCSP, and the Kerberos tag already covers the document.
- note: flag: removes OCSP, the tagger's primary tag

## RFC4559 (2006) SPNEGO-based Kerberos and NTLM HTTP Authentication in Microsoft Windows

SPNEGO, HTTP authentication, Kerberos → SPNEGO, HTTP authentication

The document defines the HTTP "Negotiate" auth-scheme, which carries SPNEGO GSS-API tokens with Kerberos or NTLM chosen. SPNEGO and HTTP authentication are therefore about. Kerberos is only a mechanism the scheme runs over ("Use of Kerberos is wrapped in an HTTP auth-scheme"), so it is uses.

- remove **Kerberos** (uses): Kerberos is used as an existing mechanism via GSS-API. The document does not define, extend or analyse it. Second opinion: **keep**. The title and abstract frame the document as how MSIE and IIS use Kerberos to secure web transactions, including authentication and impersonation when Kerberos is selected. It also gives Kerberos-specific guidance, the "HTTP/hostname" principal name under the Kerberos v5 GSS-API mechanism. It mostly defines the Negotiate scheme, so removal is arguable, but a reader browsing Kerberos would expect this RFC and the case for removal is not clear.

## RFC4560 (2006) Definitions of Managed Objects for Remote Ping, Traceroute, and Lookup Operations

MIB, traceroute, performance measurement → MIB, traceroute

The RFC defines three SNMP MIB modules for remote ping, traceroute and lookup. MIB and traceroute are about; performance measurement is only a loose fit, since the document defines control and result tables and does no analysis, so it is a mention.

- remove **performance measurement** (mentions): RTT statistics are just result objects in the MIB tables; the document is about remote diagnostic tool control, not measurement methodology or metrics. Second opinion: **keep**. The MIBs control active probe tests (ping RTT min/max/average/sum-of-squares, probe counts, periodic frequency, history), and the Security section calls them "measurements controlled by the tables". That makes active measurement a real subject of the document, not just a property of it. When in doubt, keep.

## RFC4571 (2006) Framing Real-time Transport Protocol (RTP) and RTP Control Protocol (RTCP) Packets over Connection-Oriented Transport

RTP, SDP, transport mapping → RTP, transport mapping

The RFC defines a length-prefix framing for RTP/RTCP over TCP and a new SDP proto token "TCP/RTP/AVP". It is a transport mapping that specifies a new RTP binding. SDP is used (a new token in an SDP media line) rather than extended, so it is uses; TCP is used as a substrate.

- remove **SDP** (uses): It defines a new proto token for SDP media lines and applies existing COMEDIA offer/answer procedures; this is the registration and use of SDP as designed, not a change to SDP itself. Second opinion: **keep**. The abstract says the memo defines how session descriptions specify framed RTP streams. Section 4 and the IANA section define a new <proto> token "TCP/RTP/AVP" in SDP's own media-line registry and its offer/answer procedures. That is an allocation in SDP's own registry, not a registration in a registry the using protocol owns, so a reader of the SDP page would want it.

## RFC4585 (2006) Extended RTP Profile for Real-time Transport Control Protocol (RTCP)-Based Feedback (RTP/AVPF)

RTCP, SDP → RTCP

RFC 4585 defines the RTP/AVPF profile: early RTCP scheduling, new RTCP feedback packet types and formats. It also defines the SDP "rtcp-fb" and "trr-int" attributes and the RTP/AVPF profile identifier for signalling them. The SDP material is defined for use with RTP/AVPF and is ordinary SDP usage (a new attribute and a proto registration), so SDP is uses. RTCP is about, and RTP is implied.

- remove **SDP** (uses): It defines SDP attributes (rtcp-fb, trr-int) and a profile identifier, which is ordinary use of SDP's extension mechanism to signal RTP/AVPF, not a change to SDP itself. Second opinion: **agrees**. RFC 4585 is about RTCP feedback. Its SDP content (the RTP/AVPF profile identifier, rtcp-fb and trr-int attributes, and their registrations) is the ordinary extension and registration of SDP to signal this profile. It doesn't change SDP itself or learn anything new about it, so SDP is only used.

## RFC4588 (2006) RTP Retransmission Payload Format

RTP payload format, RTCP, media types, SDP, RTSP → RTP payload format, RTCP

RFC 4588 defines the RTP retransmission payload format (rtx, OSN header), so RTP payload format is about. RTCP NACK use under AVPF is specified in section 6, so RTCP is kept. SDP, media types and RTSP are carried or registered as a use of those technologies, not about them. Congestion control (section 7) is a brief note, not a subject.

- remove **media types** (uses): It makes the registrations its payload format ordinarily requires (audio/video/text/application rtx), which counts as use. Second opinion: **agrees**. The audio/video/text/application rtx registrations are the ordinary registrations a new RTP payload format needs. The document is about the payload format, not media type rules.
- remove **SDP** (uses): It maps its parameters onto SDP fmtp/rtpmap and gives examples, using SDP as designed. Second opinion: **agrees**. Section 8.6 to 8.8 only maps the payload format's parameters onto a=rtpmap and a=fmtp and gives examples that use FID grouping from RFC 3388. SDP is used as designed and is not extended.
- remove **RTSP** (uses): Section 9 only says how RTSP control is applied to sessions using retransmission; no new learning about RTSP. Second opinion: **keep**. Section 9 does more than say RTSP is used. It sets rules for how RTSP behaves with retransmission streams: aggregate control is required for session-multiplexing, PLAY and PAUSE must not affect the retransmission stream, and the stream must not be cached. This defines RTSP behaviour in a new setting, and the tagger gave it a dedicated secondary tag. When in doubt, keep.

## RFC4610 (2006) Anycast-RP Using Protocol Independent Multicast (PIM)

PIM-SM, anycast, MSDP → PIM-SM, anycast

The document extends PIM-SM's Register mechanism so Anycast-RP works without MSDP, so PIM-SM and anycast are about. MSDP is only the alternative it replaces and the external peering it may still coexist with, so it is a mention. PIM is implied by PIM-SM.

- remove **MSDP** (mentions): MSDP is the traditional solution this removes; the interaction section only notes where MSDP peering may still be needed, and nothing new is specified about MSDP. Second opinion: **keep**. The document exists to replace MSDP for Anycast-RP source discovery, and Section 5 analyses how MSDP behaves in an Anycast-PIM router: multiple RPs originating SAs, mixed peering, and why MSDP peering inside a transit domain is discouraged. That teaches something new about MSDP in this setting, so MSDP readers would want it. When in doubt, keep.

## RFC4642 (2006) Using Transport Layer Security (TLS) with Network News Transfer Protocol (NNTP)

NNTP, TLS → NNTP, TLS, transport mapping, RC4

The document extends NNTP with STARTTLS and binds NNTP to TLS, and it names a mandatory cipher suite (TLS_RSA_WITH_RC4_128_MD5), which under the algorithm-choice ruling makes RC4 a subject. SASL, X.509 and ABNF are only used or mentioned.

- add **transport mapping** (secondary): The document binds NNTP to TLS, and the taxonomy defines this tag as X-over-TLS bindings. Quote (Abstract): "allows an NNTP client and server to use Transport Layer Security (TLS)"
- add **RC4** (secondary): The document chooses RC4-based TLS_RSA_WITH_RC4_128_MD5 as the mandatory cipher suite, and the algorithm-choice ruling makes that about RC4. Quote (5. Security Considerations): "MUST implement the TLS_RSA_WITH_RC4_128_MD5 [TLS] cipher suite"

## RFC4659 (2006) BGP-MPLS IP Virtual Private Network (VPN) Extension for IPv6 VPN

L3VPN, IPv6, BGP → L3VPN

RFC 4659 extends BGP/MPLS IP VPN to IPv6, defining the VPN-IPv6 address family, NLRI and next-hop encoding, so L3VPN is about. IPv6 is only the address family it is built for, and BGP is used via MP-BGP with AFI/SAFI. The document does not extend either of them itself, so both are uses; MPLS, tunneling and IPsec are only the carrying substrate.

- remove **IPv6** (uses): It is an IPv6-specific VPN extension that uses IPv6 addresses ordinarily and does not change IPv6 itself. Second opinion: **agrees**. This is an IPv6-specific VPN protocol that uses IPv6 addresses, including global, link-local and ULA, as they were designed. It doesn't change IPv6, and Section 5 only says which address types are supported, which is not a real analysis.
- remove **BGP** (uses): It uses Multiprotocol BGP with an existing AFI/SAFI and next-hop encoding as BGP was designed, without changing BGP itself. Second opinion: **keep**. The document extends MP-BGP. It defines the VPN-IPv6 labeled address family, its NLRI encoding, next-hop encoding rules and capability use, and says its "extensions ... allow MP-BGP to propagate" IPv6 VPN routes. It also gives multi-AS BGP redistribution procedures. That goes beyond using BGP as designed, so a reader of BGP would want it.

## RFC4661 (2006) An Extensible Markup Language (XML)-Based Format for Event Notification Filtering

SIMPLE, XML, media types → SIMPLE, media types

The RFC defines the simple-filter XML format for SIP event notification filtering, a SIMPLE WG deliverable, and registers its media type. XML is only the encoding for the format it defines, so it is uses. The media type registration is about the document's own type, so it stays.

- remove **XML** (uses): It defines a data format expressed in XML with an XML schema, which is ordinary use of XML as an encoding, not a change to XML itself. Second opinion: **agrees**. The document defines a SIP-event filter format expressed in XML (schema, namespace, extensibility rules, XPath-like syntax). It uses XML in the ordinary way as an encoding and changes nothing in XML itself. Its subject is SIMPLE event filtering, which stays tagged.

## RFC4677 (2006) The Tao of IETF - A Novice's Guide to the Internet Engineering Task Force

IETF process, user guides, RFC series → IETF process, user guides

RFC 4677 is a newcomer's guide (FYI 17) to how the IETF works, so IETF process and user guides are about. Under the ruling on user guides, the RFC series section is one listed topic in a guide, so RFC series is mentions. The rejected tags stay rejected as passing topics.

- remove **RFC series** (mentions): RFCs and Internet-Drafts get a section (8) and the RFC Editor a subsection, but within a user guide these are listed topics, not the document's subject. Second opinion: **agrees**. This is a user guide to the IETF; under the ruling, subjects a user guide covers are mentions. Section 8 on RFCs and Internet-Drafts and the RFC Editor subsection are listed topics. The document as a whole is about the IETF and its process, not the RFC Series' format, style or publication.

## RFC4689 (2006) Terminology for Benchmarking Network-layer Traffic Control Mechanisms

benchmarking, Diffserv, congestion control → benchmarking

RFC 4689 is a benchmarking terminology document for DUT/SUT traffic control, so benchmarking is about. Under the ruling on terminology documents, the subjects it names (Diffserv/DSCP, congestion) are mentions: it defines measurement terms and does not specify or analyse Diffserv or congestion control themselves. Congestion is a recurring theme, but the document as a whole is about benchmarking.

- remove **Diffserv** (mentions): DSCP and PHB are used as classification examples in a benchmarking terminology; Diffserv itself is not specified or analysed. Second opinion: **keep**. The document benchmarks IP traffic control based on DSCP classification and per-hop behaviors, with an Undifferentiated Response baseline comparing diff-serv enabled against disabled. That is measuring Diffserv-style mechanisms, so Diffserv readers would want it.
- remove **congestion control** (mentions): Forwarding Congestion is defined as a measurement condition; the document does not address congestion control mechanisms themselves, and a terminology document's recurring theme counts as a mention. Second opinion: **keep**. The stated purpose is to measure how traffic-control mechanisms deal with congestion. It defines Forwarding Congestion and Congestion Management (avoidance and control) and builds the measurement vectors around congested operation, so congestion handling is central rather than incidental.

## RFC4722 (2006) Media Server Control Markup Language (MSCML) and Protocol

SIP, conferencing, MRCP, media types → conferencing, MRCP

RFC 4722 defines MSCML, a SIP-carried XML control language for media server conferencing and IVR. SIP is the carrier, so it is used rather than extended. Conferencing is the document's own subject, and MRCP is the closest fit for IVR media-resource control. The media type registration is the ordinary one MSCML needs.

- remove **SIP** (uses): MSCML payloads ride in INVITE and INFO as designed; the INFO rationale justifies the choice but does not analyse or extend SIP. Second opinion: **keep**. MSCML is a SIP-based media server control protocol. Section 3 gives a long rationale for carrying it in INVITE and INFO rather than SUBSCRIBE/NOTIFY. It also defines SIP service indicators, dialog-scoped control legs, and rules for re-INVITE and BYE behaviour. This is a SIP application and its use of SIP methods, so a reader browsing SIP would expect it. When in doubt, keep.
- remove **media types** (uses): Registering application/mediaservercontrol+xml is the ordinary registration needed by a protocol that owns its media type. Second opinion: **agrees**. The only media-type content is the ordinary registration of application/mediaservercontrol+xml, which MSCML needs for its own payload (section 12). That is the registration the protocol ordinarily requires, so the document is not about media types.
- note: flag: removes SIP, the tagger's primary tag

## RFC4738 (2006) MIKEY-RSA-R: An Additional Mode of Key Distribution in Multimedia Internet KEYing (MIKEY)

MIKEY, multicast security → MIKEY

RFC 4738 specifies a new MIKEY mode (RSA-R) and updates RFC 3830, so MIKEY is about. Multicast security is only touched: group key download is one use case, and GDOI/GSAKMP are cited for comparison. Others are used or mentioned.

- remove **multicast security** (mentions): Group key download is one use case of the mode, with GDOI/GSAKMP cited only for comparison; the document is about a MIKEY mode, not group key management. Second opinion: **keep**. The abstract says the mode "enhances the group key management support in MIKEY" through member-initiated group key download. Section 3.2 defines a dedicated group-mode message format, and the new CSB_ID general extension exists only for group mode. Section 4 compares the mode with GDOI/GSAKMP/GKDP and ties it to the MSEC group key management architecture, so a reader browsing multicast security would expect to find it.

## RFC4758 (2006) Cryptographic Token Key Initialization Protocol (CT-KIP) Version 1.0 Revision 1

key management, OTP → key management, OTP, HMAC, AES

RFC 4758 specifies CT-KIP, a protocol for provisioning secret keys into cryptographic (OTP) tokens, so key management is about. The OTP tag is only weakly supported: the OTP configuration extension (OTPFormat, OTPLength, OTPMode) is a small part, and the document provisions keys for tokens rather than defining OTP. The HMAC and AES example PRF realizations in Appendix D are the document's own algorithm choices for CT-KIP-PRF, so they count as about under the algorithm ruling.

- add **HMAC** (secondary): Appendix D.3 defines CT-KIP-PRF-SHA256 in terms of HMAC-SHA256, which is a choice of algorithm for the protocol and so counts as about under the algorithm ruling. Quote (Appendix D.3.2): "The function F is defined in terms of the HMAC construction from [9], using SHA-256 as the digest algorithm"
- add **AES** (secondary): Appendix D.2 defines CT-KIP-PRF-AES as the protocol's PRF built on AES and OMAC1, which is a choice of algorithm for the protocol and so counts as about under the algorithm ruling. Quote (Appendix D.2.2): "The function F is defined in terms of the OMAC1 construction from [10], using AES as the block cipher"

## RFC4771 (2007) Integrity Transform Carrying Roll-Over Counter for the Secure Real-time Transport Protocol (SRTP)

SRTP, MIKEY → SRTP

RFC 4771 defines a new SRTP integrity transform (RCC) that changes SRTP's packet authentication tag, so SRTP is about. MIKEY is only used to negotiate the parameters: the document registers values in MIKEY's tables, which is ordinary use of a registry owned by MIKEY, not a change to MIKEY. HMAC-SHA1 is the default SRTP transform and the document does not choose it, so HMAC is uses.

- remove **MIKEY** (uses): It registers transform and parameter values in RFC 3830's tables to negotiate RCC, which is ordinary MIKEY use and not a change to MIKEY itself. Second opinion: **agrees**. Section 4 only registers RCC transform values and parameter types in RFC 3830's existing tables so MIKEY can negotiate the transform. That is the ordinary registration that using MIKEY requires, not a change to MIKEY. The document is about the SRTP transform, and SRTP stays.

## RFC4784 (2007) Verizon Wireless Dynamic Mobile IP Key Update for cdma2000(R) Networks

cdma2000, Mobile IPv4, RADIUS, key management → cdma2000, Mobile IPv4, key management, RSA

The RFC specifies Verizon's DMU key bootstrapping for cdma2000 Mobile IP, including RSA-encrypted key payloads, RADIUS VSAs and Mobile IP VSEs. Under the algorithm ruling, section 4.1 and Table 3 choose RSA and PKCS#1 v1.5 with 1024/768/2048-bit moduli, so RSA is about. RADIUS is only a transport for new VSAs, so it becomes uses.

- remove **RADIUS** (uses): It defines vendor-specific attributes carried in RADIUS in the ordinary way; the Access-Reject usage is a vendor deployment choice, not a change to RADIUS itself. Second opinion: **keep**. The document defines three new RADIUS vendor-specific attributes (Section 8) and a flow that uses Access-Reject to carry them. It states this is inconsistent with RFC 2865 section 5.44, and the IESG note flags the incompatibility. That goes beyond ordinary use of RADIUS: it specifies RADIUS-level behaviour and extensions for AAA servers. The tagger's secondary tag is reasonable, and a reader browsing RADIUS would want to find it.
- add **RSA** (secondary): The document chooses RSA (PKCS#1 v1.5, modulus sizes, algorithm type field) for the key payload, which the algorithm-choice ruling counts as about. Quote (4.1. RSA Public Key Cryptography): "RSA public key encryption and decryption MUST be performed in accordance with RFC 3447 [9] PKCS #1: RSA Encryption Version 1.5."
- note: uses_also: 'CHAP' is not a tag

## RFC4804 (2007) Aggregation of Resource ReSerVation Protocol (RSVP) Reservations over MPLS TE/DS-TE Tunnels

RSVP, RSVP-TE, MPLS → RSVP

The document specifies RSVP aggregation over MPLS TE tunnels, modifying RFC 3175 procedures, so RSVP is about. RSVP-TE and MPLS are used as the aggregate-reservation substrate (pre-established tunnels, make-before-break), not changed or analysed, so they are uses. Rejected tags stay rejected.

- remove **RSVP-TE** (uses): TE tunnels signalled by RSVP-TE are used as designed as aggregate reservations; RSVP-TE itself is not changed or analysed. Second opinion: **keep**. The document reuses and adapts RSVP-TE/LSP-hierarchy procedures (IF_ID RSVP_HOP, no TTL check, make-before-break resizing of tunnels, tunnel mapping) and defines the head-end as Aggregator, so it modifies how RSVP-TE tunnels are used as aggregate reservations; it is more than mere use. Doubt favors keeping.
- remove **MPLS** (uses): MPLS TE tunnels are the substrate over which reservations are carried; the document does not extend MPLS itself. Second opinion: **keep**. The document specifies behaviour specific to MPLS TE/DS-TE tunnels (penultimate hop popping, label-based encapsulation, class-type mapping, head-end/tail-end roles), and the title names MPLS TE tunnels as the setting. A reader browsing MPLS would expect it, and the tagger tagged it secondary. Doubt favors keeping.

## RFC4822 (2007) RIPv2 Cryptographic Authentication

RIP, HMAC, routing security → RIP, HMAC, routing security, SHA, MD5

RFC 4822 revises RIPv2 cryptographic authentication to add the SHA family with HMAC while keeping Keyed-MD5. Under the ruling on algorithm choice, the document is about the algorithms it chooses and defines (SHA-1/256/384/512 and MD5), as well as RIP, HMAC and routing security. SNMP, UDP and generic authentication are only mentioned or used.

- add **SHA** (primary): Choosing the SHA family for RIPv2 is the document's main change, and it defines processing for SHA-1, SHA-256, SHA-384 and SHA-512. Quote (Abstract): "This document adds details of how the SHA family of hash algorithms can be used with RIPv2 Cryptographic Authentication"
- add **MD5** (secondary): It keeps Keyed-MD5, specifies its processing in its own section, and requires it for conformance, so the algorithm choice covers MD5. Quote (2.4 Keyed-MD5 Algorithm-Dependent Processing): "This section describes the algorithm-dependent processing steps applicable when the "Keyed-MD5" authentication algorithm is in use."

## RFC4823 (2007) FTP Transport for Secure Peer-to-Peer Business Data Interchange over the Internet

EDI, FTP, S/MIME, MIME → EDI, FTP

RFC 4823 is the EDIINT AS3 applicability statement for carrying EDI and other business data over FTP, with AS3-specific headers, signed MDN receipts and FTP requirements (AUTH, TLS, server interface rules). EDI and FTP stay about, since the document specifies the EDI exchange and constrains how FTP is used for it. MIME and S/MIME are used as designed (multipart/signed, pkcs7, RFC 3798 MDN), so they are uses.

- remove **S/MIME** (uses): It applies S/MIME signing and encryption as the S/MIME specifications define them, without extending them. Second opinion: **keep**. The document specifies how S/MIME is applied: it mandates multipart/signed, pkcs7-signature and pkcs7-mime structures, SHA-1/MD5 algorithm choices (MD5 acceptable but not recommended) and S/MIME certificate handling (Section 8). Under the cryptographic-algorithm ruling and the profiling test, this makes it about S/MIME, and the tagger gave it as a secondary tag.
- remove **MIME** (uses): It packages data in standard MIME structures and content types; the AS3 headers sit on top of MIME and do not change it. Second opinion: **agrees**. The document packages data in standard MIME structures and content types and adds only AS3 headers on top. It does not change MIME or its registries, so MIME is used, not the subject.

## RFC4843 (2007) An IPv6 Prefix for Overlay Routable Cryptographic Hash Identifiers (ORCHID)

addressing, HIP, IPv6 → addressing, IPv6

The document defines ORCHIDs and requests a prefix from IPv6 address space (2001:10::/28), so addressing and IPv6 are about; it allocates in IPv6's own address space. HIP is a named example context of use (HITs) but HIP is not specified here, so it is only mentioned. SHA1 is merely the hash that HIP's context chose, so it is mentioned.

- remove **HIP** (mentions): HIP HITs are the main example context, but the document neither specifies nor extends HIP and only cites it as an expected adopter. Second opinion: **agrees**. ORCHID is a generic identifier format and prefix allocation. HIP HITs are only one expected adopter (alongside Mobile IPv6 TMIs). The document doesn't specify or extend HIP, and the HIP specification chooses the context ID and hash.

## RFC4854 (2007) A Uniform Resource Name (URN) Namespace for Extensions to the Extensible Messaging and Presence Protocol (XMPP)

URN, XMPP → URN

The document registers the "xmpp" URN namespace ID, so it is about URN. XMPP is only the thing whose extension namespaces are named. The document neither changes nor analyses XMPP; it uses it only as the context for naming, which makes XMPP a mention.

- remove **XMPP** (mentions): XMPP extensions are the subject matter being named, but the document does not change, extend, profile or analyse XMPP itself. Second opinion: **keep**. The document sets up the naming scheme for XMPP extension namespaces (urn:xmpp:{ShortName}), run by the XMPP Registrar and replacing the jabber.org HTTP-URL names. That is part of how XMPP's own extension mechanism works, so XMPP readers would want it. I'm keeping it because I'm in doubt.

## RFC4869 (2007) Suite B Cryptographic Suites for IPsec

IPsec, IKE, ESP, elliptic curve → IPsec, IKE, ESP, elliptic curve, AES, ECDSA, SHA, HMAC

RFC 4869 defines IPsec cryptographic suites that choose specific algorithms for ESP and IKE (AES-GCM/GMAC, SHA-256/384, HMAC-SHA, ECP groups, ECDSA). Under the algorithm-choice ruling, those algorithms are about, so AES, SHA, HMAC and ECDSA are added. IANA is only suite-name registration, and key management is only touched on.

- add **AES** (primary): The suites are named for and choose the AES mode and key length, which the algorithm-choice ruling counts as about. Quote (3. New UI Suites): "The suite names are based on the Advanced Encryption Standard [AES] mode and AES key length specified for ESP."
- add **ECDSA** (secondary): The suites choose ECDSA-256 or ECDSA-384 as the authentication method, which is an algorithm choice. Quote (3.1. Suite "Suite-B-GCM-128"): "Authentication               ECDSA-256 [RFC4754]"
- add **SHA** (secondary): The suites choose SHA-256 or SHA-384 as the hash, which is an algorithm choice. Quote (3.1. Suite "Suite-B-GCM-128"): "Hash                         SHA-256 [FIPS-180-2] [RFC4634]"
- add **HMAC** (secondary): The suites choose HMAC-SHA-256 or HMAC-SHA-384 as the PRF and integrity algorithm, which is an algorithm choice. Quote (3.1. Suite "Suite-B-GCM-128"): "Pseudo-random function       HMAC-SHA-256 [RFC4868]"

## RFC4904 (2007) Representing Trunk Groups in tel/sip Uniform Resource Identifiers (URIs)

tel URI, SIP → tel URI

The document defines the tgrp and trunk-context parameters as an extension to the tel URI, so tel URI is about. SIP is only the carrier: the parameters go in the R-URI and Contact header and are handled as SIP already works, with no change to SIP itself, so SIP is uses.

- remove **SIP** (uses): It places the parameters in the R-URI and Contact header as SIP already defines them, and does not extend SIP itself. Second opinion: **agrees**. The document extends the tel URI (tgrp, trunk-context); SIP only carries those parameters in the R-URI and Contact header, as it already defines. The UAC, UAS and proxy sections just say where to place the parameters. They add no new SIP header, method or behaviour, so SIP is used, not extended.

## RFC4924 (2007) Reflections on Internet Transparency

internet architecture, NAT, QoS, DNS, IPv6 → internet architecture, NAT

The RFC is an IAB reflection on Internet transparency and the end-to-end principle, so internet architecture is the subject. NAT, QoS, DNS, and IPv6 are each a section on one way transparency is lost. The text mostly reports what earlier RFCs said and lists transparency barriers, so these are mentions. The ALG discussion is the one real analysis of NAT: it concludes that ALGs are inherently a barrier, so NAT stays about.

- remove **QoS** (mentions): Section 2.2 is one item in a list of transparency barriers, and the document does not take QoS itself as its subject. Second opinion: **keep**. Section 2.2 is a dedicated analysis of how QoS mechanisms (default/lower-effort vs AF/EF classes, authenticated RSVP) affect transparency, so it teaches something new about QoS behaviour. That meets the ruling on real analysis of an interaction.
- remove **DNS** (mentions): Section 2.5 recalls the unique root argument from RFC 2826 and notes resolver answer rewriting; DNS is one item in the list of barriers. Second opinion: **keep**. Section 2.5 has two subsections on DNS: the unique root, and resolvers rewriting answers, which breaks DNSSEC validation. This is analysis of how DNS behaves and fails in this setting, not just use of DNS.
- remove **IPv6** (mentions): Section 2.4 is a short list item about IPv6 address restrictions and does not analyse IPv6 itself. Second opinion: **keep**. Section 2.4 and its two subsections analyse IPv6 address allocation (/48 vs /64, prefix delegation) and the gaps in IKEv2's IPv6 address assignment. It also notes the risk of NAT for IPv6. That is substantive analysis about IPv6, not a passing list item.

## RFC4939 (2007) Definitions of Managed Objects for iSNS (Internet Storage Name Service)

MIB, iSCSI, iFCP → MIB

RFC 4939 defines the ISNS-MIB module for monitoring iSNS servers, so MIB is about. iSCSI and iFCP are the storage protocols whose registered objects the MIB models; the document only describes their registered nodes and ports as managed objects and does not specify or analyse them. Both are therefore mentions.

- remove **iSCSI** (mentions): iSCSI nodes and portal groups appear as registered objects in managed-object tables; the document neither specifies nor analyses iSCSI. Second opinion: **keep**. The MIB has a dedicated iSCSI server compliance statement and iSCSI-specific object groups: control nodes, DD membership, node types, SCN types, portal group tags and authentication methods. The abstract names iSCSI storage as the purpose, and there is no iSNS tag, so iSCSI readers would reasonably want it.
- remove **iFCP** (mentions): iFCP FC nodes and ports appear as registered objects in managed-object tables; the document neither specifies nor analyses iFCP. Second opinion: **keep**. The MIB has a dedicated iFCP server compliance statement and iFCP object groups: FC port and node tables, iFCP SCN types and FC control nodes. The abstract names iFCP storage as the purpose, and there is no iSNS tag, so iFCP readers would reasonably want it.

## RFC4948 (2007) Report from the IAB workshop on Unwanted Traffic March 9-10, 2006

DDoS, spam, operational security → DDoS, spam, operational security, workshop reports

RFC 4948 is an IAB workshop report on unwanted traffic. It is a workshop report, so the subjects it lists are mentions. Only the workshop's own subject is about, and that is DDoS, spam and operator security practice. It also names "workshop reports" as the document type, which makes that tag about. BGP, DNS, IRC, IDS and routing security appear only as items in the report.

- add **workshop reports** (primary): The document is an IAB workshop report, so the workshop-report topic is the document as a whole. Quote (Abstract): "This document reports the outcome of a workshop held by the Internet Architecture Board (IAB) on Unwanted Internet Traffic."

## RFC4967 (2007) Dial String Parameter for the Session Initiation Protocol Uniform Resource Identifier

SIP, tel URI → SIP

RFC 4967 extends the SIP/SIPS URI with a new user-parameter value, so SIP is about. It reuses the tel URI's phone-context and visual-separator syntax as defined by RFC 3966, which is use of tel URI rather than a change or analysis of it, so tel URI is uses.

- remove **tel URI** (uses): It only reuses RFC 3966's phone-context and visual-separator syntax and may translate to tel URIs; it does not change or analyse the tel URI. Second opinion: **agrees**. The RFC defines a new user=dialstring value for SIP/SIPS URIs. It only borrows RFC 3966's phone-context and visual-separator syntax, and it only says a proxy may translate a dial string to a tel URI. It does not change, extend or analyse the tel URI, so this is use of it as a component.

## RFC4972 (2007) Routing Extensions for Discovery of Multiprotocol (MPLS) Label Switch Router (LSR) Traffic Engineering (TE) Mesh Membership

traffic engineering, OSPF, IS-IS, MPLS → traffic engineering, OSPF, IS-IS, OSPFv3

The document defines new OSPF TLVs and IS-IS sub-TLVs for advertising TE mesh-group membership, so OSPF, IS-IS and traffic engineering are about. MPLS is the deployment context for the mesh of TE LSPs, and the document extends only the IGPs; it uses MPLS TE, so MPLS is uses. OSPFv3 is dealt with in section 5.1, which defines the Router Information LSA flooding scopes for OSPFv3, so it is about.

- remove **MPLS** (uses): MPLS LSRs and TE LSPs are the context, but the document extends only OSPF and IS-IS and leaves LSP creation out of scope. Second opinion: **keep**. The document defines the TE mesh-group concept and its join/leave procedures for MPLS TE LSR meshes, addressing how MPLS TE is deployed (title and abstract). An MPLS reader would expect it, and the doubt favours keeping the tag even though the encoding is in OSPF and IS-IS.
- add **OSPFv3** (secondary): Section 5.1 gives OSPFv3-specific procedures: a new Router Information LSA and S1/S2 flooding scope bits, which extend OSPFv3. Quote (5.1 OSPF): "within a new LSA (Router Information LSA) for OSPFv3 [RFC2740]"

## RFC4979 (2007) IANA Registration for Enumservice 'XMPP'

ENUM, XMPP → ENUM

The document registers the XMPP Enumservice in ENUM's own registry, so it extends ENUM and is about ENUM. XMPP is only the thing the Enumservice points at. The document gives xmpp URIs for E.164 numbers in NAPTR records and rules on the authority component, but it adds nothing to XMPP itself, so XMPP is uses. I judged it as a use, though a reader browsing XMPP might expect to find it there.

- remove **XMPP** (uses): It only names XMPP entities as the targets of the Enumservice and gives rules for xmpp URIs in NAPTR records, without changing or analysing XMPP. Second opinion: **agrees**. The document registers an ENUM Enumservice in ENUM's own registry (RFC 3761 template, NAPTR example). XMPP entities are only the target of the xmpp URIs, and the authority-component and IRI-to-URI rules are ENUM-side constraints. XMPP itself is not changed or analysed, so this is the ENUM-about, XMPP-uses pattern.
- note: uses_also: NAT: possible quote error

## RFC4984 (2007) Report from the IAB Workshop on Routing and Addressing

routing architecture, multihoming, Shim6, traffic engineering → routing architecture, workshop reports

RFC 4984 is a workshop report on routing scalability and locator/identifier overloading. Under ruling 3, subjects it surveys (multihoming, SHIM6, TE, BGP, IPv6) are mentions; only the workshop's own subject, routing architecture, is about. The workshop reports tag is the document type and is about.

- remove **multihoming** (mentions): Multihoming is a surveyed driver of table growth and evaluated approach in a workshop report, so it is a mention. Second opinion: **keep**. Multihoming is the workshop's central theme, not just one listed subject. The report names scalable multihoming as the top takeaway and analyses how it drives DFZ growth (3.1.2, 7.2.2). It evaluates MULTI6, SHIM6 and GSE as multihoming solutions. That is real analysis, which the second ruling counts as about.
- remove **Shim6** (mentions): SHIM6 gets a section of pros and cons, but as one of the approaches reviewed in a workshop report it is a mention. Second opinion: **agrees**. This is a workshop report that reviews SHIM6 as one of several approaches. Under the third ruling, subjects a workshop report lists are mentions, even with their own section (6.2). SHIM6 is not the workshop's own subject, so it is a mention.
- remove **traffic engineering** (mentions): TE is a recurring theme and a criterion in the report, but it is a listed subject and so a mention. Second opinion: **keep**. Traffic engineering is more than a listed subject. The report analyses inter-domain TE by prefix de-aggregation (3.1.3, 7.2.3, 7.3.2). It treats TE as a driver of routing table growth and a solution criterion, and it argues TE conflicts with table-size control. That is a real analysis of TE, so it is about.
- add **workshop reports** (secondary): The document is itself a report from an IAB workshop, and this tag is for exactly that document type. Quote (Abstract): "This document reports the outcome of the Routing and Addressing Workshop that was held by the Internet Architecture Board (IAB)"

## RFC4985 (2007) Internet X.509 Public Key Infrastructure Subject Alternative Name for Expression of Service Name

X.509, DNS, IDN → X.509, IDN

The RFC defines a new X.509 SubjectAltName otherName form (SRVName), with its OID, ASN.1 and name constraints rules, so X.509 is about. It builds on the DNS SRV RR but only reuses its service and domain components, so DNS is uses. The IDN section specifies a conversion procedure (ToASCII/ToUnicode with specific flags) for the name form, which is about IDN.

- remove **DNS** (uses): It reuses the service and name components of the SRV RR as defined in RFC 2782 and defines nothing new in DNS itself. Second opinion: **keep**. The document defines a new name form (SRVName) that binds a certificate to the service and domain components of a DNS SRV RR, and it addresses authenticating DNS SRV-based service discovery (name constraints, SRV matching, the SRV-based security considerations). Readers of DNS and SRV material would want it, so it is more than plain use of DNS; when in doubt, keep.

## RFC4990 (2007) Use of Addresses in Generalized Multiprotocol Label Switching (GMPLS) Networks

GMPLS, MIB → GMPLS, MIB, RSVP-TE

The RFC clarifies address and identifier use in GMPLS signalling and routing fields, with extensive RSVP-TE object guidance (Sections 4.2, 5.2, 6) and a section on IPv6 endpoints in the TE MIB modules. RSVP-TE is added as about because the document constrains how its fields are interpreted; OSPF, IS-IS and IPv6 are only used or mentioned.

- add **RSVP-TE** (secondary): Large parts of the document constrain and clarify how addresses in RSVP-TE objects (Session, Sender Template, ERO, RRO, IF_ID RSVP_HOP) are interpreted and set. Quote (1. Introduction): "describes how to interpret address and identifier fields within GMPLS protocols (RSVP-TE [RFC3473], GMPLS OSPF [RFC4203], and GMPLS ISIS [RFC4205])"
- note: uses_also: tunneling is a topic, not a technology

## RFC5022 (2007) Media Server Control Markup Language (MSCML) and Protocol

conferencing, SIP, MRCP → conferencing

RFC 5022 defines MSCML, an XML markup carried in SIP INVITE/INFO for conference control and IVR, so conferencing is about. SIP is only the carrier, so it is uses. MRCP is a different protocol, so it is mentions. The XML, SDP, HTTP, media type and fax tags are rejected as uses, mentions or implied.

- remove **SIP** (uses): MSCML payloads ride in standard SIP INVITE and INFO as designed; SIP itself is not extended or changed. Second opinion: **agrees**. MSCML bodies ride in standard SIP INVITE and INFO as designed (Section 3 covers how they are carried, service indicators, 415 and re-INVITE handling), and SIP itself is not changed or extended. This is a media server control protocol that uses SIP as its substrate.
- remove **MRCP** (mentions): MRCP is never named in the text; MSCML is a separate IVR control protocol, so the tag is only a loose comparison. Second opinion: **agrees**. MRCP is never named in the text. MSCML is a separate SIP-based IVR and conference control protocol, so the only link to MRCP is a loose functional comparison.

## RFC5026 (2007) Mobile IPv6 Bootstrapping in Split Scenario

Mobile IPv6, DNS, DNS update, IKE → Mobile IPv6, IKE

The RFC is about Mobile IPv6 bootstrapping: it defines a new DNS Update mobility option, the MIP6_HOME_PREFIX IKEv2 attribute and the USE_ASSIGNED_HoA notify, so Mobile IPv6 stays about. DNS is used for AAAA/SRV lookup and the new SRV name is a use of an existing record type. DNS update is used by the HA as RFC 2136 specifies. IKE is extended with a new attribute and notify, so it is about.

- remove **DNS** (uses): HA discovery uses ordinary AAAA and SRV lookups per RFC 2782; the document uses DNS as designed. Second opinion: **agrees**. HA discovery uses ordinary AAAA lookups and an SRV query under RFC 2782, with the service name "mip6" and protocol "ipv6". That is DNS used as designed. Nothing in DNS itself changes.
- remove **DNS update** (uses): The HA performs standard RFC 2136 dynamic updates; the new mobility option is a Mobile IPv6 extension, not a change to DNS update. Second opinion: **agrees**. The HA sends standard RFC 2136 dynamic updates, secured with TSIG/TKEY or DNSSEC. The DNS Update option and its status codes are Mobile IPv6 mobility-option extensions, not changes to DNS update. The Section 9.5 security discussion covers the document's own use of it.

## RFC5044 (2007) Marker PDU Aligned Framing for TCP Specification

TCP, RDMA, CRC → TCP, CRC

RFC 5044 specifies MPA, a framing adaptation layer between TCP and DDP, with its own FPDU, Marker and startup formats. TCP is kept as about because the document defines optimized MPA-aware TCP behaviour and analyses MPA over TCP (Appendices A and B). RDMA is only the RDDP suite context, and CRC32c is a choice made by reference to iSCSI.

- remove **RDMA** (mentions): RDMA is the suite context; MPA is a framing layer for DDP, and RDMA appears in Private Data motivation and Appendix C interoperability without the document defining RDMA. Second opinion: **agrees**. MPA is a framing layer between TCP and DDP and is specified in terms of DDP's needs. RDMA appears only as context: Private Data motivation, the Protection Domain glossary entry, and the Appendix C RDMAC/IETF RNIC interoperability. The document doesn't define or extend RDMA itself. A reader on the RDMA page would find it only marginally relevant.

## RFC5058 (2007) Explicit Multicast (Xcast) Concepts and Options

multicast, tunneling → multicast

RFC 5058 defines Xcast, a new multicast forwarding scheme, so multicast is about. Tunneling is used only as a deployment mechanism for Xcast (Section 11), not changed or analysed as a subject, so it is uses. The rejected tags are comparisons, brief mentions or uses of the technology.

- remove **tunneling** (uses): Ordinary and semi-permeable tunnels carry Xcast packets for deployment; this is use of IP-in-IP tunnelling, not a change to or analysis of it. Second opinion: **agrees**. Xcast only uses ordinary IP-in-IP tunnels (Section 11.1) to carry its packets for gradual deployment. The semi-permeable tunnelling in 11.3 is an Xcast6 hop-by-hop option, which is Xcast's own mechanism. The document is about Xcast multicast, not tunnelling, so a reader on the tunneling page wouldn't expect it.

## RFC5105 (2007) ENUM Validation Token Format Definition

ENUM, XML signatures, XML → ENUM, XML signatures, RSA

The RFC defines the ENUM Validation Token, a new XML format signed with XML-DSIG, so ENUM is about. It profiles XML-DSIG: enveloped mode, exclusive canonicalization, mandatory algorithms and key sizes, and the checks a registry must make. That keeps XML signatures about. It also chooses RSA-SHA1 and RSA-SHA256 for the signature, which makes RSA about under the algorithm-choice ruling. XML is only used to express the token, so it is uses.

- remove **XML** (uses): The token is encoded in XML and defined with XML schemas and namespaces, which is ordinary use of XML as a data encoding. Second opinion: **agrees**. The token is simply encoded in XML with schemas and namespaces registered as the use requires; the document doesn't extend or define XML itself, so this is ordinary use of XML as a data encoding.
- add **RSA** (secondary): Section 3 chooses the algorithms: validation entities must support RSA-SHA1 and RSA-SHA256 and RSA key sizes of 1024 and 2048 bits. Under the ruling that algorithm choice is a subject, RSA is about. Quote (3. Digital Signature): "MUST support RSA-SHA1 and RSA-SHA256 [5], MUST support RSA key sizes of 1024 and 2048 bits"
- note: uses_also: media types: possible quote error

## RFC5110 (2008) Overview of the Internet Multicast Routing Architecture

multicast, PIM-SM, MSDP, MOSPF, SSM, IGMP, PIM → multicast, MOSPF

RFC 5110 is an overview/survey of the deployed multicast routing architecture. Under the survey ruling only the document's overall subject, multicast, is about; the protocols it catalogues are mentions. The exception is MOSPF, which the memo itself reclassifies to Historic, so it is kept.

- remove **PIM-SM** (mentions): One protocol surveyed in an overview; the document does not specify or change it. Second opinion: **agrees**. RFC 5110 is a survey of deployed multicast routing architectures, and PIM-SM is one surveyed protocol that it points to RFC 4601 for. Ruling 3 treats subjects listed in a survey as mentions. The document as a whole is about multicast, which stays tagged.
- remove **MSDP** (mentions): Described as one source-discovery option in the survey; the document does not specify or change it. Second opinion: **agrees**. MSDP gets a short subsection as one source-discovery option and as an anycast-RP method, with RFC 3618 cited as its specification. The document does not define or change it. Under the survey ruling it is a mention.
- remove **SSM** (mentions): One of the source discovery models listed in the survey. Second opinion: **agrees**. SSM appears as one of several source-discovery models, with RFC 4607 cited. The document adds nothing new about it, so under the survey ruling it is a mention.
- remove **IGMP** (mentions): Host signalling is a surveyed section, but IGMP is only a listed subject of an overview. Second opinion: **agrees**. IGMP appears in the host-interaction and flooding-reduction sections as one surveyed mechanism. The document does not analyse or extend it, so under the survey ruling it is a mention.
- remove **PIM** (mentions): The PIM variants are catalogued in the overview; the document does not define or change PIM. Second opinion: **agrees**. The PIM variants (PIM-DM, BIDIR-PIM, BSR) are catalogued in the overview with pointers to their own specifications. The document does not define or change PIM, so under the survey ruling it is a mention.

## RFC5112 (2008) The Presence-Specific Static Dictionary for Signaling Compression (Sigcomp)

SigComp, PIDF → SigComp

The document defines a SigComp static dictionary and its state item (Section 4, STATE-ACCESS), so it is about SigComp. The dictionary strings are drawn from PIDF and its extensions, but the document only catalogues them and does not define or change PIDF, so PIDF is mentioned. The other rejected tags are used or only mentioned.

- remove **PIDF** (mentions): PIDF and its extensions are only the source of the dictionary strings listed in Appendix A, which is a catalogue of strings. The document does not define or change PIDF. Second opinion: **keep**. The dictionary is built from PIDF and its extensions (RPID, CIPID, timed status, partial PIDF, and others). The document is a compression aid for presence documents, so a reader browsing PIDF would expect it. Appendix A is the informative source list. The normative dictionary in Section 4 is the document's main content and is PIDF-specific. I'm keeping the tag because I'm not confident it is only a mention.

## RFC5124 (2008) Extended Secure RTP Profile for Real-time Transport Control Protocol (RTCP)-Based Feedback (RTP/SAVPF)

SRTP, RTCP, SDP → SRTP, RTCP

The RFC defines the RTP/SAVPF profile, combining SAVP and AVPF, with packet rules, the SDP proto registration and interworking. SRTP and RTCP are what the profile itself combines and constrains (e.g. avg_rtcp_size), so they stay about. SDP is mainly used to negotiate and register the profile name, and RTP is the implied parent.

- remove **SDP** (uses): SDP is used to negotiate and name the profile and to register the proto value in the way SDP is designed to be used; nothing new is defined for SDP itself beyond that ordinary registration. Second opinion: **keep**. The document has a whole "SDP Definitions" section: it defines the RTP/SAVPF proto, sets offer/answer and RTSP/SAP negotiation rules for it, and registers it in SDP's own "proto" registry. That is an allocation in SDP's registry and a definition of how SDP describes and negotiates the profile. A reader browsing SDP would expect to find it, so it is not mere use.

## RFC5129 (2008) Explicit Congestion Marking in MPLS

ECN, MPLS, PCN, Diffserv → ECN, MPLS

The RFC specifies how ECN marking is encoded in the MPLS EXP field, which makes it about ECN and MPLS. The PCN appendix extends that same marking to PCN and is only illustrative, so PCN is a mention. Diffserv is the existing MPLS encoding that the design has to coexist with. It is used and constrained, not changed or analysed.

- remove **PCN** (mentions): PCN appears only in an illustrative appendix and an example use. The appendix says it may be safely ignored and that PCN details are still under development elsewhere. Second opinion: **agrees**. PCN appears only in an illustrative example (9.4) and Appendix A, which says it may be safely ignored, is for illustration only, and defers PCN details to another document. The document is about ECN in MPLS, so PCN is a mention.
- remove **Diffserv** (uses): It works within RFC 3270 E-LSP/L-LSP PHB encodings and tunnelling models without changing Diffserv itself. Second opinion: **keep**. Diffserv is constrained throughout: E-LSP/L-LSP codepoint allocation in EXP, the Diffserv domain boundary rewrite (4.4), the tunnelling models (4.7), and coexistence with E-LSPs (9.2, Section 6). This defines how ECN codepoints share EXP space with Diffserv PHB encodings, so Diffserv-in-MPLS readers would want it. When in doubt, keep.

## RFC5164 (2008) Mobility Services Transport: Problem Statement

IP mobility, transport → transport

The document is a problem statement for a generic transport for mobility (MIH handover) signalling, so transport is the subject. Its tie to IP mobility is only that these services complement Mobile IP and the like (Introduction), so IP mobility is a mention. The rejected tags are cited only in passing or as options left open.

- remove **IP mobility** (mentions): IP mobility mechanisms are only named as complementary to the handover services, and the document neither changes nor analyses them. Second opinion: **keep**. The document is about the transport for IP handover-support signalling (MIH Mobility Services) from the MIPSHOP working group. Handover in heterogeneous networks is the IP mobility topic itself, not something the document merely touches, and the tagger made it the primary tag. A reader browsing IP mobility would expect to find it.
- note: flag: removes IP mobility, the tagger's primary tag

## RFC5172 (2008) Negotiation for IPv6 Datagram Compression Using IPv6 Control Protocol

PPP, IPHC, ROHC → PPP

The document defines a new IPV6CP configuration option for PPP to negotiate IPv6 datagram compression, so it is about PPP. IPHC and ROHC appear only as two assigned values of the option's protocol field (Section 2.1), so they are mentions. The document does not specify or profile either.

- remove **IPHC** (mentions): IPHC is only named as one protocol value (0061) the option can carry; the document doesn't specify or profile it. Second opinion: **agrees**. The IPv6-Compression-Protocol option is generic. IPHC appears only as one already-assigned value (0061, defined in RFC 2507/3544), and the document adds nothing to IPHC itself.
- remove **ROHC** (mentions): ROHC is only named as another assigned value (0003) for the option field; nothing about ROHC itself is specified. Second opinion: **agrees**. ROHC is named only as another pre-assigned value (0003, defined in RFC 3241). The document specifies the negotiation option, not anything about ROHC.

## RFC5186 (2008) Internet Group Management Protocol Version 3 (IGMPv3) / Multicast Listener Discovery Version 2 (MLDv2) and Multicast Routing Protocol Interaction

IGMP, MLD, PIM-SM, PIM, MOSPF, SSM → IGMP, MLD, PIM-SM, PIM

The document specifies how multicast routing protocols (DVMRP, MOSPF, PIM-DM, PIM-SM, PIM-SSM) must react to IGMPv3/MLDv2 source-filter state. It is about IGMP, MLD and PIM-SM interaction; MOSPF gets a short section saying nothing changes beyond forwarding state, and SSM behaviour is explicitly deferred to RFC 4601.

- remove **MOSPF** (mentions): The MOSPF section only says source filters affect forwarding state building, so MOSPF is covered in passing and nothing new is specified for it. Second opinion: **keep**. Section 4 sets out how MOSPF treats IGMPv3/MLDv2 source-filter information. Source filters affect only forwarding-state building, because group-membership-LSAs are flooded. That defines MOSPF's behaviour in a new setting, in a document about routing protocols' interaction with group management. It is not a survey, and the case for removal is doubtful.
- remove **SSM** (mentions): Section 7 says the SSM interaction is not defined here but in RFC 4601, so SSM is named without being specified. Second opinion: **agrees**. Section 7 says the PIM-SSM interaction is "not defined in this document, but rather in [PIMSM]". SSM appears only as the range excluded from ASM behaviour and as a passing remark about adoption. Nothing is specified or learnt about SSM itself.

## RFC5188 (2008) RTP Payload Format for the Enhanced Variable Rate Wideband Codec (EVRC-WB) and the Media Subtype Updates for EVRC-B Codec

RTP payload format, media types, SDP → RTP payload format, media types

The document defines RTP payload formats for EVRC-WB and updates EVRC-B media types, so RTP payload format is about, and the codec tag is the parent that the payload format tag already covers. Media types are registered and updated here, so they are about. SDP is only used to carry the parameters (mapping, offer/answer examples) in the ordinary way, so it is uses.

- remove **SDP** (uses): It maps media type parameters into SDP fmtp and gives offer/answer rules for them, which is ordinary use of SDP and not a change to SDP itself. Second opinion: **agrees**. The document defines new media type parameters and maps them into SDP a=fmtp, with offer/answer and declarative rules. That is ordinary use of SDP and offer/answer as designed. It adds no SDP attribute or extension of its own, so it is not about SDP.

## RFC5198 (2008) Unicode Format for Network Interchange

Unicode, UTF-8, Telnet → Unicode, UTF-8

RFC 5198 defines Net-Unicode, a Unicode text interchange format with NFC normalization, CRLF line endings and Unicode version rules (Sections 2-5). Unicode is about; it also chooses and profiles UTF-8 (no BOM, untagged UTF-8 treated as UTF-8), so UTF-8 stays. Telnet is not the subject: the NVT revision is background, so it is mentioned. ASCII is the baseline being replaced.

- remove **Telnet** (mentions): Telnet's NVT is historical context and a possible future option; the document does not change Telnet itself, so it is not about Telnet despite the 'Updates: 854' header. Second opinion: **keep**. The document formally updates RFC 854 (Telnet). Section 2 and Appendix B revise the NVT definition, deprecating control characters and clarifying CR/LF/NUL handling and IAC interaction with UTF-8. That changes Telnet's own NVT text format, so it is about Telnet. The first reviewer is wrong to treat Telnet as only historical context.

## RFC5202 (2008) Using the Encapsulating Security Payload (ESP) Transport Format with the Host Identity Protocol (HIP)

HIP, ESP → HIP, ESP, AES

The document extends HIP with ESP_INFO and ESP_TRANSFORM parameters and UPDATE-based rekeying, so HIP is about. It also specifies how ESP is used with HIP: SPI semantics, BEET mode and KEYMAT-derived keys, so ESP is about. Under the algorithm-choice ruling, it mandates AES-CBC with HMAC-SHA1 (section 3.3.5), so AES is about as a secondary subject.

- add **AES** (secondary): The document chooses AES-CBC as a mandatory transform and defines the AES key size for KEYMAT drawing, so algorithm choice makes AES a subject. Quote (3.3.5. Supported Transforms): "All HIP implementations MUST support AES-CBC [RFC3602] and HMAC-SHA-1-96 [RFC2404]."

## RFC5221 (2008) Requirements for Address Selection Mechanisms

addressing, IPv6 → addressing

The document sets requirements for host address-selection mechanisms that work alongside RFC 3484 (the Abstract and Introduction say so), so addressing is about. It treats IPv6 as the setting, and it does not change IPv6's own specification. IPv6 is therefore uses. Multihoming, DHCP, IPsec and the sockets API are only context, a compatibility requirement, or an example.

- remove **IPv6** (uses): RFC 3484 address selection is applied to IPv6 hosts, but the document sets requirements for a selection mechanism and does not change or specify IPv6 itself. Second opinion: **agrees**. The document sets requirements for an address-selection mechanism that works alongside RFC 3484. It doesn't change, extend or specify IPv6. It only applies to IPv6 hosts, so it uses IPv6. The addressing tag stays as the primary tag.

## RFC5245 (2010) Interactive Connectivity Establishment (ICE): A Protocol for Network Address Translator (NAT) Traversal for Offer/Answer Protocols

ICE, SDP, STUN, SIP → ICE, SDP, STUN

RFC 5245 specifies ICE itself, with new SDP attributes, new STUN attributes and an error code, and a SIP usage section. ICE and STUN stay about. SDP is about because the document defines seven SDP attributes and registers them. SIP is only a use of ICE (Section 12 says how ICE works with SIP), so it is uses. TURN, RTP, NAT and IPv6 are substrate or motivation.

- remove **SIP** (uses): Section 12 describes how ICE is used with SIP (latency, PRACK, forking, preconditions), but it does not change or extend SIP, and ICE is not SIP-specific. Second opinion: **agrees**. ICE is for any offer/answer protocol and the document says it is not intended for NAT traversal for SIP. Section 12 only describes how ICE is used with SIP (latency, PRACK, forking, preconditions), and the document does not extend or change SIP. The one SIP-side item, the option tag, is defined in RFC 5768. SIP is a use here, not the subject.

## RFC5251 (2008) Layer 1 VPN Basic Mode

L1VPN, GMPLS → L1VPN

RFC 5251 specifies the L1VPN Basic Mode service: port identifiers, Port Information Tables and CE-PE signalling procedures. It builds this on GMPLS RSVP-TE as designed ("GMPLS routing and signaling are used without extensions"), so GMPLS and RSVP-TE are uses. The document is about L1VPN.

- remove **GMPLS** (uses): GMPLS signalling and the RFC 4208 overlay model are used as designed as the substrate for the VPN service, without extending GMPLS. Second opinion: **keep**. The document is more than a plain user of GMPLS. Its abstract promises "signaling extensions for the L1VPN BM", and it specifies GMPLS RSVP-TE procedures at the PE: address shuffling between customer and provider realms, stitched or nested sessions, ERO handling, and Notify and segment-recovery handling. That defines how GMPLS signaling behaves in the overlay VPN setting, and a reader browsing GMPLS would plausibly want it. The text also says GMPLS is used "without extensions", so this is a close call, and I'm keeping the tag because of the doubt.

## RFC5263 (2008) Session Initiation Protocol (SIP) Extension for Partial Notification of Presence Information

SIMPLE, PIDF → SIMPLE

The document extends the SIP presence event package with partial notifications, negotiated via Accept and carried as pidf-diff in NOTIFY, so SIMPLE is about. The PIDF diff format is defined in RFC 5262, and this document only applies it (build and apply add/replace/remove), so PIDF is uses.

- remove **PIDF** (uses): The partial PIDF format is defined in RFC 5262; this document only builds and applies those documents as specified there. Second opinion: **keep**. The document's core is how partial PIDF documents (pidf-full/pidf-diff with add/replace/remove) are negotiated, versioned and applied on the watcher side. A reader on the PIDF page would want it, though the format itself is defined in RFC 5262. It is borderline, so I keep the tag.
- note: uses_also: SDP: possible quote error

## RFC5265 (2008) Mobile IPv4 Traversal across IPsec-Based VPN Gateways

Mobile IPv4, IPsec, VPN → Mobile IPv4, IPsec

The RFC is an applicability statement and specification for combining Mobile IPv4 with IPsec VPNs, including a new MIPv4 extension (TNC) and a Section 1.7/5/6.2 analysis of IPsec's lack of mobility. Mobile IPv4 and IPsec stay about; VPN is an IPsec remote-access VPN, so it is only used or implied, not provider VPN.

- remove **VPN** (uses): The taxonomy tag means provider-provisioned VPNs; the document explicitly concerns IPsec remote-access VPNs, which it uses as the deployment context without being about VPN technology as tagged. Second opinion: **agrees**. The taxonomy's VPN tag is provider-provisioned VPNs (L3VPN/L2VPN etc.). Section 1.2 limits this RFC to IPsec-based remote-access VPNs and other VPN types are out of scope. It does not define, extend or analyse provider VPN technology. The IPsec tag already covers the IPsec side.

## RFC5269 (2008) Distributing a Symmetric Fast Mobile IPv6 (FMIPv6) Handover Key Using SEcure Neighbor Discovery (SEND)

Mobile IPv6, SEND → Mobile IPv6, neighbor discovery, RSA, key management

The document extends FMIPv6 with a handover-key provisioning exchange, defining two new ND options and an RSA-encrypted key. It relies on SEND as designed (CGA, signature, nonce), so SEND is uses. The new ND options (types 27/28 in the ND option registry), the RSAES-PKCS1-v1_5 algorithm choice and the key provisioning itself are about their subjects.

- remove **SEND** (uses): It requires SEND protection on RtSolPr/PrRtAdv exactly as RFC 3971 specifies, without changing or profiling SEND itself. Second opinion: **agrees**. The document is about FMIPv6 handover key provisioning. It requires RFC 3971 SEND (CGA, signature, nonce) on RtSolPr/PrRtAdv exactly as SEND specifies, and it doesn't extend or profile SEND. Its two new options are generic Neighbor Discovery options, so this is use of SEND, not a subject.
- add **neighbor discovery** (secondary): It defines two new IPv6 Neighbor Discovery options and gets type codes in the ND option registry. Quote (4.1. Handover Key Request Option): "The Handover Key Request Option is a standard IPv6 Neighbor Discovery [RFC4861] option in TLV format."
- add **RSA** (secondary): It chooses RSA (same algorithm as SEND, RSAES-PKCS1-v1_5) to encrypt the handover key, and an algorithm choice counts as about. Quote (4.2. Handover Key Reply Option): "using the RSAES-PKCS1-v1_5 format [RFC3447]"
- add **key management** (primary): Provisioning a shared handover key from AR to MN is the central subject of the document. Quote (Abstract): "a method for provisioning a shared key from the Access Router to the Mobile Node is defined"
- note: flag: removes SEND, the tagger's primary tag

## RFC5274 (2008) Certificate Management Messages over CMS (CMC): Compliance Requirements

PKI, CMS → PKI, CMS, AES, PBKDF2, HMAC, RSA

The document is a compliance profile for CMC, and section 4.1 chooses the cryptographic algorithms for CMS content and for the CMC controls. Under the algorithm-choice ruling, AES, RSA, HMAC and PBKDF2 are therefore about. HTTP is only the mandated transport, defined in CMC-TRANS, so it is uses. X.509 is not profiled here.

- add **AES** (secondary): The document chooses AES as the mandatory content encryption algorithm (and AES key wrap), which the algorithm-choice ruling treats as about AES. Quote (4.1. Cryptographic Algorithm Requirements): "All entities MUST support Advanced Encryption Standard (AES) as the content encryption algorithm for EnvelopedData"
- add **PBKDF2** (secondary): The document chooses PBKDF2 as the required key derivation algorithm for PasswordRecipientInfo, and as an optional one for POP Link Witness. Quote (4.1. Cryptographic Algorithm Requirements): "it MUST support PBKDF2 [PBKDF2] for key derivation algorithms"
- add **HMAC** (secondary): The document chooses HMAC-SHA1 and HMAC-SHA256 as the MAC algorithms for several controls, which is an algorithm choice. Quote (4.1. Cryptographic Algorithm Requirements): "HMAC-SHA1 MUST be implemented for macAlgId.  HMAC-SHA256 SHOULD be implemented for macAlgId."
- add **RSA** (secondary): The document chooses RSA, RSA-OAEP and RSA-PSS as the required key transport and signature algorithms. Quote (4.1. Cryptographic Algorithm Requirements): "All entities MUST support RSA as a key transport algorithm for EnvelopedData"

## RFC5275 (2008) CMS Symmetric Key Management and Distribution

CMS, key management, mailing lists → key management

RFC 5275 defines a CMC/CMS-based protocol for group symmetric KEK management and distribution, so key management is the core subject. CMS is used as the carrier (SignedData/EnvelopedData, RecipientInfos) rather than being extended, and mailing lists is only the motivating application, which makes it a use.

- remove **CMS** (uses): The document carries CMC control attributes in CMS SignedData/EnvelopedData and uses RecipientInfos as CMS specifies, without changing CMS itself. Second opinion: **keep**. The RFC defines new CMC control attributes and an ASN.1 module, and a protocol for symmetric key distribution built on CMS (RecipientInfos, SignedData/EnvelopedData layering, signed attributes). The title, "CMS Symmetric Key Management and Distribution", names CMS. It is the tagger's primary tag. It specifies how CMS-based key distribution works, so it is more than plain use of CMS, and a CMS reader would want it.
- remove **mailing lists** (mentions): Mail List Agents are the motivating application, covered in a short applicability section, but the protocol is a general group key distribution mechanism rather than mailing list management. Second opinion: **keep**. The document was developed for S/MIME Mail List Agents; its abstract says so, and Sections 1.2 and 1.4 build its scenarios around MLAs. The group list, owners, members, and add/delete-member operations are mailing list management, secured with S/MIME. A reader browsing mailing lists would expect it. When in doubt, keep.
- note: flag: removes CMS, the tagger's primary tag

## RFC5289 (2008) TLS Elliptic Curve Cipher Suites with SHA-256/384 and AES Galois Counter Mode (GCM)

TLS, elliptic curve, AES, SHA → TLS, elliptic curve, AES, SHA, HMAC

The document defines TLS cipher suites, choosing AES-CBC/GCM, SHA-256/384 for MAC and PRF, and ECC key exchange (abstract, sections 3.1-3.2). Under ruling 1, choosing algorithms for a protocol is about those algorithms, so AES, SHA and elliptic curve stay and HMAC is added as the MAC choice. RSA and ECDSA are only authentication types named in suites defined by RFC 4492, so they are uses. IANA only records code points.

- add **HMAC** (secondary): The document chooses HMAC with SHA-256 or SHA-384 as the MAC for eight suites, which is an algorithm choice that changes how TLS uses it. Quote (3.1. HMAC-Based Cipher Suites): "The MAC is HMAC [RFC2104] with SHA-256 as the hash function."

## RFC5304 (2008) IS-IS Cryptographic Authentication

IS-IS, HMAC → IS-IS, HMAC, MD5, routing security

The document extends IS-IS with HMAC-MD5 authentication (type 54 in TLV 10) and discusses how well that choice holds up against attacks on MD5. Under the ruling on algorithm choice, it is about both HMAC and MD5, and it is about securing IS-IS, so routing security applies as well.

- add **MD5** (secondary): The document selects MD5 as the hash for IS-IS authentication and devotes Section 3.2 to the state of attacks on MD5; this is an algorithm choice. Quote (3.2 Assurance): "there is currently no published attack that applies to HMAC-MD5 as used in this IS-IS specification"
- add **routing security** (secondary): The document is about securing a routing protocol against injection of false routing information, so a reader browsing routing security would expect it. Quote (3. Security Considerations): "authentication of the messages within the protocol is of interest in order to reduce the risk of an adversary compromising the routing system"

## RFC5310 (2009) IS-IS Generic Cryptographic Authentication

IS-IS, HMAC → IS-IS, HMAC, SHA, routing security

RFC 5310 extends IS-IS with a generic cryptographic authentication type (TLV 10, type 3) and chooses HMAC with the SHA-1/224/256/384/512 family for it. Under the algorithm-choice ruling, SHA is about as well as HMAC. Authenticating routing protocol PDUs also makes it a routing security document.

- add **SHA** (secondary): The document chooses the SHA family (SHA-1 through SHA-512) for IS-IS authentication, and the algorithm-choice ruling makes that about SHA. Quote (1. Introduction): "We propose to use any one of SHA-1, SHA-224, SHA-256, SHA-384, or SHA-512 [FIPS-180-3] to authenticate the IS-IS PDUs."
- add **routing security** (secondary): The document secures a routing protocol's PDUs against forgery, which is the routing security topic, not just an incidental property. Quote (4. Security Considerations): "This document proposes extensions to IS-IS that make it more secure than what it is today."

## RFC5398 (2008) Autonomous System (AS) Number Reservation for Documentation Use

IANA, routing → IANA

The document reserves AS number blocks for documentation in the IANA AS Number Registry (Section 4), so IANA is about. It does not specify routing or BGP, only noting in passing that BGP should not peer with these ASNs (Section 3), so routing and BGP are mentions.

- remove **routing** (mentions): AS numbers touch routing only peripherally; the document neither specifies nor analyses routing, only noting a peering caveat. Second opinion: **keep**. The document reserves AS numbers, which are routing identifiers, in the IANA AS Number registry, and section 3 gives BGP operational guidance not to peer with them. A reader browsing the routing subject, which is the closest fit for AS numbers, would expect it. The reservation is an allocation in the AS number space itself, which the review treats as about, not a mere mention. When in doubt, keep.

## RFC5415 (2009) Control And Provisioning of Wireless Access Points (CAPWAP) Protocol Specification

CAPWAP, DTLS, UDP-Lite → CAPWAP, DTLS

RFC 5415 is the base CAPWAP protocol specification. It also profiles DTLS for CAPWAP (mandated cipher suites, session resumption, replay detection, authorization), so DTLS stays. UDP-Lite is only a transport CAPWAP runs over (Section 3), so it is uses. The rejected tags are all used or mentioned, not subjects.

- remove **UDP-Lite** (uses): UDP-Lite is used as a transport for the CAPWAP data channel in the ordinary way, not extended or analysed. Second opinion: **agrees**. CAPWAP only carries its data channel over UDP-Lite (Sections 3 and 3.2, the Transport Protocol message element), setting checksum coverage to 8 as RFC 3828 allows. That is ordinary substrate use, and the document does not extend or analyse UDP-Lite itself.

## RFC5487 (2009) Pre-Shared Key Cipher Suites for TLS with SHA-256/384 and AES Galois Counter Mode

TLS, AES → TLS, AES, SHA, HMAC

RFC 5487 specifies TLS PSK cipher suites and chooses AES-GCM and SHA-256/384 to replace SHA-1 in RFC 4279/4785 suites. Under the ruling on algorithm choice, SHA and HMAC (chosen as the MAC) become about. RSA_PSK, key management and DTLS are not.

- add **SHA** (primary): The document moves the suites from SHA-1 to SHA-256/384 as MAC and PRF hash, an algorithm choice ruled about. Quote (1. Introduction): "cipher suites for TLS that replace SHA-1 by SHA-256 or SHA-384"
- add **HMAC** (secondary): It specifies the MAC for the CBC/NULL suites as HMAC with SHA-256/384, which is a choice of MAC algorithm. Quote (3.1. PSK Key Exchange Algorithm with SHA-256/384): "The MAC is HMAC [RFC2104] with SHA-256 as the hash function."

## RFC5509 (2009) Internet Assigned Numbers Authority (IANA) Registration of Instant Messaging and Presence DNS SRV RRs for the Session Initiation Protocol (SIP)

SIMPLE, DNS → SIMPLE, IANA

The document registers the "_sip" protocol label in the IM and Presence SRV registries and shows how im:/pres: URIs resolve to SIP via SRV lookups. It is a registration of DNS SRV labels for SIMPLE-style IM/presence address resolution; DNS is only used (SRV queries as designed), and IANA registry action is the core of the document.

- remove **DNS** (uses): It performs ordinary SRV lookups as designed and registers labels in IANA registries, without changing or analysing DNS itself. Second opinion: **agrees**. The document only registers the "_sip" label in the IM and Presence SRV Protocol Label registries created by RFC 3861 and shows ordinary SRV lookups (_im._sip, _pres._sip). It adds nothing to DNS itself and doesn't analyse DNS, so DNS is used, not the subject.
- add **IANA** (secondary): The document's purpose is registering protocol labels in two IANA registries, which is the registry action itself, not policy boilerplate. Quote (5. IANA Considerations): "This specification registers a new SRV protocol label in both the Instant Messaging SRV Protocol Label registry and the Presence SRV Protocol Label registry."

## RFC5518 (2009) Vouch By Reference

email authentication, spam, message format → email authentication, spam

RFC 5518 defines VBR, a third-party certification protocol for email domains, with a new VBR-Info header and DNS TXT lookups under _vouch. Email authentication is about, and spam is kept. Message format is only the VBR-Info header field the protocol defines, so it is uses. DKIM, SPF and DNS are used as validation or lookup substrates.

- remove **message format** (uses): It defines a new header field using the standard RFC 5322 format and registers it, which is ordinary use of the message format rather than a change to it. Second opinion: **agrees**. VBR defines a new trace header field (VBR-Info) with ABNF and registers it in the header registry. That is ordinary use of RFC 5322 format, not a change to the message format itself. The document is about third-party vouching for email domains, which the email authentication and spam tags cover.

## RFC5544 (2010) Syntax for Binding Documents with Time-Stamps

CMS, PKI → CMS

The document defines a new CMS content type, TimeStampedData, so CMS is about. PKI, X.509, URI, media types and ASN.1 are only used as designed (time-stamp tokens, CRLs, a URI field, a MIME type field, ASN.1 notation), and LTANS/ERS is only cited as an alternative.

- remove **PKI** (uses): It uses RFC 3161 time-stamp tokens, TSA certificates and CRLs as designed, without profiling or changing PKI itself. Second opinion: **agrees**. The document defines a new CMS content type (CMS is the subject). It uses RFC 3161 time-stamp tokens, TSA certificates and CRLs as designed, and it doesn't profile, extend or change PKI. The long-term validity discussion only describes ordinary use of time-stamps and CRLs.

## RFC5547 (2009) A Session Description Protocol (SDP) Offer/Answer Mechanism to Enable File Transfer

SDP, MSRP → SDP, SHA

The document extends SDP with file-transfer attributes and offer/answer procedures (Section 6, IANA registrations), so SDP is about. MSRP is used unchanged as the transport ("MSRP itself needs no extensions", Appendix A), with only ordinary usage conventions, so it is uses. SHA-1 is the hash the document itself chooses for the file-selector hash, which counts as an algorithm choice and is about.

- remove **MSRP** (uses): MSRP is the transport for the file, used as designed and unextended; Section 8.7 only says how to use it (one file per message, chunks, max-size). Second opinion: **agrees**. MSRP is the transport used as designed; the document explicitly says MSRP needs no extensions (Appendix A) and Section 8.7 only gives usage conventions (one file per message, chunking, max-size). The document is about SDP offer/answer for file transfer, with MSRP as substrate.
- add **SHA** (secondary): The document chooses SHA-1 as the hash algorithm for the file-selector hash selector. Under the ruling, choosing an algorithm for a protocol is about that algorithm. Quote (5. File Selector): "This specification uses the Secure Hash Algorithm 1, SHA-1 [RFC3174]."

## RFC5565 (2009) Softwire Mesh Framework

softwire, BGP, multicast → softwire, BGP, multicast, tunneling

The RFC is a framework for carrying IPv4 or IPv6 routing and traffic across a single-protocol core using BGP between AFBRs and tunnels ("softwires"), so softwire, BGP and multicast stay about, and generic tunneling is added since tunneled forwarding is its core mechanism (Abstract, Sections 4.3, 8). IPsec, PIM, MPLS and L3VPN are used or only cited as options and are not specified here.

- add **tunneling** (secondary): Tunneled forwarding, the choice of tunnel technology, MTU and tunnel security are central to the framework, beyond what the softwire tag alone covers. Quote (4.3. Tunneled Forwarding): "Transmitting a packet through a softwire always requires that an encapsulation header be added to the original packet."

## RFC5567 (2009) An Architectural Framework for Media Server Control

real-time communications, SIP, conferencing, BFCP → real-time communications, conferencing

RFC 5567 defines the architecture for Application Servers controlling Media Servers, covering IVR and conferencing. It builds on SIP, BFCP, SDP, TCP and TLS as designed and changes none of them, so SIP and BFCP are uses. Conferencing (Section 6) and the parent real-time communications topic stay about.

- remove **SIP** (uses): SIP is used as designed (3PCC, SDP negotiation, dialogs) to set up media and control channels, and the document neither extends nor analyses SIP. Second opinion: **keep**. Section 4 "SIP Usage" is a dedicated section on how SIP builds the MS media and control dialogs. It also argues why SIP INFO is unsuitable for MS control, so it says something about SIP beyond plain use. SIP is the architecture's core signalling, and I'm not confident enough to remove it.
- remove **BFCP** (uses): BFCP floor control is shown in example call flows with the floor control server placed at the AS or the MS, but BFCP itself is not changed or analysed. Second opinion: **agrees**. BFCP appears only in example call flows (6.4) where an existing FCS is co-located with the AS or the MS. The document doesn't change, profile or analyse BFCP. It uses BFCP as designed within the conferencing use case.

## RFC5594 (2009) Report from the IETF Workshop on Peer-to-Peer (P2P) Infrastructure, May 28, 2008

P2P, congestion control, ALTO, Diffserv, workshop reports, DOCSIS → P2P, workshop reports

RFC 5594 is a workshop report on P2P infrastructure and congestion. Under the ruling on surveys and workshop reports, subjects it reports on (congestion control, ALTO-like peer selection, Diffserv, DOCSIS) are mentions; only P2P, as the workshop's own subject, and "workshop reports" are about.

- remove **congestion control** (mentions): A recurring theme reported by the workshop, but as a listed topic in a workshop report it is a mention. Second opinion: **keep**. The workshop's stated subject is network delay and congestion from P2P traffic. Its main outcomes are congestion-control work items (delay-based end-to-end control, weighted congestion control, multiple-connection fairness), so this is the workshop's own subject, not just a listed topic.
- remove **ALTO** (mentions): Peer-selection proposals are reported as discussed topics; the document defines no ALTO protocol. Second opinion: **agrees**. Peer selection and localization are one of several discussed solution areas in a workshop report. The document defines no ALTO protocol and only lists potential work items, so under the survey/workshop ruling this is a mention.
- remove **Diffserv** (mentions): Diffserv/DSCP is reported as one discussed QoS approach in a workshop report. Second opinion: **agrees**. Diffserv/DSCP appears as one QoS approach discussed and compared with weighted congestion control. The report neither extends nor analyses Diffserv, so it is a mention.
- remove **DOCSIS** (mentions): DOCSIS is a case-study subsection of the service provider presentation, not the document's subject. Second opinion: **agrees**. DOCSIS is a case-study subsection of the Comcast presentation, used to describe upstream contention. It is not the workshop's subject, so it is a mention.
- note: flag: removes congestion control, the tagger's primary tag

## RFC5635 (2009) Remote Triggered Black Hole Filtering with Unicast Reverse Path Forwarding (uRPF)

DDoS, BGP, operational security → DDoS, operational security

The RFC is about RTBH, a DDoS mitigation technique that combines BGP-triggered discard routes with uRPF source filtering (Sections 3-4). It uses BGP and its communities as the trigger mechanism and does not change or analyse BGP. It is an operator practice guide, so operational security stays.

- remove **BGP** (uses): It distributes discard routes with BGP policy, communities and NO_EXPORT as designed, and does not extend or analyse BGP. Second opinion: **keep**. This is an operator deployment guide for a BGP-based technique (RFC 3882's successor). Most of it covers BGP policy, trigger-router setup, community schemas, NO_EXPORT, egress filters and customer-triggered announcements, and the appendices are BGP configurations. A reader on the BGP operations page would want it, and I'm not confident enough that it only uses BGP.

## RFC5638 (2009) Simple SIP Usage Scenario for Applications in the Endpoints

SIP, SIMPLE, SDP, NAT traversal → SIP

RFC 5638 defines "Simple SIP", a minimal baseline of about 11 SIP-related RFCs, so SIP is the subject. The rest of the document is a catalogue of mandatory references (Section 4) plus pointers on NAT traversal and security, and the ruling on catalogues makes those listed subjects mentions even where one has its own section.

- remove **SIMPLE** (mentions): Presence event package, PIDF and MESSAGE are items in the catalogue of references, not the subject of the document. Second opinion: **agrees**. Presence event package, PIDF and MESSAGE are three of the eleven listed references in Section 4. Each gets a short paragraph, and the document is about the Simple SIP profile as a whole.
- remove **SDP** (mentions): SDP and offer/answer are two entries in the list of mandatory references, each with a short paragraph. Second opinion: **agrees**. SDP and offer/answer are two entries in the Section 4 reference list, each with a brief description. They are components of the profile, not the document's subject.
- remove **NAT traversal** (mentions): Section 6 only points to other documents on STUN, TURN, ICE and HIP, so within a catalogue of references it is a mention. Second opinion: **keep**. The abstract names NAT traversal as one of the document's two stated purposes ("References for NAT traversal and for security are also provided"). Section 6 is a dedicated section that compares SIP-specific STUN/TURN/ICE with the generic HIP approach, so it is more than a passing mention. Since I'm in doubt, I keep it.

## RFC5689 (2009) Extended MKCOL for Web Distributed Authoring and Versioning (WebDAV)

WebDAV, CalDAV → WebDAV

RFC 5689 extends WebDAV's MKCOL method and updates RFC 4918, so WebDAV is about. CalDAV appears only in section 4.1, which shows the extended MKCOL used as an alternative to MKCALENDAR; it does not change or analyse CalDAV. The formal "Updates: 4791" header is noted, but the content is a usage example, so CalDAV is uses.

- remove **CalDAV** (uses): Section 4.1 only shows how extended MKCOL can create a CalDAV calendar collection in place of MKCALENDAR; it adds nothing new about CalDAV itself. Second opinion: **keep**. The RFC's header says it updates RFC 4791. Section 4.1 adds a normative alternative to CalDAV's MKCALENDAR: a server that supports both MUST accept extended MKCOL to create calendar collections. That changes how CalDAV works, so it isn't a plain use of CalDAV.

## RFC5696 (2009) Baseline Encoding and Transport of Pre-Congestion Information

PCN, ECN, Diffserv → PCN, ECN

The RFC defines the baseline PCN encoding. It redefines ECN codepoints within PCN domains and defines PCN-compatible DSCPs, so PCN is about. ECN is also about, because the document changes the ECN field semantics (Section 4.4, Appendix B). Diffserv is only used: the DSCP is a marker and the DSCP guidance relies on existing service classes, so it is uses.

- remove **Diffserv** (uses): It uses existing DSCPs and service classes as the PCN-compatible marker without changing Diffserv itself. Second opinion: **keep**. The document defines the term "PCN-compatible Diffserv codepoint" and requires equipment to allow PCN to be enabled per DSCP. It redefines ECN-field semantics for those DSCPs, and Section 4.4 and Appendix A.1 give guidance on which DSCPs and service classes to use. That goes beyond using Diffserv as designed, and a reader browsing Diffserv would want it.

## RFC5704 (2009) Uncoordinated Protocol Development Considered Harmful

IETF process, MPLS-TP, internet architecture → IETF process, internet architecture

The document is an IAB statement on inter-SDO coordination and the need for a universal IETF change process, so IETF process is about. T-MPLS/MPLS-TP is a case study and a coordination example (Sections 3.1, 5, Appendix A), so MPLS-TP is mentioned. "internet architecture" is kept as about, since the document argues from architectural invariants and design authority.

- remove **MPLS-TP** (mentions): MPLS-TP and T-MPLS appear as a case study and example of coordination; the document does not specify or analyse MPLS-TP itself, and the case study is an illustration of the coordination subject. Second opinion: **agrees**. The document is about inter-SDO coordination; T-MPLS and MPLS-TP are case studies and a model of coordination (Sections 3.1, 5, Appendix A). It does not specify, extend or analyse MPLS-TP itself, so that is a mention.

## RFC5707 (2010) Media Server Markup Language (MSML)

conferencing, XML, SIP, MRCP → conferencing

RFC 5707 defines MSML, an XML language for media server control: conferencing, IVR dialogs, transforms, fax and audit. Conferencing is about; XML, SIP and MRCP are only used or mentioned (SIP INFO / Control Framework transport, XML schemas, speech primitives, one MRCPv2 aside); fax is a package within the language.

- remove **XML** (uses): MSML is defined in XML schemas, which is encoding data in XML as intended, not about XML itself. Second opinion: **agrees**. MSML is an application language expressed in XML schemas; this is encoding data in XML as designed, and it doesn't extend or profile XML itself.
- remove **SIP** (uses): SIP INFO and the SIP Control Framework are used as transports, with a Request-URI parameter, but SIP is not extended or analysed. Second opinion: **keep**. Section 3 defines MSML usage over SIP, including Control Framework package names and a new msml-param R-URI parameter. Section 9.4 adds a dialog-service Request-URI parameter for SIP, and the audit package exposes SIP dialog state. That goes beyond using SIP as designed, and SIP readers would expect to find it.
- remove **MRCP** (mentions): MRCPv2 is mentioned once as a possible model; MSML defines its own speech primitives and is a separate control language. Second opinion: **agrees**. MRCP is only mentioned once, as a model for a possible future TCP control channel. MSML is a separate control language and does not specify or extend MRCP.

## RFC5721 (2010) POP3 Support for UTF-8

POP3, EAI, language tags, UTF-8 → POP3, EAI

RFC 5721 extends POP3 with LANG and UTF8 capabilities as part of the EAI experiment, so POP3 and EAI are about. UTF-8 is only used for strings, and language tags are only used for LANG negotiation. Neither is changed or defined here, so both are uses.

- remove **language tags** (uses): The LANG command uses RFC 4647 range matching and RFC 5646 tags as designed, and nothing new is learned about language tags. Second opinion: **agrees**. The LANG command adds a POP3 capability that uses RFC 4647 range matching and RFC 5646 tags as designed; the document learns or defines nothing new about language tags themselves.
- remove **UTF-8** (uses): It encodes strings, headers and credentials in UTF-8 as intended, without changing or profiling UTF-8. Second opinion: **agrees**. The UTF8 command and capability extend POP3 to carry UTF-8 text in headers, credentials and error strings; the UTF-8 encoding is used as designed and is not changed, profiled or analysed (the document is about POP3/EAI).

## RFC5751 (2010) Secure/Multipurpose Internet Mail Extensions (S/MIME) Version 3.2 Message Specification

S/MIME, CMS, media types → S/MIME, CMS, media types, AES, RSA

RFC 5751 specifies S/MIME v3.2 messages: a CMS profile, the pkcs7 media types, and mandatory algorithm choices (Sections 2 and 4). Under ruling 1, choosing AES-128 CBC and RSA with SHA-256 as mandatory algorithms makes AES and RSA about. ASN.1, SMTP and email are only used or mentioned.

- add **AES** (secondary): The document chooses AES-128 CBC as the mandatory content-encryption algorithm and AES-192/256 as SHOULD+, which ruling 1 counts as about AES. Quote (2.7. ContentEncryptionAlgorithmIdentifier): "MUST support encryption and decryption with AES-128 CBC"
- add **RSA** (secondary): The document chooses RSA with SHA-256 and RSA encryption as mandatory algorithms and sets RSA key-size policy, which ruling 1 counts as about RSA. Quote (2.2. SignatureAlgorithmIdentifier): "MUST support RSA with SHA-256."

## RFC5757 (2010) Multicast Mobility in Mobile IP Version 6 (MIPv6): Problem Statement and Brief Survey

Mobile IPv6, multicast, SSM, MLD → Mobile IPv6, multicast

The document is a problem statement and brief survey of multicast mobility in Mobile IPv6; the document as a whole is about Mobile IPv6 and multicast. Under the survey ruling, SSM and MLD, which are surveyed in their own sections, are only mentions, as are all the rejected tags.

- remove **SSM** (mentions): In a survey/problem statement, SSM is a surveyed subject with its own subsection, which the survey ruling makes a mention. Second opinion: **keep**. This is a problem statement and survey, but SSM source mobility is a core problem it analyses. It has a dedicated section (2.3.2) on why SSM breaks under mobility: source addresses are bound to routes, and (S,G) state must be updated. That is real analysis that teaches something new about SSM, so the interaction ruling keeps it as about.
- remove **MLD** (mentions): MLD extensions are one surveyed solution area among many, so only a mention under the survey ruling. Second opinion: **keep**. Section 5.2.4 analyses MLD's default timers and Robustness Variable in a mobility setting and discusses extensions such as early Done and Listener Hold. Section 2 also covers MLD query timeouts and per-interface joins. This is analysis of MLD's own behaviour and proposed changes to it, not a passing mention.

## RFC5760 (2010) RTP Control Protocol (RTCP) Extensions for Single-Source Multicast Sessions with Unicast Feedback

RTCP, SSM, SDP → RTCP

RFC 5760 extends RTCP with a new RSI packet type, sub-report blocks and IANA registries, so RTCP is about; RTP is implied by RTCP. SSM is the deployment scenario, not changed by the document, so it is uses. SDP is used to carry the new "rtcp-unicast" attribute and source filters, which is ordinary use.

- remove **SSM** (uses): It runs RTCP over existing SSM groups as the deployment scenario without changing SSM. Second opinion: **keep**. SSM is the central deployment scenario: the document is built around single-source multicast sessions, with the Distribution Source and SSM-specific joins, unicast backchannel and SSM security discussion. It is not merely RTCP run over an SSM group, so an SSM reader would want it.
- remove **SDP** (uses): It registers an SDP attribute and uses source-filter and ssrc attributes in the ordinary way to describe sessions. Second opinion: **agrees**. Section 10 only defines one new SDP attribute (rtcp-unicast) and uses source-filter, rtcp and ssrc attributes as designed. This is the ordinary registration needed to describe the sessions, and the document is not about SDP itself.

## RFC5762 (2010) RTP and the Datagram Congestion Control Protocol (DCCP)

DCCP, RTP, SDP → DCCP, RTP, SDP, transport mapping

The RFC is a mapping of RTP onto DCCP (framing, session/connection relationships) plus SDP signalling, with real analysis of DCCP interaction (partial checksums vs SRTP, RTCP vs DCCP acks, translators). The transport mapping topic fits exactly and is added; RTCP, SRTP, congestion control and SIP are only used or mentioned.

- add **transport mapping** (primary): The document is exactly a mapping of RTP onto the DCCP transport with associated bindings. Quote (Abstract): "This memo specifies a mapping of RTP onto DCCP, along with associated signalling"

## RFC5763 (2010) Framework for Establishing a Secure Real-time Transport Protocol (SRTP) Security Context Using Datagram Transport Layer Security (DTLS)

SRTP, DTLS, SIP, SDP → SRTP, DTLS, SDP

The document is the DTLS-SRTP framework: it specifies how SIP/SDP fingerprints bind a media-path DTLS handshake that keys SRTP. SRTP and DTLS are its subjects, and SDP is about because it defines offer/answer requirements for fingerprint and setup. SIP is only the signalling carrier and its Identity mechanism, so it is uses.

- remove **SIP** (uses): SIP signalling merely carries the SDP fingerprints and uses SIP Identity as designed; no SIP extension is defined. Second opinion: **keep**. The document is framed as how to use SIP to establish the SRTP context. It has extensive SIP-specific content: forking, early media, delayed offer, INVITE/UPDATE session modification and RFC 4474/4916 Identity interactions. It also analyses the limits of SIP Identity assertions (Section 8.6), so a SIP reader would expect to find it.

## RFC5765 (2010) Security Issues and Solutions in Peer-to-Peer Systems for Realtime Communications

P2P, P2PSIP → P2P, P2PSIP, security

The document is a tutorial-style analysis of security attacks and countermeasures in P2P overlays, applied to realtime communication such as P2PSIP. P2P and P2PSIP stay as the subjects of the whole document; security is added because the whole document is a threat analysis; SIP, SRTP and privacy are only mentioned in passing.

- add **security** (secondary): The document is a threat and attack analysis (attackers, countermeasures) of P2P systems, which fits the general security topic. Quote (Abstract): "Such a migration needs to address a new set of P2P-specific security problems."

## RFC5783 (2010) Congestion Control in the RFC Series

congestion control, ECN, AQM, TFRC → congestion control

RFC 5783 is a survey/annotated bibliography of congestion control RFCs, so only the document-wide subject (congestion control) is about. ECN, AQM and TFRC are subjects listed in the survey, which the survey ruling makes mentions. Rejected tags stay rejected.

- remove **ECN** (mentions): ECN is a section of the survey listing RFCs; under the survey ruling listed subjects are mentions. Second opinion: **agrees**. RFC 5783 is an annotated-bibliography survey of congestion control RFCs. Under the survey ruling, ECN's own section (5.1) only lists and reports on those RFCs, so ECN is a mention.
- remove **AQM** (mentions): AQM appears as entries in the survey (RFC 2309, 1812, 1254), not the document's subject. Second opinion: **agrees**. AQM appears only as the entries RFC 2309, 1812 and 1254 in the survey. The survey ruling makes listed subjects mentions, and AQM has no section of its own.
- remove **TFRC** (mentions): TFRC is one surveyed entry among many (RFC 5348, 4342). Second opinion: **agrees**. TFRC is one surveyed entry (RFC 5348, RFC 4342, with TFMCC building on it) among many. The survey ruling makes it a mention. Only congestion control is the document's subject.

## RFC5811 (2010) SCTP-Based Transport Mapping Layer (TML) for the Forwarding and Control Element Separation (ForCES) Protocol

ForCES, SCTP → ForCES, transport mapping

RFC 5811 defines a transport mapping layer carrying the ForCES protocol over SCTP, so ForCES and the transport mapping topic are about. SCTP, IPsec and congestion control are used as designed: three sockets, ports and PPIDs, an IPsec profile, and SCTP's built-in congestion control.

- remove **SCTP** (uses): It maps ForCES onto SCTP as a transport, using partial reliability and multi-homing as designed and registering the ports and PPIDs that use requires, without extending or analysing SCTP. Second opinion: **agrees**. The document is about ForCES, with SCTP as the substrate. It maps ForCES onto three SCTP sockets and uses partial reliability and multi-homing as designed. The ports and PPIDs are the registrations that use requires. The head-of-line blocking remark in 4.2.1.1 is a design rationale, not a new analysis of SCTP, so the document uses SCTP and is not about it.
- add **transport mapping** (primary): The document is a transport mapping, defining how ForCES PL messages are carried over SCTP channels. Quote (Abstract): "This document defines the SCTP-based TML (Transport Mapping Layer) for the ForCES (Forwarding and Control Element Separation) protocol."

## RFC5817 (2010) Graceful Shutdown in MPLS and Generalized MPLS Traffic Engineering Networks

RSVP-TE, GMPLS, traffic engineering → GMPLS, traffic engineering

The document specifies requirements and mechanisms for graceful shutdown of TE resources in MPLS-TE and GMPLS networks, using RSVP-TE PathErr signalling and existing OSPF/IS-IS TE advertisements. The graceful-shutdown procedure is a TE operational topic, so traffic engineering is about, and GMPLS is about as it is expressly covered (label resources, non-packet). The RSVP-TE use is the RFC 5710 reroute signalling reused as is (Section 4.2), so RSVP-TE is uses.

- remove **RSVP-TE** (uses): It reuses the RFC 5710 PathErr Notify reroute procedures as defined, without changing or extending RSVP-TE itself. Second opinion: **keep**. The document specifies the RSVP-TE signalling mechanism for graceful shutdown (Section 4.2). That includes which PathErr Notify values to send, how ERROR_SPEC identifies the resource, and how component and label resources are handled. This defines how RSVP-TE behaves in a new setting, and it is the tagger's primary tag, so a reader on the RSVP-TE page would want it.
- note: flag: removes RSVP-TE, the tagger's primary tag

## RFC5843 (2010) Additional Hash Algorithms for HTTP Instance Digests

HTTP, SHA → HTTP, SHA, MD5

The document updates the IANA registry of HTTP Digest Algorithm Values for Instance Digests, adding SHA-256 and SHA-512 and refreshing the MD5 and SHA references. It extends HTTP's own registry, so HTTP is about. Choosing which algorithms the Digest header may use is about those algorithms (the algorithm-choice ruling), so SHA is about, and MD5 is about because its registration is updated. Base64 is only the output encoding.

- add **MD5** (secondary): The document updates the MD5 registration for HTTP digests; selecting and registering the algorithm for the protocol is about it under the algorithm-choice ruling, though secondary. Quote (2.1. Previous Registrations Updated): "The MD5 algorithm, as specified in [RFC1321].  The output of this algorithm is encoded using the base64 encoding"

## RFC5845 (2010) Generic Routing Encapsulation (GRE) Key Option for Proxy Mobile IPv6

PMIPv6, GRE → PMIPv6

The RFC defines a new PMIPv6 mobility option and PBU/PBA flags and status codes, so it extends PMIPv6. It also specifies how GRE and its key are negotiated and carried for PMIPv6 tunnels, but it uses GRE as designed, with no change to GRE itself (Sections 3, 6 and 7). I judge GRE uses, so I'm removing it, and Mobile IPv6 is implied by PMIPv6.

- remove **GRE** (uses): It uses GRE and the existing Key extension as designed, as a PMIPv6 tunnel encapsulation negotiated by the new option, and does not change GRE. Second opinion: **keep**. The title names the GRE Key option for PMIPv6, and the document specifies how GRE encapsulation and Key extension are negotiated and used (key-based session identification, GRE/UDP TLV header ordering). It chooses and configures GRE's Key extension for a protocol and defines a TLV-header tunnelling format that sits alongside GRE. A reader browsing GRE would expect it, so it is more than plain use.
- note: flag: removes GRE, the tagger's primary tag

## RFC5874 (2010) An Extensible Markup Language (XML) Document Format for Indicating a Change in XML Configuration Access Protocol (XCAP) Resources

SIMPLE, XML → SIMPLE

The document defines the XCAP diff XML format, a SIMPLE-family format for reporting changes to XCAP documents. It is about SIMPLE (XCAP), and is an XML-based format. Its use of XML is real but it is a format built in XML rather than about XML itself, which is borderline. Under the instructions, defining data structures expressed in XML counts as uses, so XML is judged uses.

- remove **XML** (uses): It defines an XML document format with a schema, which is encoding data in XML as intended, not a change to XML itself. Second opinion: **agrees**. The document defines an XML document format (schema, namespace, media type) and uses XML patch ops as designed; it doesn't change or extend XML itself, so XML is uses. The XCAP/SIMPLE subject is already carried by the SIMPLE tag.

## RFC5924 (2010) Extended Key Usage (EKU) for Session Initiation Protocol (SIP) X.509 Certificates

X.509, SIP → X.509

The RFC defines a new X.509 extended key usage value (id-kp-sipDomain) and gives CA issuance and validation rules, so X.509 is about. SIP is only the application the EKU serves. The document uses SIP's TLS certificate validation but does not extend SIP. SIP is therefore uses, and the document stays tagged X.509, with PKI implied by it.

- remove **SIP** (uses): SIP is the consumer of the EKU; the document neither changes nor extends SIP, and only says how SIP implementations check certificates under RFC 5922. Second opinion: **keep**. The document is SIP-specific. It defines the id-kp-sipDomain EKU and sets MUST-level validation rules for SIP implementations accepting peer certificates in SIP TLS, as a companion to RFC 5922. A reader on the SIP page would expect it, so I'm keeping it given the doubt.

## RFC5926 (2010) Cryptographic Algorithms for the TCP Authentication Option (TCP-AO)

TCP, HMAC, AES → TCP, HMAC, AES, SHA

The document specifies the cryptographic algorithms (HMAC-SHA-1-96, AES-128-CMAC-96, and their KDFs) chosen for TCP-AO. Under the ruling that choosing an algorithm for a protocol is about that algorithm, HMAC, AES and SHA are about. SHA is the hash chosen for HMAC, and Section 4 argues for SHA-1 over SHA-256, so it is added. TCP is kept as the TCP-AO companion.

- add **SHA** (secondary): SHA-1 is the hash chosen for HMAC, and the document justifies that choice and weighs it against SHA-1 weaknesses, which is an algorithm choice. Quote (4. Security Considerations): "SHA-1 was selected because it is widely deployed and currently has sufficient strength and reasonable computational cost"

## RFC5934 (2010) Trust Anchor Management Protocol (TAMP)

PKI, CMS → PKI

RFC 5934 defines TAMP, a trust anchor management protocol, so PKI stays about. CMS is the message envelope (ContentInfo/SignedData) and it is used as designed, with only a new content type and an unsigned attribute registered. It does not change CMS. X.509, ASN.1, HTTP and media types are uses.

- remove **CMS** (uses): TAMP messages are carried in CMS SignedData as designed; defining new content types and an attribute is ordinary use, not a change to CMS. Second opinion: **keep**. TAMP does more than carry data in CMS: Section 2 is a CMS profile, defining new CMS content types, a new unsigned attribute (contingency-public-key-decrypt-key), and constraints on SignedData/SignerInfo usage, so it extends CMS, which counts as about CMS.

## RFC5954 (2010) Essential Correction for IPv6 ABNF and URI Comparison in RFC 3261

SIP, URI, IPv6 → SIP, IPv6

RFC 5954 updates SIP (RFC 3261) by replacing its IPv6address/IPv4address ABNF and amending the URI comparison rule, so SIP is about. URI comparison is a modification of SIP's own rule rather than of URI itself, so URI is uses (it adopts RFC 3986 rules). IPv6 text-representation equivalence is addressed in substance, so it is kept.

- remove **URI** (uses): It uses RFC 3986 grammar and defines SIP's URI comparison rule for SIP URIs, without changing URI itself. Second opinion: **keep**. Half the document (title and Section 3.2/4.2) is about URI comparison: it changes the SIP URI equivalence rule so textual IP literals compare by binary value, and it replaces the SIP grammar with the RFC 3986 URI IPv6address/IPv4address rules. That is a change to how URIs are compared and parsed, not mere use, so a reader on the URI page would want it.

## RFC5958 (2010) Asymmetric Key Packages

CMS, ASN.1, key management → CMS, key management

RFC 5958 specifies the OneAsymmetricKey / AsymmetricKeyPackage format and a new CMS content type for private keys, obsoleting PKCS #8. CMS is about (it defines a CMS content type), but ASN.1 is only the notation the module is written in, while key management is about private-key transport and encryption format.

- remove **ASN.1** (uses): The ASN.1 module is the means of defining the structures, not a subject of the document; it uses ASN.1 and DER/BER as designed. Second opinion: **agrees**. The ASN.1 module just expresses the key package structures and imports from RFC 5911/5912. The document specifies a CMS content type and private-key format, not ASN.1 itself, and it only asks for DER/BER as designed, so it uses ASN.1.

## RFC5959 (2010) Algorithms for Asymmetric Key Package Content Type

CMS, key management, AES, PBKDF2 → CMS, key management, AES, PBKDF2, RSA, SHA, HMAC

The document is an algorithm profile for protecting AsymmetricKeyPackage and EncryptedPrivateKeyInfo with CMS content types. Under the ruling that choosing algorithms is about those algorithms, RSA, SHA and HMAC (MUST/SHOULD choices in Sections 3.1, 3.2 and 3.4) become about. S/MIME, X.509 and PKI are only mentioned.

- add **RSA** (secondary): The document chooses RSA, RSASSA-PSS and RSAES-OAEP for signature and key transport, and sets RSA key sizes. Quote (3.1. SignedData): "it MUST support the signature scheme RSA [RFC3370] [RFC5754]"
- add **SHA** (secondary): The document chooses SHA-256 as mandatory and SHA-1 as optional hash algorithms. Quote (3.4. AuthenticatedData): "it MUST implement SHA-256 [RFC5754] and SHOULD support SHA-1 [RFC3370]"
- add **HMAC** (secondary): The document chooses HMAC with SHA-256 (MUST) and SHA-1 (SHOULD) for AuthenticatedData. Quote (3.4. AuthenticatedData): "HMAC with SHA-256 [RFC4231] MUST be supported"

## RFC5967 (2010) The application/pkcs10 Media Type

media types, PKI → media types

The document registers the application/pkcs10 media type and updates RFC 2986 with its definition, so media types is about. PKI is only the context: the memo says certification request details and the process of obtaining a certificate are beyond its scope, and the media type simply carries a PKCS #10 request, so PKI is uses.

- remove **PKI** (uses): It carries PKCS #10 requests in a media type and expressly leaves the certification process out of scope, so it uses PKI rather than being about it. Second opinion: **agrees**. The document only defines the application/pkcs10 media type and registration for carrying PKCS #10 requests, and it says certification requests and the process of obtaining a certificate are out of scope. It uses PKI formats rather than being about PKI. The update to RFC 2986 only adds the media type definition.

## RFC6029 (2010) A Survey on Research on the Application-Layer Traffic Optimization (ALTO) Problem

ALTO, P2P → ALTO

RFC 6029 is an IRTF survey of research literature on the ALTO problem, so under the survey ruling the subjects it lists are mentions. Only the document's own subject, ALTO, is about. P2P is the setting the survey covers throughout and is not its own subject, so it is mentions.

- remove **P2P** (mentions): P2P overlays are the setting of the survey and are covered as a recurring theme, but the survey is on ALTO and its listed subjects are mentions. Second opinion: **agrees**. This is a survey of literature on the ALTO problem. Under the ruling on surveys, the subjects it lists or reports on (P2P overlays, DHTs, BitTorrent, Skype) are mentions, and only the survey's overall subject, ALTO, is about. P2P is the setting, not the document's subject.

## RFC6033 (2010) Algorithms for Cryptographic Message Syntax (CMS) Encrypted Key Package Content Type

CMS, AES, RSA → CMS, AES, RSA, SHA

RFC 6033 chooses algorithms (AES Key Wrap with Padding, AES-GCM/CCM, RSA, RSASSA-PSS, SHA-256) for CMS content types, so under the algorithm-choice ruling CMS, AES and RSA are about. SHA-256 is mandated with the signature schemes in Section 5, so SHA is about as well. The other rejected tags are not subjects.

- add **SHA** (secondary): It mandates SHA-256 and recommends SHA-1 for SignedData, an algorithm choice that the ruling counts as about. Quote (5. Signed Data): "implementations MUST support in concert with these signature schemes the hash function SHA-256 [RFC5754] and it SHOULD support the hash function SHA-1"

## RFC6054 (2010) Using Counter Modes with Encapsulating Security Payload (ESP) and Authentication Header (AH) to Protect Group Traffic

ESP, GDOI, AES → ESP, AES

The document chooses how counter-mode algorithms (CTR, GCM, CCM, GMAC) form IVs in ESP/AH for group SAs. That makes it about ESP and AES, and the algorithm-choice ruling applies. GDOI is only an example GKM protocol and the GKMS conventions are generic, so GDOI is mentioned. Camellia and GOST are named only in the list of modes the restriction applies to.

- remove **GDOI** (mentions): GDOI is named as an example GKM protocol and the GKMS requirements are protocol-neutral; the document does not specify or extend GDOI. Second opinion: **agrees**. GDOI is only named as an example GKM protocol (alongside GSAKMP) and a work-in-progress update reference; Section 4's SID-allocation requirements are protocol-neutral GKMS conventions, and the document neither specifies nor extends GDOI.

## RFC6057 (2010) Comcast's Protocol-Agnostic Congestion Management System

congestion control, DOCSIS, QoS → congestion control, QoS

The RFC describes an ISP's network-level congestion management system that deprioritises heavy users via a two-level QoS scheme. Congestion management and QoS are its subject. DOCSIS is the substrate it runs on, used as designed through bootfiles, CMTS ports and PCMM, so it is uses. The rejected tags are used or only mentioned.

- remove **DOCSIS** (uses): The system runs on DOCSIS networks using bootfiles, CMTS ports and bonded channels as designed. It does not extend or analyse DOCSIS. Second opinion: **agrees**. The RFC describes an ISP congestion management system that runs on a DOCSIS network, using CMTS ports, bootfiles and bonded channels as designed. It does not extend, profile or analyse DOCSIS, and Section 2 says the approach could apply to any network type. DOCSIS is used, not the subject.

## RFC6087 (2011) Guidelines for Authors and Reviewers of YANG Data Model Documents

YANG, NETCONF → YANG

The document is a guideline and review checklist for YANG modules, so YANG is about. NETCONF is only the motivation and the access path in the security template, so it is uses. The IANA, XML, IETF process, SSH and MIB tags stay rejected.

- remove **NETCONF** (uses): NETCONF is the protocol that serves YANG content, and the document only says modules are accessed over it, without changing or analysing NETCONF. Second opinion: **agrees**. The guidelines concern writing YANG modules (naming, XPath, data types, IANA, security template); NETCONF is only the protocol that serves the modules and is neither changed nor analysed, so it is uses.

## RFC6091 (2011) Using OpenPGP Keys for Transport Layer Security (TLS) Authentication

TLS, OpenPGP → TLS

The document extends TLS with a cert_type extension and new Certificate message formats, so TLS is about. OpenPGP is only the certificate format carried in TLS: the document defines no OpenPGP content and relies on RFC 4880, so it uses OpenPGP. It also updates the TLS Certificate Types registry, which belongs to TLS itself.

- remove **OpenPGP** (uses): It carries OpenPGP certificates in TLS as RFC 4880 defines them, and does not change or profile OpenPGP. Second opinion: **keep**. The document specifies how OpenPGP certificates, subkey IDs and fingerprints are negotiated and carried in TLS, and it defines a new certificate-type registry value for OpenPGP. It also changes OpenPGP-specific handling, such as requiring a subkey ID and recommending the authentication flag (0x20). That is more than ordinary use of OpenPGP, and a reader on the OpenPGP page would expect it.

## RFC6110 (2011) Mapping YANG to Document Schema Definition Languages and Validating NETCONF Content

YANG, NETCONF, XML → YANG

The document specifies the YANG-to-DSDL mapping and the hybrid schema, so it is about YANG. NETCONF is only the target of validation: it describes how the schemas are applied to NETCONF content, which is use, not analysis. XML is used as the substrate for the schema languages and annotations, so it is uses.

- remove **NETCONF** (uses): NETCONF messages and datastores are the validation target; the document uses NETCONF content without extending or analysing NETCONF itself. Second opinion: **keep**. The title and Section 7 make validating NETCONF content a stated purpose. The document defines validation procedures for datastore contents, <nc:get> and <nc:get-config> replies, RPCs and notifications. It also defines a NETCONF-specific schema library (Appendix B) and handles NETCONF document types in the mapping. That goes beyond merely using NETCONF.
- remove **XML** (uses): It uses XML schema languages and an annotation vocabulary to express constraints, using XML as intended rather than being about XML itself. Second opinion: **agrees**. The document uses XML schema languages (RELAX NG, Schematron, DSRL) and an XML annotation vocabulary to express YANG constraints. It does not change or extend XML. It is about the YANG-to-DSDL mapping, so XML is used as intended.

## RFC6119 (2011) IPv6 Traffic Engineering in IS-IS

IS-IS, traffic engineering, IPv6, GMPLS → IS-IS, traffic engineering

RFC 6119 extends IS-IS with new TLVs and sub-TLVs (types 139, 140, 233; sub-TLVs 12, 13) to carry TE information with IPv6 addresses, so IS-IS and traffic engineering are about. IPv6 is only used as the addressing of those TLVs (the IPv6 SRLG TLV is the counterpart of the GMPLS one), so IPv6 and GMPLS are uses.

- remove **IPv6** (uses): It uses IPv6 addresses to identify TE nodes and links; it does not change or extend IPv6 itself. Second opinion: **agrees**. The document defines IS-IS TLVs and sub-TLVs that carry IPv6 addresses for TE nodes and links. It only uses IPv6 addresses as designed (address scopes are summarised, not changed) and does not extend IPv6 itself.
- remove **GMPLS** (uses): It carries GMPLS SRLG information in an IPv6 form, building on GMPLS's IS-IS extensions without extending GMPLS itself; signalling is out of scope. Second opinion: **keep**. The IPv6 SRLG TLV is the IPv6 counterpart of the GMPLS SRLG TLV (RFC 5307). Section 6 says the extensions let GMPLS LSPs be routed with IPv6 addressing, so this extends GMPLS's IS-IS routing support and GMPLS readers would want it. When in doubt, keep.

## RFC6127 (2011) IPv4 Run-Out and IPv4-IPv6 Co-Existence Scenarios

IPv6 transition, CGN, DS-Lite, NAT64 → IPv6 transition, CGN, DS-Lite, NAT64, IPv4

The document is a scenario overview of IPv4 run-out and IPv4/IPv6 co-existence, with NAT444, distributed NAT, dual-stack lite and NAT64-style translation as the scenarios. The title names IPv4 run-out, so IPv4 is added as about. Tunnelling is only a design element, so it is uses. DNS64, Softwire and Teredo are mentioned in passing.

- add **IPv4** (secondary): IPv4 address depletion is the stated subject, in the title and the abstract, and the document analyses its consequences for address sharing and use. Quote (Abstract): "predicted depletion of the free pool of IPv4 address blocks on a foreseeable horizon has highlighted an urgent need to revisit IPv6 deployment models"

## RFC6135 (2011) An Alternative Connection Model for the Message Session Relay Protocol (MSRP)

MSRP, SDP, NAT traversal → MSRP, NAT traversal

The document defines an alternative MSRP connection model and so is about MSRP. It specifies how SDP a=setup/a=connection are used for MSRP, which is a use of SDP/COMEDIA as designed (RFC 4145), not a change to SDP. NAT traversal is the motivation and the document adds guidance on when to be active or passive, so NAT traversal is kept as about.

- remove **SDP** (uses): It uses the existing COMEDIA a=setup attribute from RFC 4145 in offers and answers as designed, without extending SDP itself. Second opinion: **agrees**. The document defines how MSRP UAs use the existing RFC 4145 a=setup attribute (and forbids a=connection) in offers and answers. It adds no new SDP attribute, value or registry entry and doesn't change SDP, so SDP is used as designed.

## RFC6138 (2011) LDP IGP Synchronization for Broadcast Networks

LDP, OSPF, IS-IS → LDP

The document updates RFC 5443's LDP-IGP synchronization for broadcast networks, so it is about LDP and its interaction with the IGP. The OSPF and IS-IS text only says which LSA or LSP element is withheld, so the IGPs are used rather than analysed or changed. The document does not extend OSPF or IS-IS themselves.

- remove **OSPF** (uses): It describes only when the existing OSPF Router-LSA link is advertised, using OSPF as designed with no change to OSPF itself. Second opinion: **keep**. The RFC specifies new OSPF router behaviour: it withholds the Link Type 2 entry in the Router-LSA until LDP is up. It also adds a cut-edge computation to the intra-area SPF run (Appendix A, based on RFC 2328 §16.1). That changes how OSPF behaves in this setting, so OSPF readers would want it. When in doubt, keep.
- remove **IS-IS** (uses): It describes only when the existing IS Reachability TLV to the pseudonode is advertised, using IS-IS as designed with no change to IS-IS itself. Second opinion: **keep**. The RFC defines new IS-IS behaviour. The LSP is not updated with the (Extended) IS Reachability TLV to the pseudonode until LDP is operational, and the cut-edge SPF check applies too. That is a change to how IS-IS advertises links, not just a use of it, so the page is relevant.

## RFC6160 (2011) Algorithms for Cryptographic Message Syntax (CMS) Protection of Symmetric Key Package Content Types

CMS, AES → CMS, AES, RSA, ECDSA, SHA

The document selects which algorithms (RSA, DSA, ECDSA, DH/ECDH, SHA-256/SHA-1, AES Key Wrap, AES-GCM/CCM) CMS implementations must or should support. Under ruling 1 that choice makes it about each chosen algorithm, so RSA, ECDSA and SHA are added. X.509 and key management are only mentioned.

- add **RSA** (secondary): It chooses RSA signatures and RSA key transport as MUST algorithms and sets RSA key sizes. Quote (2. SignedData): "it MUST support the signature scheme RSA [RFC3370] and SHOULD support the signature schemes RSA Probabilistic Signature Scheme"
- add **ECDSA** (secondary): It chooses ECDSA and ECDH as optional algorithms and requires P-256 keys, so the choice shapes how CMS uses them. Quote (6. Public Key Sizes): "If an implementation supports ECDSA or ECDH, then it MUST support keys on P-256."
- add **SHA** (secondary): It chooses SHA-256 as MUST and SHA-1 as SHOULD for the signature schemes. Quote (2. SignedData): "implementations MUST support the hash function SHA-256 [RFC5754] in concert with these signature schemes"

## RFC6193 (2011) Media Description for the Internet Key Exchange Protocol (IKE) in the Session Description Protocol (SDP)

SDP, IKE, SIP, ICE → SDP, IKE

The document extends SDP with new media formats and attributes (ike-esp, ike-setup, psk-fingerprint) to bootstrap IKE/IPsec using certificate fingerprints, so SDP and IKE are about. SIP is only the signalling carrier ("uses SIP as a name resolution and authentication mechanism"), and ICE is used with a demultiplexing note, not analysed or extended.

- remove **SIP** (uses): SIP is used as designed for INVITE signalling and identity; the document does not change or analyse SIP. Second opinion: **agrees**. SIP is used as the signalling carrier (INVITE, identity, BYE) for the SDP/IKE negotiation; the document explicitly changes nothing in SIP and adds no SIP extension, so SIP is only used.
- remove **ICE** (uses): ICE is used as designed for candidate gathering; the demultiplexing of STUN/IKE/ESP on one path is a usage detail, not new analysis of ICE. Second opinion: **keep**. Sections 5.4 and 5.5 specify how ICE is combined with IKE/UDP-encapsulated ESP: port choice (4500 from the start), allowing arbitrary IKE destination ports, and a demultiplexing algorithm for STUN/IKE/ESP on one ICE path. This goes beyond ordinary ICE use, and the 'combine IKE/IPsec NAT-Traversal with ICE' work is a stated goal, so the tag is kept (in doubt, keep).

## RFC6209 (2011) Addition of the ARIA Cipher Suites to Transport Layer Security (TLS)

ARIA, TLS → ARIA, TLS, SHA

RFC 6209 defines 38 TLS cipher suites using the ARIA block cipher, so ARIA and TLS are about. It also chooses SHA-256/384 for the HMAC and PRF and drops SHA-1 suites, which makes SHA about under the algorithm-choice ruling. Key exchanges, PSK suites and AES GCM rules are reused from other RFCs.

- add **SHA** (secondary): The document deliberately chooses SHA-256/384 for the MAC and PRF and excludes SHA-1 suites, which is algorithm choice for the protocol. Quote (1. Introduction): "The cipher suites include variants using the SHA-2 family of cryptographic hash functions and ARIA Galois counter mode."

## RFC6212 (2011) Authentication-Results Registration for Vouch by Reference Results

email authentication, spam → email authentication

The document registers the VBR method and its properties and result codes in the Authentication-Results registries, so it is about email authentication results. VBR is a domain reputation mechanism, but the document only relays its results in a header and says nothing new about spam handling, so spam is a mention. DKIM appears only in the example.

- remove **spam** (mentions): VBR's reputation purpose is background only; the document just relays results and leaves reactions to local policy. Second opinion: **keep**. VBR is a domain reputation/vouching mechanism for judging whether mail is legitimate, and the document relays VBR query results to filters. Readers of the spam reputation page would want it. When in doubt, keep.

## RFC6219 (2011) The China Education and Research Network (CERNET) IVI Translation Design and Deployment for the IPv4/IPv6 Coexistence and Transition

SIIT, IPv6 transition, DNS64 → IPv6 transition

RFC 6219 describes CERNET's IVI, a stateless IPv4/IPv6 translation and address-mapping scheme, so it is about IPv6 transition. It follows SIIT for header, ICMP and fragmentation translation and defers to RFC 6147 for DNS. SIIT is therefore used (the document applies SIIT as RFC 2765 specifies it) and DNS64 is only used (the DNS behaviour is delegated to RFC 6147). The IVI address mapping and ICMP address handling are IVI's own, but they are part of the transition mechanism.

- remove **SIIT** (uses): The document says header, fragmentation and ICMP translation MUST follow SIIT as specified; it applies SIIT and only changes the addresses, which is its own IVI mapping. Second opinion: **keep**. IVI is a stateless IPv4/IPv6 translation scheme that fills the gap the document says SIIT leaves (address assignment and routing). Section 1.1 analyses SIIT's mapped and compatible addresses, and Sections 3.3-3.6 specify the header, transport, fragmentation and ICMP translation, so SIIT readers would want it.
- remove **DNS64** (uses): The IVI DNS synthesizes AAAA records from A records, but the document defers the technical specification to RFC 6147 and so uses DNS64. Second opinion: **agrees**. Section 4.2 is a short description of AAAA synthesis from A records, and it defers the technical specification to RFC 6147. It adds nothing to DNS64 itself and only uses it as a component of the deployment.
- note: flag: removes SIIT, the tagger's primary tag

## RFC6230 (2011) Media Control Channel Framework

SIP, SDP, MRCP → SIP, SDP

RFC 6230 defines the Media Control Channel Framework: a SIP/SDP-negotiated control channel with its own methods, codes and a new 'cfw-id' SDP attribute. It is a new protocol that runs over SIP and SDP. The SIP tag is kept, and the SDP tag is kept because the document defines a new SDP attribute. MRCP is the wrong subject, because the document is not MRCP.

- remove **MRCP** (wrong-meaning): MRCP is the specific Media Resource Control Protocol for speech services; this generic framework is not MRCP and only shares the media-server-control motivation. Second opinion: **agrees**. MRCP is the specific Media Resource Control Protocol for speech services. RFC 6230 is a generic control channel framework (SYNC/CONTROL/REPORT over a SIP/COMEDIA-negotiated TCP channel) that never defines or extends MRCP. It shares only the media-server-control motivation.

## RFC6239 (2011) Suite B Cryptographic Suites for Secure Shell (SSH)

SSH, ECDSA, X.509, AES → SSH, ECDSA, X.509, AES, elliptic curve, SHA

The document chooses the Suite B algorithms for SSH: ECDH, ECDSA, AES-GCM, SHA-256/384 and X.509 certificates. Under the ruling on algorithm choice, those choices make it about the algorithms as well as SSH. So AES and ECDSA stay, and elliptic curve (ECDH on P-256/P-384) and SHA (SHA-256/384 pairing rules) are added. X.509 is kept. PKI is implied by X.509, and cryptography is implied by the specific tags.

- add **elliptic curve** (secondary): It selects the P-256 and P-384 curves and ECDH key agreement for SSH, which is an algorithm choice and so counts as about. Quote (4. Key Exchange and Server Authentication): "SecSh-B uses ECDH to establish a shared secret value between the client and the server."
- add **SHA** (secondary): It chooses SHA-256 and SHA-384, pairing each with a curve and with the key derivation hash, so this is a choice of hash algorithm. Quote (4.3. Key and Initialization Vector Derivation): "using the hash function specified by the key agreement algorithm (SHA-256 for ecdh-sha2-nistp256 and SHA-384 for ecdh-sha2-nistp384)"

## RFC6240 (2011) Synchronous Optical Network/Synchronous Digital Hierarchy (SONET/SDH) Circuit Emulation over Packet (CEP) MIB Using SMIv2

MIB, pseudowire, SONET → MIB, pseudowire

The document is a MIB module (PW-CEP-STD-MIB) managing CEP pseudowires, so MIB and pseudowire are about. SONET/SDH is the emulated service whose paths, VTs and counters are modelled, but the MIB does not extend or analyse SONET itself; the objects reference RFC 3592 for SONET interfaces, so SONET is uses.

- remove **SONET** (uses): SONET/SDH is the emulated payload whose paths and counters the MIB refers to, but SONET's own definitions (RFC 3592) are reused, not changed or analysed. Second opinion: **agrees**. The MIB manages CEP pseudowires and reuses SONET/SDH definitions from RFC 3592 and the CEP mechanisms of RFC 4842. It adds no new SONET behaviour and offers no analysis of SONET. SONET is the emulated payload, so the document is about pseudowires and the MIB, and SONET is only used.

## RFC6241 (2011) Network Configuration Protocol (NETCONF)

NETCONF, XML, YANG → NETCONF

RFC 6241 is the base NETCONF specification (RPC model, operations, datastores, capabilities, subtree filtering). Its XML encoding is only used as the NETCONF encoding, not changed or specified as XML itself. It also defines the ietf-netconf YANG module, but that is a use of YANG to model the protocol operations.

- remove **XML** (uses): NETCONF encodes its messages and data in XML, which is XML's ordinary use; the document defines no XML itself. Second opinion: **keep**. Beyond encoding messages in XML, the document defines XML-specific mechanisms of its own: an XML namespace and schema registration (Appendix B, Sec. 10.1-10.2), XML subtree filtering with namespace wildcards (Sec. 6), and an XPath filter capability (Sec. 8.9). A reader on the XML page would expect these.
- remove **YANG** (uses): The document uses YANG to express its operations in an appendix module, which is the ordinary use of YANG and not a change to it. Second opinion: **agrees**. The ietf-netconf module (Appendix C) only uses YANG as designed to express NETCONF's own operations. It adds nothing to YANG itself and registers one module in the YANG registry as ordinary use. The document is about NETCONF, not YANG.
- note: uses_also: ABNF: possible quote error

## RFC6245 (2011) Generic Routing Encapsulation (GRE) Key Extension for Mobile IPv4

Mobile IPv4, GRE → Mobile IPv4

The document defines a new Mobile IPv4 registration extension (type 48) carrying the GRE key, so Mobile IPv4 is about. GRE is only used as designed: the Key field from RFC 2890 identifies streams, and the document doesn't change GRE itself, so GRE is uses. The other rejected tags are passing mentions or uses.

- remove **GRE** (uses): It uses GRE's existing Key field as designed to demultiplex streams and does not change GRE's own specification. Second opinion: **agrees**. The document defines a Mobile IPv4 extension that carries a GRE key value and uses GRE's existing Key field (RFC 2890) as designed to demultiplex streams. It does not change or extend GRE's own specification or registries, so GRE is only used; Mobile IPv4 is the subject.

## RFC6281 (2011) Understanding Apple's Back to My Mac (BTMM) Service

NAT-PMP, DNS update, DNS-SD, NAT, IPsec, Kerberos → NAT-PMP, NAT

RFC 6281 describes an implementation that integrates existing protocols "instead of designing new protocols". Its own subject is NAT traversal and reachability for mobile hosts. DNS update, DNS-SD, IPsec, Kerberos and the rejected tags are used as designed or only mentioned; NAT and NAT-PMP stay about because of the NAT traversal section and its unsupported-scenarios analysis.

- remove **DNS update** (uses): BTMM simply uses RFC 2136 updates with leases and TSIG as designed to publish reachability. Second opinion: **agrees**. BTMM sends RFC 2136 updates with leases and TSIG as designed to publish host reachability. It adds nothing to dynamic update itself.
- remove **DNS-SD** (uses): BTMM uses DNS-SD style SRV records to announce hosts in the ordinary way. Second opinion: **agrees**. BTMM publishes SRV/AAAA/A/TXT records under an 'autotunnel' service name in the ordinary way. It does not extend or analyse DNS-SD.
- remove **IPsec** (uses): IPsec ESP and SAs are used as designed to secure the tunnel; the SA destination-address choice is an implementation decision, not new learning about IPsec. Second opinion: **keep**. Section 7.3.2 is a real analysis of SA addressing across NAT and mobility. It sets out three drawbacks of binding SAs to the NAT's IPv4 address (not end-to-end, SAs obsoleted on address change, NAT must do ESP) and chooses the IPv6 ULA instead. That teaches something about IPsec in this setting, and the document also describes ESP and IKE use at length. Borderline, so keep.
- remove **Kerberos** (uses): Kerberos with PKINIT is used as a single sign-on component. Second opinion: **agrees**. Kerberos with PKINIT is used as a single sign-on component in two short paragraphs. There is no extension or analysis of Kerberos.

## RFC6285 (2011) Unicast-Based Rapid Acquisition of Multicast RTP Sessions

RTCP, RTP, SSM, SDP, IPTV → RTCP, RTP

RFC 6285 defines RAMS, which extends RTCP (new RTPFB FMT value, RAMS-R/I/T messages, registries) and adds SDP parameters for a multicast RTP acquisition method. RTCP is about; RTP is implied by it. SDP is only used to signal RAMS. SSM and IPTV are the targeted setting and motivating use case, not subjects. The other rejected tags stay rejected.

- remove **SSM** (uses): The method runs in SSM sessions and coordinates with the join, but does not extend or analyse SSM. Second opinion: **agrees**. RAMS runs in SSM sessions and signals the SFGMP join timing. It does not change, profile or analyse SSM, so SSM is used as designed.
- remove **SDP** (uses): The 'rai' nack parameter and 'rams-updates' attribute are registrations and signalling needed to use SDP for RAMS, with the SDP defined by other documents. Second opinion: **keep**. Section 8 extends SDP itself. It adds a new 'rai' parameter to the rtcp-fb nack syntax and a new 'rams-updates' media attribute, and registers both in SDP's own registries (11.1, 11.2). It also gives SDP requirements and an example. That is an extension of SDP, not ordinary use.
- remove **IPTV** (mentions): IPTV channel change is the motivating use case; the protocol is payload-independent and does not define IPTV service. Second opinion: **agrees**. IPTV channel change is the motivating use case, but the protocol is explicitly payload-independent and does not define IPTV service or operations. IPTV is a mention.

## RFC6294 (2011) Survey of Proposed Use Cases for the IPv6 Flow Label

IPv6, QoS → IPv6

RFC 6294 is a survey of proposals for the IPv6 Flow Label and their consistency with RFC 3697, so IPv6 is about. QoS is the surveyed proposals' recurring theme, but under the survey ruling the subjects listed are mentions; the other rejected tags are likewise only mentioned.

- remove **QoS** (mentions): As a survey, the QoS proposals it lists are mentions even though QoS is a recurring theme; the document's subject is the flow label. Second opinion: **agrees**. This is a survey of flow label proposals, so under the ruling the QoS proposals it lists are mentions. The document's subject is the IPv6 flow label and its conformance to RFC 3697. It learns nothing new about QoS itself.

## RFC6295 (2011) RTP Payload Format for MIDI

RTP payload format, SDP, media types → RTP payload format, media types

RFC 6295 defines the RTP payload format for MIDI, with its recovery journal, its media type registrations and its SDP parameters. The RTP payload format and media types tags stay. SDP is the way the format's parameters are configured, so it is a use of SDP rather than a subject. The document does not change or analyse SDP.

- remove **SDP** (uses): It defines fmtp parameters and example session descriptions for its own payload format, which is the ordinary way SDP is meant to be used, and it does not extend SDP. Second opinion: **agrees**. The document defines fmtp parameters and example session descriptions for its own rtp-midi payload format, which is ordinary SDP use. It doesn't extend SDP or analyse it, so the payload format and media type tags cover it and SDP is only used.

## RFC6301 (2011) A Survey of Mobility Support in the Internet

IP mobility, Mobile IPv6, PMIPv6, NEMO, Mobile IPv4 → IP mobility

RFC 6301 is a survey of Internet mobility support protocols; under the survey ruling, only the document's overall subject (IP mobility) is about. The individual protocols (Mobile IPv6, PMIPv6, NEMO, Mobile IPv4) are surveyed subjects and so only mentions, and the rejected tags stay rejected.

- remove **Mobile IPv6** (mentions): Mobile IPv6 is one surveyed protocol (used as an example in 4.4); under the survey ruling it is a mention. Second opinion: **agrees**. The document is a survey of 18 mobility protocols; under the survey ruling, surveyed subjects are mentions. Mobile IPv6 is used only as the example in 4.4, and the whole-document subject is covered by IP mobility.
- remove **PMIPv6** (mentions): PMIP is one surveyed protocol with its own subsection and a recurring theme, but surveyed subjects are mentions. Second opinion: **agrees**. PMIP is one surveyed protocol (4.16, with 5.3 using it as an example). The survey ruling treats such subjects as mentions even when they recur.
- remove **NEMO** (mentions): NEMO is one short subsection among 18 surveyed protocols. Second opinion: **agrees**. NEMO gets one short subsection (4.7) among many surveyed protocols, so it is a mention under the survey ruling.
- remove **Mobile IPv4** (mentions): Mobile IPv4 is covered briefly alongside Mobile IPv6 in the survey; surveyed subject only. Second opinion: **agrees**. Mobile IPv4 is covered only briefly in 4.4 alongside Mobile IPv6, as one surveyed protocol, so it is a mention.

## RFC6308 (2011) Overview of the Internet Multicast Addressing Architecture

multicast, MADCAP → multicast, addressing

The document is an overview of multicast address allocation and assignment methods, so multicast and addressing are what it is about. Under the survey ruling, MADCAP, SSM, PIM-SM, IPv6, DHCPv6 and IANA assignment are surveyed items and count as mentions.

- remove **MADCAP** (mentions): MADCAP is one surveyed dynamic assignment protocol cited as an example in a survey, so it is only a mention. Second opinion: **keep**. The MADCAP tag covers the MALLOC allocation architecture, which is RFC 2908. This RFC obsoletes RFC 2908 and moves it to Historic, and its sections 2.4 and 3.5 assess dynamic assignment (MADCAP) and conclude it isn't widely deployed. A reader on the MADCAP/MALLOC page would expect this RFC.
- add **addressing** (secondary): The document is about IP multicast address allocation and assignment, which is addressing in its own right, not only multicast routing. Quote (Abstract): "this memo describes the allocation and assignment techniques and mechanisms currently (as of this writing) in use."

## RFC6335 (2011) Internet Assigned Numbers Authority (IANA) Procedures for the Management of the Service Name and Transport Protocol Port Number Registry

IANA, service discovery, transport → IANA, service discovery, transport, DCCP

RFC 6335 is an IANA BCP on managing the service name and port number registry. IANA is the subject. Service names and DNS SRV are only clarified, and transport protocols are only the registry's scope. TCP, UDP, SCTP and DCCP are named as covered transports, and only DCCP's own registry rules are updated. Transport as a topic is partly about port numbers, so it stays.

- add **DCCP** (secondary): Section 10.3 updates the DCCP port and service code registry procedures, which are DCCP's own IANA rules. Quote (10.3. Updates to DCCP Registries): "This document updates the IANA assignment procedures for the DCCP Port Number and DCCP Service Codes Registries"

## RFC6346 (2011) The Address plus Port (A+P) Approach to the IPv4 Address Shortage

IPv4, CGN, softwire → IPv4, CGN, NAT

RFC 6346 defines A+P, an IPv4 address-sharing scheme that extends the IPv4 address with port bits, and positions it against CGN. It is about IPv4 addressing, CGN and NAT. Its tunnelling and SMAP mapping use softwire-style IPv4-in-IPv6 encapsulation and IPv6 transition, but it does not define a softwire protocol.

- remove **softwire** (uses): It uses IPv4-in-IPv6 or other tunnels as a component, and defines no softwire protocol. Second opinion: **keep**. Section 4 defines the SMAP stateless IPv4-in-IPv6 mapping function, with prefix construction, binding and stateless modes, and an IPv6-only migration path. That is itself an IPv4-over-IPv6 tunnelling mechanism, so the document is about softwire-style delivery and does more than use a tunnel.
- add **NAT** (secondary): It analyses NAT placement and the LSN/CPE NAT function, and defines an address-sharing alternative to NAT, so NAT is a real subject beyond CGN. Quote (1.1. Problems with Carrier Grade NATs): "it is essential to create mechanisms to "bypass" NATs in the core, when applicable, and keep the control at the end-user."

## RFC6365 (2011) Terminology Used in Internationalization in the IETF

internationalization, Unicode, character sets, IDN → internationalization

RFC 6365 is a glossary of internationalization terminology, so only the document-wide subject (internationalization) is about. Under ruling 3, the subjects it lists (Unicode, charsets, IDNA terms) are mentions, as are the rejected tags (UTF-8, ASCII, MIME, language tags). Terminology is rejected as implied/not added since the glossary subject is specifically i18n.

- remove **Unicode** (mentions): Unicode is one of the many subjects the glossary lists and defines; under the glossary ruling it is a mention. Second opinion: **agrees**. RFC 6365 is a glossary; Unicode concepts are among many listed terms, and under the ruling, listed subjects in a glossary are mentions. Only internationalization is the document's subject as a whole.
- remove **character sets** (mentions): Charset and CCS terms are glossary entries among many; listed subjects are mentions. Second opinion: **keep**. Charset, CCS, CES, charset identification, IANA charset registration and native charsets (Section 3.3) are central to the document's whole subject of text encoding terminology. Charsets are a core part of internationalization terminology, so a reader browsing character sets would expect this RFC.
- remove **IDN** (mentions): IDNA terms have their own section but the document only lists them and points to RFC 5890; a listed subject in a glossary is a mention. Second opinion: **agrees**. Section 7 only lists IDNA terms and points to RFC 5890 for definitions; it is a glossary entry, so under the ruling it is a mention, not the document's subject.

## RFC6368 (2011) Internal BGP as the Provider/Customer Edge Protocol for BGP/MPLS IP Virtual Private Networks (VPNs)

L3VPN, BGP, route reflection → L3VPN, BGP

The document defines the ATTR_SET BGP path attribute and the procedures for using iBGP as the PE-CE protocol in BGP/MPLS VPNs. It extends BGP and L3VPN (RFC 4364), so both stay. Route reflection is only the model the design follows, so it is a use of RR semantics rather than a change to them.

- remove **route reflection** (uses): It uses route reflection semantics as a conceptual model and says it does not modify them, and it adds nothing to route reflection itself. Second opinion: **agrees**. The document uses route-reflection semantics (split horizon, client-to-client reflection off) as a conceptual model for the route-server design. It defines ATTR_SET and says the route-reflection behaviour is not modified, and it changes nothing in RFC 4456 itself, so it only uses route reflection.

## RFC6379 (2011) Suite B Cryptographic Suites for IPsec

IPsec, AES → IPsec, AES, IKE, ESP, HMAC, elliptic curve

The document defines four Suite B UI suites that fix the algorithm choices for ESP and IKEv2 (AES-GCM/GMAC, HMAC-SHA-256/384, ECP groups). Under the ruling that choosing algorithms for a protocol is about those algorithms, HMAC and elliptic curve are added. IKE and ESP are added because the suites constrain their options.

- add **IKE** (secondary): Each suite constrains the IKEv2 algorithms (encryption, PRF, integrity, DH group), which profiles IKE usage. Quote (3. New UI Suites): "Each of the following UI suites provides choices for ESP (see [RFC4303]) and for Internet Key Exchange (IKEv2)"
- add **ESP** (secondary): Each suite fixes ESP encryption and integrity choices, distinguishing confidentiality-plus-integrity from integrity-only ESP. Quote (3. New UI Suites): "whether the Encapsulating Security Payload (ESP) is to provide both confidentiality and integrity or integrity only"
- add **HMAC** (secondary): The suites choose HMAC-SHA-256 and HMAC-SHA-384 as the IKEv2 PRF and integrity algorithms, which is an algorithm choice. Quote (3.1. Suite "Suite-B-GCM-128"): "Pseudo-random function       HMAC-SHA-256 [RFC4868]"
- add **elliptic curve** (secondary): The suites select the 256-bit and 384-bit random ECP groups for Diffie-Hellman, which is a cryptographic choice. Quote (3.1. Suite "Suite-B-GCM-128"): "Diffie-Hellman group         256-bit random ECP group [RFC5903]"

## RFC6392 (2011) A Survey of In-Network Storage Systems

storage, CDN, HTTP caching, DTN, ICN, NFS, iSCSI, WebDAV, OAuth, P2P → storage

RFC 6392 is a survey of in-network storage systems for DECADE. Under ruling 3, the surveyed systems and protocols (CDN, web cache, DTN, NDN, NFS, iSCSI, WebDAV, OAuth, P2P cache) are only mentions; only storage, the subject of the whole survey, is about.

- remove **CDN** (mentions): CDN is one surveyed system in a survey; its own section does not make the survey about it. Second opinion: **agrees**. RFC 6392 is a survey; CDN is one surveyed system (Section 4.5), a mention under the survey ruling.
- remove **HTTP caching** (mentions): Web cache is one surveyed system among many in a survey. Second opinion: **agrees**. Web cache is one surveyed entry (4.14) in the survey; under the survey ruling that is a mention.
- remove **DTN** (mentions): DTN is one listed system with a short subsection in a survey. Second opinion: **agrees**. DTN is one short surveyed entry (4.6); a mention under the survey ruling.
- remove **ICN** (mentions): NDN and NetInf are surveyed entries only. Second opinion: **agrees**. NDN and NetInf are surveyed entries only (4.7, 4.8); mentions under the survey ruling.
- remove **NFS** (mentions): NFS is a surveyed protocol with its own section, but a survey only mentions its subjects. Second opinion: **agrees**. NFS is a surveyed protocol (5.3); even with its own section it is a mention in a survey.
- remove **iSCSI** (mentions): iSCSI is a surveyed protocol, a mention under the survey ruling. Second opinion: **agrees**. iSCSI is a surveyed protocol (5.2); a mention under the survey ruling.
- remove **WebDAV** (mentions): WebDAV is a surveyed protocol, a mention under the survey ruling. Second opinion: **agrees**. WebDAV is a surveyed protocol (5.5); a mention under the survey ruling.
- remove **OAuth** (mentions): OAuth is included only as a surveyed authorization model. Second opinion: **agrees**. OAuth is included only so its authorization model can be evaluated (5.4); the document says OAuth is not a storage protocol. A mention.
- remove **P2P** (mentions): P2P is the motivating context and a surveyed cache type, but the survey is not about P2P itself. Second opinion: **agrees**. P2P is the motivating context and a surveyed cache type, but the document as a whole surveys in-network storage, so P2P is a mention.

## RFC6402 (2011) Certificate Management over CMS (CMC) Updates

PKI, CMS, X.509, ASN.1 → PKI, X.509

RFC 6402 updates the CMC protocol itself (new controls, attribute, EKUs, SIA type, ASN.1 modules), so PKI is about and CMS is implied by CMC's own CMS-based syntax. X.509 is about because it defines new EKU values and a SIA access method for certificates. The ASN.1 modules only express CMC's data structures, so ASN.1 is uses. TCP, HTTP and IANA are not subjects.

- remove **CMS** (uses): CMC is built on CMS as a component, and the document only defines CMC controls and attributes carried in it. Second opinion: **agrees**. CMC is built on CMS as a component. The document adds CMC controls, an attribute and EKUs, and changes nothing in CMS itself. It only references CMS content types and attributes.
- remove **ASN.1** (uses): The ASN.1 modules merely encode CMC's own data structures; this is using ASN.1 as designed. Second opinion: **keep**. About half the document is the replacement 1988 and 2008 ASN.1 modules for RFC 5272, with new ASN.1 definitions embedded in the text. The first reviewer's reason is that the modules only encode CMC's own structures, which is use of ASN.1. But the modules are a main deliverable, and a reader browsing ASN.1 modules would expect to find them. When in doubt, keep.

## RFC6403 (2011) Suite B Profile of Certificate Management over CMS

PKI, X.509, ECDSA, CMS → PKI, X.509, ECDSA, CMS, HMAC, SHA

RFC 6403 profiles CMC for Suite B certificate enrolment and rekey, and its main content is choosing the algorithms: ECDSA P-256/P-384 with SHA-256/384, and HMAC-SHA256/384 for identity proof and POP Link Witness. Under the ruling that choosing algorithms for a protocol is about those algorithms, HMAC and SHA are added. S/MIME and CMP are only mentioned, and elliptic curve is implied by ECDSA.

- add **HMAC** (secondary): The profile chooses HMAC-SHA256/384 as the MAC for Identity Proof V2 and POP Link Witness V2, which counts as an algorithm choice. Quote (4. Client Requirements: Generating PKI Requests): "macAlgId MUST be HMAC-SHA256 when the hashAlgId is id-sha256, and MUST be HMAC-SHA384 when the hashAlgId is id-sha384"
- add **SHA** (secondary): The profile selects SHA-256 and SHA-384 for signatures, identity proof and POP Link Witness, which counts as an algorithm choice. Quote (4. Client Requirements: Generating PKI Requests): "hashAlgId MUST be id-sha256 or id-sha384 for P-256 certification requests, and MUST be id-sha384 for P-384 certification requests"

## RFC6411 (2011) Applicability of Keying Methods for RSVP Security

RSVP, GDOI, IPsec, RSVP-TE → RSVP, GDOI, IPsec, RSVP-TE, key management

The document analyses keying methods for RSVP hop-by-hop security, including key provisioning and the applicability of IPsec modes and RSVP-TE. Key management is the document's own stated focus, so it is added; GMPLS, PCN and ESP are only named in passing or within the IPsec analysis.

- add **key management** (secondary): The document states it focuses specifically on key management with different key types and covers provisioning methods. Quote (1. Introduction and Problem Statement): "The present document focuses specifically on key management with different key types, including group keys."

## RFC6416 (2011) RTP Payload Format for MPEG-4 Audio/Visual Streams

RTP payload format, codecs, SDP, media types → RTP payload format, codecs, media types

RFC 6416 defines the RTP payload format for MPEG-4 Audio/Visual, including fragmentation rules, media type registrations and SDP parameter mappings. The RTP payload format and media types tags are about the document. SDP is only used to carry the codec parameters, so it is uses. The codecs tag stays, since the document specifies how the codec streams are packetized and signalled.

- remove **SDP** (uses): The document maps media type parameters onto standard SDP rtpmap and fmtp lines and gives declarative examples, but it does not extend SDP itself. Second opinion: **agrees**. The document only maps its media type parameters onto standard SDP m=, a=rtpmap and a=fmtp lines and gives declarative examples. That is ordinary use of SDP, and it adds no new SDP attributes or extensions.

## RFC6436 (2011) Rationale for Update to the IPv6 Flow Label Specification

IPv6, ECMP → IPv6

The document is a rationale for changing the IPv6 flow label specification (RFC 3697), so it is about IPv6 itself. ECMP/LAG load distribution is the motivating use, but the document only names it and defers the ECMP/LAG details to RFC 6438 ("such as the ECMP/LAG usage defined in [RFC6438]"). That makes ECMP a mention. QoS, Diffserv and RSVP are named only as analogies or rejected alternatives.

- remove **ECMP** (mentions): Stateless load distribution is the motivation, but ECMP is named once in passing and its use is defined in RFC 6438, not here. Second opinion: **agrees**. The document is about the IPv6 flow label spec. Stateless load distribution is its motivation, and ECMP appears only once, in passing, as the use RFC 6438 defines. Nothing new is said about ECMP, so it is a mention.

## RFC6476 (2012) Using Message Authentication Code (MAC) Encryption in the Cryptographic Message Syntax (CMS)

CMS, S/MIME → CMS, S/MIME, PBKDF2

The RFC defines authEnc for CMS authenticated-enveloped-data, with S/MIME capability signalling. It also chooses PBKDF2 as the default key-derivation PRF and constrains its parameters (empty salt, iteration count one), which is an algorithm choice and so about PBKDF2. The other algorithms and protocols are examples, test-vector contents or precedents.

- add **PBKDF2** (secondary): The document chooses PBKDF2 as the default PRF and profiles its parameters (empty salt, iteration count one), which is an algorithm choice. Quote (3.1. Rationale): "The PRF used is Password-Based Key Derivation Function 2 (PBKDF2)"

## RFC6501 (2012) Conference Information Data Model for Centralized Conferencing (XCON)

XCON, BFCP, XML → XCON, URI

RFC 6501 specifies the XCON conference object data model: an XML schema extending RFC 4575, plus the xcon and xcon-userid URI schemes. XCON is about. BFCP appears only as a floor-control protocol that the floor elements map onto, so it is mentions. XML is used as the format, not specified. Within URI, the xcon and xcon-userid scheme definitions are about URI.

- remove **BFCP** (mentions): BFCP identifiers are referenced for mapping floor elements, but the document neither defines nor extends BFCP and the model is protocol-neutral. Second opinion: **agrees**. The document defines the XCON conference object; floor elements merely map to BFCP identifiers (conference ID, floor ID, moderator) and the model is protocol-neutral. It neither defines nor extends BFCP, so BFCP is only mentioned.
- remove **XML** (uses): The model is expressed in XML with a RELAX NG schema, which is ordinary use of XML as a data encoding without extending XML itself. Second opinion: **keep**. The document specifies an XML-based format: it defines a new namespace, a normative RELAX NG schema, a non-normative W3C XML Schema, an extensibility mechanism and an XML namespace and schema registration. It extends the RFC 4575 XML format, so it is about XML-based formats, not just ordinary use of XML. When in doubt, keep.
- add **URI** (secondary): It defines and registers the new xcon and xcon-userid URI schemes with syntax, normalization and comparison rules, which is URI scheme work. Quote (3.3.1. Conference Object URI Definition): "XCON-URI = "xcon" ":" [conf-object-id "@"] host"
- note: uses_also: media types: possible quote error

## RFC6502 (2012) Conference Event Package Data Format Extension for Centralized Conferencing (XCON)

XCON, SIP, media types → XCON, media types

The document defines XCON's notification protocol, with new full and partial (XML patch) formats and media type registrations, so XCON and media types are about. It runs as a SIP SUBSCRIBE/NOTIFY event package usage and adds no new SIP behaviour beyond Accept/Content-Type handling, so SIP is uses.

- remove **SIP** (uses): It uses the existing SIP conference event package (SUBSCRIBE/NOTIFY) as designed, only defining new body formats carried in it. Second opinion: **agrees**. The RFC carries XCON notifications over the existing SIP conference event package (SUBSCRIBE/NOTIFY, Accept/Content-Type) as designed. It adds only new body formats and media types. It doesn't change SIP itself, so XCON is the subject and SIP is the substrate.

## RFC6506 (2012) Supporting Authentication Trailer for OSPFv3

OSPFv3, HMAC → OSPFv3, HMAC, SHA, routing security

The RFC defines a non-IPsec Authentication Trailer for OSPFv3 and chooses the HMAC-SHA algorithms, with HMAC-SHA-256 as default. Under the algorithm-choice ruling SHA is about as well as HMAC, and the document secures a routing protocol, so routing security is about. IPsec is only the mechanism it replaces.

- add **SHA** (secondary): The document chooses SHA-1/256/384/512 for the HMAC and mandates SHA-256 as default, which the algorithm-choice ruling counts as about. Quote (4.3. Cryptographic Authentication Procedure): "Implementations of this specification MUST use HMAC-SHA-256 as the default authentication algorithm."
- add **routing security** (secondary): The document secures OSPFv3 packets with cryptographic authentication and replay protection, which is securing a routing protocol. Quote (Abstract): "This document defines an alternative mechanism to authenticate OSPFv3 protocol packets so that OSPFv3 does not only depend upon IPsec for authentication."

## RFC6594 (2012) Use of the SHA-256 Algorithm with RSA, Digital Signature Algorithm (DSA), and Elliptic Curve DSA (ECDSA) in SSHFP Resource Records

DNS, SSH, ECDSA → DNS, SSH, ECDSA, SHA

The RFC updates the SSHFP DNS RR registries to add ECDSA (algorithm 3) and SHA-256 (fingerprint type 2), and it recommends SHA-256 over SHA-1 (section 4.1 and the Security Considerations). Under the algorithm-choice ruling, SHA is about and ECDSA stays about. DNSSEC and IANA are only used or mentioned, and RSA appears only in an example key.

- add **SHA** (primary): It chooses SHA-256 as the fingerprint algorithm and recommends it over SHA-1, which the algorithm-choice ruling counts as about. Quote (4.1. Support for SHA-256 Fingerprints): "MUST prefer a SHA- 256 fingerprint over SHA-1 if both are available for a server."

## RFC6611 (2012) Mobile IPv6 (MIPv6) Bootstrapping for the Integrated Scenario

Mobile IPv6, DHCPv6, AAA → Mobile IPv6

The document specifies Mobile IPv6 home agent discovery for the integrated bootstrapping scenario. It assembles DHCPv6 options from RFC 6610 and AAA attributes from RFC 5447 and defines no new DHCPv6 or AAA behaviour, so those two are uses. Mobile IPv6 stays about.

- remove **DHCPv6** (uses): It carries home agent information in DHCPv6 messages using options defined in RFC 6610, using DHCPv6 as designed. Second opinion: **agrees**. The document uses DHCPv6 as designed, carrying home agent info in the RFC 6610 options through the standard relay/server exchange. It defines nothing new in DHCPv6 itself; the subject is Mobile IPv6 bootstrapping.
- remove **AAA** (uses): It relies on AAA to deliver home agent information to the NAS using attributes defined in RFC 5447, without defining anything new about AAA. Second opinion: **agrees**. AAA only delivers home agent info to the NAS using the RFC 5447 attributes. The document adds nothing to AAA and does no analysis of it. AAA is used, not the subject.

## RFC6632 (2012) An Overview of the IETF Network Management Standards

network management, SNMP, MIB, syslog, IPFIX, NETCONF, YANG, RADIUS, Diameter, performance measurement, CAPWAP, ANCP, ACAP, DHCP, COPS, energy management → network management

RFC 6632 is an overview/survey of IETF network management standards (Abstract and Section 1.1), so under ruling 3 only the document-wide subject, network management, is about; the protocols it surveys are mentions. Sections for SNMP, syslog, IPFIX, NETCONF and the like are catalogue entries, not specifications.

- remove **SNMP** (mentions): A surveyed protocol with its own section, which ruling 3 treats as a mention in a survey. Second opinion: **agrees**. Section 2.1 is long, but it is one surveyed protocol in an overview document. It defines nothing new about SNMP, and ruling 3 makes surveyed subjects mentions.
- remove **MIB** (mentions): MIB modules are surveyed as data models; the document does not itself define any. Second opinion: **agrees**. Section 4 catalogues MIB modules by layer and FCAPS task and defines none of its own. That is a catalogue listing, so it is a mention.
- remove **syslog** (mentions): Surveyed protocol with a dedicated section, but the document is a survey. Second opinion: **agrees**. Section 2.2 summarises existing syslog RFCs in a survey. The document adds nothing to syslog.
- remove **IPFIX** (mentions): Surveyed protocol in a survey document. Second opinion: **agrees**. Section 2.3 reports on IPFIX/PSAMP RFCs as one surveyed item. It is not an IPFIX specification or analysis.
- remove **NETCONF** (mentions): Surveyed protocol in a survey document. Second opinion: **agrees**. Section 2.4.1 summarises NETCONF and its extensions in an overview of standards. It is a mention under ruling 3.
- remove **YANG** (mentions): Surveyed modelling language in a survey document. Second opinion: **agrees**. Section 2.4.2 describes YANG's properties as one entry in the survey. The document does not define or extend YANG.
- remove **RADIUS** (mentions): Surveyed protocol in a survey document. Second opinion: **agrees**. Section 3.5 lists RADIUS RFCs as one surveyed protocol. The document does not change or analyse RADIUS.
- remove **Diameter** (mentions): Surveyed protocol in a survey document, even though its section is the longest. Second opinion: **agrees**. Section 3.6 is the longest protocol section, but it still only reports on existing Diameter RFCs. Ruling 3 covers recurring or prominent subjects in a survey.
- remove **performance measurement** (mentions): IPPM and OWAMP/TWAMP are surveyed, and performance management is one FCAPS category. Second opinion: **agrees**. IPPM, OWAMP/TWAMP and performance management are one section and one FCAPS category in a survey. The document as a whole is not about performance measurement.
- remove **CAPWAP** (mentions): Surveyed protocol in a survey document. Second opinion: **agrees**. Section 3.7 is a short survey entry on CAPWAP, which makes it a mention.
- remove **ANCP** (mentions): Surveyed protocol in a survey document. Second opinion: **agrees**. Section 3.8 is a short survey entry on ANCP, which makes it a mention.
- remove **ACAP** (mentions): Surveyed protocol in a survey document. Second opinion: **agrees**. Section 3.9 is a short survey entry on ACAP, which makes it a mention.
- remove **DHCP** (mentions): Surveyed mechanism in a survey document. Second opinion: **agrees**. Section 3.1.1 reports on DHCP as an address management mechanism in a survey. The document does not extend DHCP.
- remove **COPS** (mentions): Surveyed protocol, noted as not recommended, in a survey document. Second opinion: **agrees**. Section 3.3.2 notes COPS-PR and says it is not recommended, which is a survey mention. The appendix also leaves COPS out of its tables.
- remove **energy management** (mentions): Only an appendix describing new EMAN work, listed as one of the surveyed items. Second opinion: **agrees**. Appendix B only describes EMAN work in progress as one new-work item. It is not the subject of the document as a whole.

## RFC6643 (2012) Translation of Structure of Management Information Version 2 (SMIv2) MIB Modules to YANG Modules

YANG, MIB, NETCONF → YANG, MIB

The document defines the SMIv2-to-YANG translation and the ietf-yang-smiv2 extension module, so it is about YANG and MIB/SMI. NETCONF is only the access protocol (config false read-only access, and a deviation example). It does not change or analyse NETCONF, so NETCONF is uses.

- remove **NETCONF** (uses): NETCONF is merely the protocol over which the generated read-only YANG modules are accessed; the persistency discussion in Section 11 explains the translation choice but does not change or analyse NETCONF. Second opinion: **agrees**. The document translates SMIv2 into read-only YANG modules; NETCONF is only the access protocol. Section 11 notes SNMP/NETCONF persistency differences but doesn't change or analyse NETCONF in any new way, so it only uses NETCONF.

## RFC6664 (2012) S/MIME Capabilities for Public Key Definitions

S/MIME, ASN.1, RSA, elliptic curve → S/MIME, RSA, elliptic curve

The document defines S/MIME capability types for public keys and an RSASSA-PSS signature capability, so S/MIME is about. Under the algorithm-choice ruling, RSA and elliptic curve stay about, since it defines capabilities that select key sizes, curves and PSS parameters. ASN.1 is only the notation for the types, so it is uses. The rejected tags are mentions or implied.

- remove **ASN.1** (uses): ASN.1 is used to express the capability types and modules as designed, not changed or analysed. Second opinion: **keep**. The document's abstract says it defines S/MIME Capability types for ASN.1 encoding. It specifies new ASN.1 types and supplies normative 1988 and informative 2008 modules, with a section on ASN.1 notation. That is specifying ASN.1 modules and types, which the tag covers, so a reader browsing ASN.1 would expect it. It does more than use ASN.1 as designed.

## RFC6669 (2012) An Overview of the Operations, Administration, and Maintenance (OAM) Toolset for MPLS-Based Transport Networks

MPLS-TP, OAM, performance measurement → MPLS-TP, OAM

RFC 6669 is an overview and cross-reference guide to the MPLS-TP OAM toolset. It is about MPLS-TP OAM as a whole, so MPLS-TP and OAM stay. Under the ruling on surveys and catalogues, the individual tools it lists (loss/delay measurement, BFD, route tracing, pseudowires, GMPLS) are mentions, because the document only points to the RFCs that define them.

- remove **performance measurement** (mentions): Loss and delay measurement is one listed function in the catalogue, pointing to RFC 6374/6375, so it is a mention rather than the document's subject. Second opinion: **agrees**. The document is an overview/catalogue of the MPLS-TP OAM toolset. Loss and delay measurement is one listed function (Sections 3.8, 3.9, 5.6) that points to RFC 6374/6375. Under the survey/catalogue ruling, listed subjects are mentions. The document as a whole is about OAM and MPLS-TP, and those tags stay.

## RFC6682 (2012) RTP Payload Format for Raptor Forward Error Correction (FEC)

RTP payload format, Raptor, FECFRAME, media types, SDP → RTP payload format, Raptor, FECFRAME, media types

The RFC defines the RTP payload format and media types for Raptor repair flows in FECFRAME, so RTP payload format, Raptor, FECFRAME and media types are about. SDP is used as required for the payload format (Sections 7-9, 11), which is ordinary use, not about SDP itself.

- remove **SDP** (uses): SDP mapping, offer/answer and fmtp usage follow RFC 4855 in the ordinary way for a payload format, without defining new SDP behaviour. Second opinion: **agrees**. Sections 7-9 and 11 only map the media type onto SDP via RFC 4855's a=fmtp rule and restate ordinary offer/answer and declarative handling. They define no new SDP attributes or behaviour, so this is ordinary use of SDP, not a document about it.

## RFC6695 (2012) Methods to Convey Forward Error Correction (FEC) Framework Configuration Information

FECFRAME, RTSP, SIP → FECFRAME, RTSP

The document is about conveying FEC Framework Configuration Information using existing signaling protocols (SAP, SIP, RTSP). Its only protocol extension is the RTSP 'FEC-protection-needed' option tag, so RTSP is about. SIP is used with its ordinary offer/answer model and no new SIP elements are defined, so SIP is uses.

- remove **SIP** (uses): SIP's existing SDP offer/answer is used as designed to carry the configuration, with no SIP changes defined. Second opinion: **agrees**. Section 5.2.1 only says SIP's existing SDP offer/answer is reused to carry the FEC configuration. It defines no SIP change and learns nothing new about SIP, so SIP is only used. The RTSP option tag is the only protocol extension, and RTSP stays tagged.

## RFC6764 (2013) Locating Services for Calendaring Extensions to WebDAV (CalDAV) and vCard Extensions to WebDAV (CardDAV)

CalDAV, CardDAV, DNS-SD → CalDAV, CardDAV

The document specifies how CalDAV/CardDAV clients discover services, updating RFC 4791 and RFC 6352 (new SRV labels, well-known URI registrations, bootstrapping). DNS-SD is used as designed (SRV/TXT with a new "path" key), so it is uses. HTTP, WebDAV, TLS, DNS and URI are used as designed.

- remove **DNS-SD** (uses): It uses SRV and TXT records per RFC 6763 as designed to locate services, and only defines a service-specific TXT key and labels, not changing DNS-SD itself. Second opinion: **agrees**. The document uses SRV and TXT records as RFC 6763 designed them. It registers CalDAV service labels, service names and a "path" TXT key, which is ordinary use of DNS-SD by a protocol. It doesn't change or extend DNS-SD itself. CalDAV and CardDAV are what it's about.
- note: uses_also: web linking: possible quote error

## RFC6791 (2012) Stateless Source Address Mapping for ICMPv6 Packets

ICMP, SIIT, traceroute → ICMP, SIIT

The document updates RFC 6145's stateless IP/ICMP translation with a source-address mapping for ICMPv6 messages, so SIIT and ICMP are about. Traceroute motivates the design, but the document only names it as a consumer of the result; it learns nothing new about traceroute, so traceroute is mentions.

- remove **traceroute** (mentions): Traceroute and MTR are named as consumers of the translated messages and as a motivation, but the document does not analyse or change traceroute. Second opinion: **agrees**. Traceroute and MTR are only named as consumers of the translated ICMP messages and as a motivation for the address choice. The document specifies ICMP/SIIT source address mapping. It doesn't change traceroute or analyse its behaviour in any new way.

## RFC6796 (2012) A User Agent Profile Data Set for Media Policy

SIP, XML, SDP → SIP

RFC 6796 defines the MPDF XML format for SIP session info and session policy documents, so SIP stays about. XML is used to encode the format (schema, namespace), which is ordinary use of XML. SDP is used for a mapping, not extended or analysed.

- remove **XML** (uses): The format is expressed in XML with a RELAX NG schema and namespace, which is ordinary use of XML as a data encoding. Second opinion: **agrees**. MPDF is expressed in XML with a RELAX NG schema, namespace and media type. That is ordinary use of XML as an encoding, and the document doesn't extend or profile XML itself.
- remove **SDP** (uses): Section 4.1 maps SDP descriptions and offer/answer into session info documents; it uses SDP as designed without changing or analysing it. Second opinion: **agrees**. Section 4.1 maps SDP descriptions and offer/answer onto session info documents. That uses SDP as designed. It adds no SDP attributes or extensions and doesn't analyse SDP, so the document is about SIP session policy, not SDP.

## RFC6836 (2013) Locator/ID Separation Protocol Alternative Logical Topology (LISP+ALT)

LISP, BGP → LISP

RFC 6836 specifies LISP+ALT, a LISP mapping-lookup overlay, so LISP is about. It builds the ALT with BGP and GRE as designed, with BGP "without modification" (Section 6.2), so BGP is uses and GRE is uses. Its BGP considerations (ASNs, SAFI, aggregation) apply BGP rather than change or analyse it.

- remove **BGP** (uses): BGP is used unmodified as the overlay's routing protocol; the document says LISP+ALT 'may be implemented using BGP without modification', so it builds on BGP as intended. Second opinion: **keep**. The document goes beyond simply using BGP. It profiles BGP for the ALT overlay and gives guidance on ASN allocation (Section 6.1), SAFI considerations (Section 6.2), aggregation rules, dampening (Section 7.3) and BGP security (Section 9.3). It also changes how BGP is applied, so a reader browsing BGP would expect to find it.

## RFC6901 (2013) JavaScript Object Notation (JSON) Pointer

JSON, URI → JSON

RFC 6901 specifies JSON Pointer, a syntax for addressing values in JSON documents, so JSON is about. Its URI fragment section only defines how the pointer is encoded as a fragment identifier, which is ordinary use of URIs, not about URIs.

- remove **URI** (uses): It defines a fragment identifier representation for JSON Pointer, using URI fragments as designed rather than changing or analysing URIs. Second opinion: **agrees**. Section 6 only says how a JSON Pointer is encoded into a URI fragment (UTF-8, percent-encoding per RFC 3986) and that media types must opt in. That is ordinary use of URI fragments, and it adds nothing new to URI itself. The document is about JSON Pointer, a JSON addressing syntax.

## RFC6910 (2013) Completion of Calls for the Session Initiation Protocol (SIP)

SIP, SIMPLE → SIP

RFC 6910 defines the SIP Completion of Calls service: a new call-completion event package, new SIP URI and Call-Info parameters, and caller's agent and callee's monitor behaviour, so it is about SIP. SIMPLE is carried only because it uses PUBLISH and PIDF presence for suspend/resume, which is ordinary use, not a SIMPLE specification. PIDF, ABNF and media types are used as designed, and PSTN interop is a design aim rather than the subject.

- remove **SIMPLE** (uses): It uses SIP presence (PUBLISH with PIDF) and SIP events as designed to suspend and resume requests, without extending SIMPLE itself. Second opinion: **agrees**. The document defines a new SIP event package for call completion and uses existing SIP events and PUBLISH with PIDF presence as designed for suspend and resume. It adds no SIMPLE extension, event package for presence, or PIDF change, so SIMPLE is only used.

## RFC6914 (2013) SIMPLE Made Simple: An Overview of the IETF Specifications for Instant Messaging and Presence Using the Session Initiation Protocol (SIP)

SIMPLE, instant messaging, MSRP, PIDF → SIMPLE, instant messaging

The document is a guide that catalogues the SIMPLE suite ("This document serves as a guide to the SIMPLE suite of specifications"). Under the survey/catalogue ruling, only the suite as a whole, SIMPLE and its instant-messaging and presence scope, is about. MSRP and PIDF are catalogued entries and so are mentions.

- remove **MSRP** (mentions): MSRP is one catalogued specification in a survey subsection, not the document's subject. Second opinion: **agrees**. RFC 6914 is a survey/guide to the SIMPLE suite. Under the ruling on surveys and catalogues, subjects it lists are mentions. MSRP has only a subsection of catalogued entries, so it is not the document's subject.
- remove **PIDF** (mentions): PIDF and its extensions are listed entries in a survey subsection, not the document's subject. Second opinion: **agrees**. This is a survey/catalogue of SIMPLE specifications. PIDF and its extensions are listed entries in a subsection, and by the survey ruling they are mentions. The document as a whole is about SIMPLE.

## RFC6936 (2013) Applicability Statement for the Use of IPv6 UDP Datagrams with Zero Checksums

UDP, UDP-Lite, tunneling, IPv6 → UDP, UDP-Lite, tunneling, IPv6, checksum

RFC 6936 is an applicability statement for zero UDP checksums over IPv6, for tunnel encapsulations, with requirements on IPv6 nodes (section 4) and on tunnel protocols (section 5). All four carried tags are about; the Abstract's examination of the UDP transport checksum's role makes `checksum` about too. NAT, firewall, GRE, ECMP and AMT are only middlebox constraints, comparison alternatives or motivating examples.

- add **checksum** (secondary): The document is about the role and omission of the UDP/Internet transport checksum, and what protects integrity when it is absent. Quote (Abstract): "it examines the role of the IPv6 UDP transport checksum"

## RFC6940 (2014) REsource LOcation And Discovery (RELOAD) Base Protocol

P2PSIP, ICE, P2P → P2PSIP, P2P

RFC 6940 is the RELOAD base protocol: a P2P overlay with DHT storage, routing, a Chord topology plug-in, security, and enrollment. ICE is used in a profile (Section 6.5.1.3) but the document defines RELOAD's Attach and does not extend ICE, so ICE is uses. P2PSIP and P2P stay about. TLS, DTLS, STUN and TURN are used as designed. X.509 and XML are used for credentials and configuration. The mandatory SHA-1/SHA-256 and RSA choices are minor.

- remove **ICE** (uses): The ICE profile only uses ICE as designed to set up RELOAD connections, with a binary encoding in place of SDP, and the document does not change ICE itself. Second opinion: **keep**. Section 6.5.1.3 defines an explicit "profile of ICE" for RELOAD. It replaces SDP with a binary encoding, skips the verification procedures, fixes the controlling and controlled roles, forbids subsequent offers, and adds No-ICE. Under the review's own test, profiling or constraining X is about X, so this is more than using ICE as designed.

## RFC6951 (2013) UDP Encapsulation of Stream Control Transmission Protocol (SCTP) Packets for End-Host to End-Host Communication

SCTP, UDP, NAT → SCTP, NAT

The RFC specifies UDP encapsulation of SCTP, extending SCTP stacks, and motivates it mainly by legacy NAT traversal. SCTP and NAT stay about. UDP is the substrate it is carried over, so it is uses. The other rejected tags are mentions or uses.

- remove **UDP** (uses): UDP is used as the encapsulation substrate in the ordinary way, with port 9899 and header and checksum handling, so UDP is only used. Second opinion: **agrees**. The document is about SCTP: it encapsulates SCTP in UDP in the ordinary way, using the registered port 9899 and the standard UDP header and checksum. It does not extend, profile or analyse UDP, so UDP is only used. The substrate stays uses, and the SCTP tag already covers the document.

## RFC6955 (2013) Diffie-Hellman Proof-of-Possession Algorithms

PKI, elliptic curve, ASN.1 → PKI, elliptic curve, HMAC, SHA

The RFC defines DH/ECDH proof-of-possession algorithms for certification requests, which makes it about PKI and elliptic curve. It also chooses HMAC and SHA-2 variants for each algorithm instance and assigns OIDs, so under the algorithm-choice ruling HMAC and SHA are about. The ASN.1 modules only encode the structures, so ASN.1 is uses.

- remove **ASN.1** (uses): The ASN.1 types, OIDs and modules only express the algorithms' data structures in ASN.1 as intended, so this is use rather than a document about ASN.1. Second opinion: **agrees**. The ASN.1 types, OIDs and modules only express the POP algorithms' structures in ASN.1 as intended. The document defines no new ASN.1 encoding rules or notation, so it uses ASN.1 and is not about it.
- add **HMAC** (secondary): The document chooses HMAC paired with specific SHA-2 hashes as the MAC for the Static DH/ECDH POP algorithms and defines OIDs for each. Quote (1.1. Changes since RFC 2875): "using HMAC paired with the SHA-224, SHA-256, SHA-384, and SHA-512"
- add **SHA** (secondary): Choosing and parameterizing the SHA-1/SHA-2 hash for each algorithm instance, with an OID per hash, is algorithm choice. Quote (4.1. ASN.1 Encoding): "This OID identifies the Static DH POP algorithm that uses SHA-256"

## RFC6967 (2013) Analysis of Potential Solutions for Revealing a Host Identifier (HOST_ID) in Shared Address Deployments

NAT, privacy, Ident, HIP, TCP → NAT, privacy, Ident, TCP

The document analyses candidate mechanisms for revealing a HOST_ID under shared addresses (CGN, proxies, A+P), with a dedicated privacy section. NAT, privacy, TCP (option analysis) and Ident (repurposing analysis) are genuinely analysed. HIP gets a two-line description and a short dismissal, so it is only mentioned.

- remove **HIP** (mentions): HIP is one listed candidate with a two-line description and a brief dismissal; nothing new is learnt about HIP. Second opinion: **agrees**. The document is an analysis/survey of nine candidate mechanisms. Under the ruling on surveys, listed subjects are mentions. HIP gets a short section (4.7) that says only that it needs both ends HIP-enabled and is not viable, so nothing new is learnt about HIP.

## RFC7049 (2013) Concise Binary Object Representation (CBOR)

CBOR, JSON → CBOR

RFC 7049 is the CBOR specification; CBOR is about. JSON is the base of the data model, but the document defines CBOR rather than JSON, and the conversion advice in Section 4 is a use of JSON, not an analysis that teaches something new about it. The ASN.1 comparison is in a survey-style appendix, so it is only a mention. The IANA registries are created for CBOR's own code points, but this is ordinary registration, not a document about IANA.

- remove **JSON** (uses): CBOR's data model is built on JSON's and the document gives non-normative conversion advice, but it does not specify, extend or analyse JSON. Second opinion: **agrees**. CBOR defines its own binary format. Its JSON data model basis and the non-normative Section 4 conversion advice use or relate to JSON as designed, and the document does not extend, profile or analyse JSON. A reader on the JSON page would not look for it there.

## RFC7050 (2013) Discovery of the IPv6 Prefix Used for IPv6 Address Synthesis

DNS64, special-use domain names, DNSSEC, NAT64 → DNS64, special-use domain names, NAT64

The RFC specifies a DNS64/NAT64 prefix discovery method built on the reserved name ipv4only.arpa, which it registers in .arpa and in the IPv4 special-purpose registry. It is about DNS64 and special-use names; it uses DNSSEC for validation and sits within NAT64 deployments without changing NAT64.

- remove **DNSSEC** (uses): It signs and validates records with DNSSEC as designed, without changing or analysing DNSSEC itself. Second opinion: **keep**. The document goes beyond simply using DNSSEC: it defines DNSSEC requirements for the network and for the node (Sections 3.1.1 and 3.1.2), a validation procedure for discovered prefixes, and analyses what DNSSEC validation does and doesn't establish (not valid for WKP, doesn't prove the node is at the intended network). A reader browsing DNSSEC would expect it, so it is about DNSSEC.

## RFC7094 (2014) Architectural Considerations of IP Anycast

anycast, DNS → anycast

The document is an IAB architectural analysis of IP anycast, so anycast is about. It also reviews anycast history and surveys many protocols' uses, so DNS (a recurring theme, Section 2.3) is a mention under the survey ruling. Rejected tags are only mentioned or used in passing.

- remove **DNS** (mentions): DNS anycast is one of several surveyed uses (history, Section 2.3); under the survey ruling a recurring theme is a mention, and the document is not about DNS itself. Second opinion: **agrees**. The document is about IP anycast architecture; DNS anycast (Section 2.3, RFC 3258, NSID) is one surveyed use among 6to4, NTP, PIM and IPv6 history, so under the survey ruling it is a mention, not what the document is about.

## RFC7111 (2014) URI Fragment Identifiers for the text/csv Media Type

CSV, URI, media types → CSV, media types

RFC 7111 defines fragment identifiers for text/csv and updates the text/csv registration, so CSV is about. URI fragment identifier syntax is defined for a media type, which is not a change to URI itself, so URI is uses. The media type registration is amended, so media types stays about.

- remove **URI** (uses): It defines a media-type-specific fragment scheme as URI generic syntax intends, without changing URI itself. Second opinion: **keep**. The document's subject is URI fragment identifiers. It defines new fragment syntax (ABNF), processing rules, error handling and incremental deployment. A reader browsing URI fragment specifications, such as RFC 5147 for text/plain, would expect it and be glad to find it. I'm not confident enough that this is only ordinary use of URI, so I'm keeping the tag.

## RFC7115 (2014) Origin Validation Operation Based on the Resource Public Key Infrastructure (RPKI)

RPKI, BGP → RPKI

The document is an operational BCP for deploying RPKI-based origin validation (caches, ROA issuance, TALs, Ghostbusters, validation states), so RPKI is about. BGP is only the protocol whose announcements are validated and whose Local-Preference is set by local policy; the document uses BGP as designed and does not change or analyse it.

- remove **BGP** (uses): Local-Preference mapping and AS_PATH ordering are ordinary BGP policy use; the document doesn't change or analyse BGP itself. Second opinion: **keep**. This is operational guidance for BGP origin validation, and Section 5 is BGP policy advice: Local-Preference encoding, ordering against AS_PATH, privilege-escalation risks and a MUST for router options. It also covers four-octet AS support and traffic shifts. That goes beyond using BGP as designed, and BGP operators would want it on the BGP page.

## RFC7183 (2014) Integrity Protection for the Neighborhood Discovery Protocol (NHDP) and Optimized Link State Routing Protocol Version 2 (OLSRv2)

NHDP, OLSR, HMAC → NHDP, OLSR, HMAC, SHA

The document updates NHDP (RFC 6130) and OLSRv2 (RFC 7181) to mandate integrity and replay protection, and it chooses HMAC-SHA-256 as the mandatory-to-implement ICV ("MUST support an HMAC-SHA-256 ICV TLV"). Under the algorithm-choice ruling, HMAC is about, and SHA is about because SHA-256 is the chosen hash. MANET and routing security are ancestors of the carried tags.

- add **SHA** (secondary): The document chooses SHA-256 as the hash function (hash-function := 3 (SHA-256)), and under the algorithm-choice ruling that choice makes it about SHA. Quote (6.1. Message Content): "hash-function := 3 (SHA-256)"
- note: verdict 'keep' but the judgements change

## RFC7192 (2014) Algorithms for Cryptographic Message Syntax (CMS) Key Package Receipt and Error Content Types

CMS, AES → CMS, AES, RSA, ECDSA, SHA

The document chooses which cryptographic algorithms (RSA, RSASSA-PSS, DSA, ECDSA, SHA-256, AES-CBC, AES Key Wrap, AES-GCM/CCM) CMS implementations must support for the key package receipt and error content types. Under the ruling that algorithm choice makes a document about the algorithm, RSA, SHA and ECDSA are added, and CMS and AES are kept.

- add **RSA** (secondary): It chooses RSA signatures, RSA key transport and RSAES-OAEP as MUST or SHOULD items, with key-size requirements; this is algorithm choice. Quote (2. SignedData): "it MUST support the signature scheme RSA [RFC3370]"
- add **ECDSA** (secondary): It chooses ECDSA as an optional signature algorithm and requires P-256 keys if ECDSA is supported. Quote (6. Public Key Sizes): "If an implementation supports ECDSA or ECDH, then it MUST support keys on the P-256 curve [RFC6090]."
- add **SHA** (secondary): It chooses SHA-256 as the required hash and SHA-1 as a recommended one for signatures. Quote (2. SignedData): "implementations MUST support the hash function SHA-256 [RFC5754] in concert with these signature schemes"

## RFC7201 (2014) Options for Securing RTP Sessions

SRTP, RTP, MIKEY, DTLS, key management → SRTP, RTP

RFC 7201 is a survey of mechanisms for securing RTP, with guidance for developers; SRTP is the central mechanism and RTP the overall subject. Under the survey ruling, the keying options and alternative mechanisms it catalogues (MIKEY, DTLS, key management, IPsec, TLS, etc.) are mentions.

- remove **MIKEY** (mentions): MIKEY is one catalogued key management option in a survey, with its own subsection but not the document's subject. Second opinion: **agrees**. RFC 7201 is a survey of RTP security options, and under the ruling surveyed subjects are mentions. MIKEY gets one subsection (3.1.2) and the document specifies nothing new about it.
- remove **DTLS** (mentions): DTLS-SRTP and RTP over DTLS are surveyed options among several; in a survey they are mentions. Second opinion: **agrees**. DTLS-SRTP and RTP over DTLS are two surveyed options (3.1.1, 3.5) in an overview. The document only describes how DTLS is used and adds nothing new about DTLS, so it is a mention.
- remove **key management** (mentions): Keying options are a recurring theme of a survey, but the document as a whole is about securing RTP, not key management. Second opinion: **agrees**. The document is about securing RTP sessions overall. Keying options are one recurring theme within the survey, and the ruling treats such themes as mentions.

## RFC7209 (2014) Requirements for Ethernet VPN (EVPN)

EVPN, VPLS → EVPN

The document is a requirements document for EVPN, which defines the requirements for the technology, so EVPN is about. VPLS is the incumbent whose limitations motivate the requirements; it is not itself being changed or analysed in a new way, so it is mentions. L2VPN is an ancestor of EVPN, so it is implied.

- remove **VPLS** (mentions): VPLS is cited as the existing solution whose limitations motivate the requirements; the document specifies nothing about VPLS itself and is not a VPLS analysis. Second opinion: **agrees**. The document specifies requirements for EVPN, a new solution, and cites VPLS only as the existing technology whose limitations motivate them. It does not change, profile or specify VPLS, and it isn't a real analysis of VPLS from which something new is learnt, so VPLS is a mention.

## RFC7212 (2014) MPLS Generic Associated Channel (G-ACh) Advertisement Protocol

MPLS, MPLS-TP → MPLS, MPLS-TP, HMAC

The RFC defines GAP, a new protocol running over the MPLS G-ACh, so MPLS is about. HMAC is chosen as the authentication algorithm (HMAC-SHA-1 must be supported, HMAC-SHA-256 may be), which by the algorithm-choice ruling makes HMAC about. MPLS-TP is only a use case plus address family allocations, so it is kept.

- add **HMAC** (secondary): Section 6 chooses HMAC-SHA-1 (mandatory) and HMAC-SHA-256 as the authentication algorithms and specifies the MAC computation, which is an algorithm choice for the protocol. Quote (6.1. Authentication Key Identifiers): "At present, the following values MAY be supported: HMAC-SHA-1, HMAC- SHA-256.  HMAC-SHA-1 MUST be supported."
- note: uses_also: IANA is a topic, not a technology

## RFC7246 (2014) Multipoint Label Distribution Protocol In-Band Signaling in a Virtual Routing and Forwarding (VRF) Table Context

LDP, PIM, L3VPN → LDP

The RFC extends mLDP in-band signaling (RFC 6826) to a VRF context by defining four new LDP MP opaque value TLVs and registering their code points in the LDP MP Opaque Value registry. So it is about LDP (mLDP). PIM is used as the non-MPLS-region protocol being mapped, not extended. L3VPN/VRF is the context but the document says it is aimed at non-MVPN uses and does not change L3VPN.

- remove **PIM** (uses): PIM Join(S,G) and bidir trees are the inputs that are converted to mLDP; the document does not change PIM itself. Second opinion: **keep**. The document specifies how PIM source-specific and bidir trees (S/RPA, G) are mapped onto mLDP LSPs and back at the region boundary, so PIM is the thing being carried and a PIM reader would want it. Given the doubt, keep.
- remove **L3VPN** (uses): VRFs and RDs from BGP/MPLS VPNs are used as the context, but the document defines no L3VPN behaviour and says it targets non-VPN multicast applications. Second opinion: **agrees**. The document only uses VRFs and RDs from RFC 4364 as context and reuses RFC 6513 UMH/RD determination. It adds no L3VPN behaviour and says it targets non-multicast-VPN uses; its new content is mLDP opaque TLVs.
- note: uses_also: multicast is a topic, not a technology

## RFC7259 (2014) The Jabber-ID Header Field

message format, XMPP → message format

The RFC defines a new message header field for email and netnews that carries an XMPP address, so it is about message format. It uses XMPP addresses and URI encoding as designed, and it does not change XMPP. The Netnews registration, the DKIM mention and the routine IANA registration are not subjects.

- remove **XMPP** (uses): It carries XMPP addresses in a header and defines nothing new in XMPP; the XMPP URI rules are used as written. Second opinion: **agrees**. The RFC defines an email/netnews header field that carries an XMPP address, with encoding taken from the XMPP URI rules (RFC 5122). It adds nothing to XMPP: no new XMPP behaviour, extension or registry entry, and no analysis of XMPP. It is about message headers and only uses XMPP addresses as designed.

## RFC7266 (2014) RTP Control Protocol (RTCP) Extended Report (XR) Blocks for Mean Opinion Score (MOS) Metric Reporting

RTCP, SDP → RTCP

The RFC defines a new RTCP XR block (BT=29) for MOS reporting, extending RTCP XR, so RTCP is about. The SDP parameters (mos-metric, calgextmap) are defined only to signal that block, so SDP is a use. The rejected tags stay rejected.

- remove **SDP** (uses): The rtcp-xr extension and calgextmap attribute signal the new block using SDP as designed (attributes, offer/answer), so the SDP usage is ordinary. Second opinion: **keep**. The document goes beyond ordinary SDP use. Section 4 extends the SDP rtcp-xr attribute with a new 'mos-metric' xr-format and defines a new SDP attribute, 'calgextmap', with ABNF, offer/answer rules and IANA registration (5.2, 5.3). Defining new SDP attributes and parameters is an extension of SDP, so the document is about SDP.

## RFC7268 (2014) RADIUS Attributes for IEEE 802 Networks

RADIUS, WiFi, EAP → RADIUS, WiFi

The RFC defines new RADIUS attributes for IEEE 802 authenticators and updates RFC 3580 and 4072, so RADIUS is about. The 802.11 attributes (HESSID, venue, cipher, AKM, RF band) carry Wi-Fi information, which is about Wi-Fi. EAP is only carried in attributes (EAP-Peer-Id, EAP-Server-Id, EAP-Key-Name) and not analysed, so it is uses.

- remove **EAP** (uses): EAP identifiers and key names are carried in RADIUS attributes; this is ordinary use of EAP outputs and EAP itself is not changed or analysed. Second opinion: **keep**. The document defines new EAP-derived RADIUS attributes (EAP-Peer-Id, EAP-Server-Id) and clarifies EAP-Key-Name usage, tying EAP Session-Id to MACsec key derivation, and updates RFC 4072 (Diameter EAP). It also carries EAPoL-Announcement. This goes beyond passive use of EAP, and EAP readers would expect it. When in doubt, keep.

## RFC7276 (2014) An Overview of Operations, Administration, and Maintenance (OAM) Tools

OAM, BFD, MPLS-TP, OWAMP, TWAMP, traceroute, pseudowire, MPLS, TRILL, ICMP → OAM

RFC 7276 is a survey and index of IETF OAM tools, so only OAM, the subject of the whole document, is about. The individual tools it catalogues (BFD, MPLS-TP, OWAMP, TWAMP, traceroute, pseudowire, MPLS, TRILL, ICMP) are mentions under the survey ruling, even those with their own sections.

- remove **BFD** (mentions): BFD is one tool catalogued in a survey, with its own section, but the document is not about BFD. Second opinion: **agrees**. RFC 7276 is a survey and index of IETF OAM tools. Under the survey ruling, BFD is a listed tool even with its own section 4.3. The document is about OAM as a whole.
- remove **MPLS-TP** (mentions): MPLS-TP OAM is one surveyed toolset among several. Second opinion: **agrees**. The MPLS-TP OAM section summarises tools defined in other RFCs (6371, 6428, 6426 and others). It adds nothing new to MPLS-TP. It is one surveyed toolset, so it is a mention.
- remove **OWAMP** (mentions): OWAMP is summarised as a listed tool in the survey. Second opinion: **agrees**. OWAMP is described in section 4.7 and in the summary tables as one catalogued tool. The document does not define or change it. A survey's listed subjects are mentions.
- remove **TWAMP** (mentions): TWAMP is summarised as a listed tool in the survey. Second opinion: **agrees**. TWAMP is a summarised entry in the survey, in section 4.7 and the summary tables. The document does not specify or extend it, so it is a mention.
- remove **traceroute** (mentions): Traceroute is one catalogued tool described in the survey. Second opinion: **agrees**. Section 4.2 describes IP Traceroute as one tool in the catalogue. It does not add to or analyse traceroute. The subject of the whole document is OAM.
- remove **pseudowire** (mentions): Pseudowire OAM is one listed toolset in the survey. Second opinion: **agrees**. Pseudowire OAM (VCCV, G-ACh, AC-PW mapping) is one toolset summarised from other RFCs. Under the survey ruling it is a mention.
- remove **MPLS** (mentions): MPLS OAM is one listed toolset in the survey. Second opinion: **agrees**. MPLS OAM (LSP Ping, BFD for MPLS) is one listed toolset in the survey. The document does not define or change MPLS.
- remove **TRILL** (mentions): TRILL OAM is a short subsection listing requirements from another document. Second opinion: **agrees**. Section 4.8 is a short subsection restating the requirements of RFC 6905 and says the tool definitions are still work in progress. It is a mention in a survey.
- remove **ICMP** (mentions): ICMP Echo is cited as the basis of Ping within the survey. Second opinion: **agrees**. ICMP Echo appears only as the basis of Ping in the survey, and the document does not specify or extend ICMP. It is a mention.

## RFC7295 (2014) Report from the IAB/IRTF Workshop on Congestion Control for Interactive Real-Time Communication

RTP congestion control, AQM, ECN, workshop reports → RTP congestion control, workshop reports

The document is a workshop report on congestion control for interactive real-time communication. Under the ruling on workshop reports, the subjects it reports on (AQM, ECN, and the others) are mentions. Only the workshop's own subject, RTP congestion control, and the workshop-report class are about.

- remove **AQM** (mentions): AQM is one of the topics the workshop reported on, and the ruling treats reported subjects as mentions. Second opinion: **agrees**. This is a workshop report, and the ruling treats subjects it reports on as mentions even with their own discussion. AQM and bufferbloat are one discussion topic and recommendation track. The workshop's own subject is congestion control for interactive real-time media, which the RTP congestion control tag already covers.
- remove **ECN** (mentions): ECN is a recurring theme in the report, but it is not the workshop's subject, so it is a mention. Second opinion: **agrees**. ECN recurs as a signal and a deployment recommendation, but it is one of the topics the workshop reported on. Under the ruling on workshop reports that makes it a mention. The report adds no analysis or specification of ECN itself.

## RFC7298 (2014) Babel Hashed Message Authentication Code (HMAC) Cryptographic Authentication

Babel, HMAC, routing security → Babel, HMAC, routing security, SHA

RFC 7298 extends Babel with HMAC authentication TLVs and secures routing exchanges, so Babel and routing security are about. It mandates RIPEMD-160 and SHA-1 and discusses algorithm choice (Section 2.1), so under the ruling on algorithm choice SHA is about; HMAC is defined in Section 2.4 and stays. OSPF/RIP are prior art only.

- add **SHA** (secondary): The document chooses SHA-1 as a mandatory-to-implement hash and discusses SHA-2 options, which under the algorithm-choice ruling makes it about SHA. Quote (2.1. Mandatory-to-Implement and Optional Hash Algorithms): "An implementation of this mechanism MUST include support for two hash algorithms:"

## RFC7305 (2014) Report from the IAB Workshop on Internet Technology Adoption and Transition (ITAT)

workshop reports, internet architecture, DNSSEC → workshop reports, internet architecture

RFC 7305 is an IAB workshop report on technology adoption, so under ruling 3 the subjects it surveys (DNSSEC, TLS, routing security, MPTCP, IPv6) are mentions; only workshop reports and the architecture theme (hourglass, LCDNet) are about the document as a whole. DNSSEC has its own section but is one reported presentation, so it is removed.

- remove **DNSSEC** (mentions): In a workshop report, a subject with its own section (the .SE deployment talk) is still a mention. Second opinion: **agrees**. This is a workshop report, and under the ruling subjects listed or reported on in one are mentions. DNSSEC has its own section (3.3, the .SE deployment talk) and a suggested follow-up on DS provisioning. It is still one talk among many, and the document as a whole is about technology adoption.

## RFC7308 (2014) Extended Administrative Groups in MPLS Traffic Engineering (MPLS-TE)

traffic engineering, OSPF, IS-IS, MPLS → traffic engineering, OSPF, IS-IS

The document defines a new TE sub-TLV (EAG) for OSPF and IS-IS, extending those protocols' TE extensions and the link-color mechanism used for traffic engineering. MPLS is only the context in which the colors are used for LSP path constraints. The document itself changes nothing in MPLS, so MPLS is uses. RSVP-TE and PCE are explicitly not extended.

- remove **MPLS** (uses): MPLS-TE is the use case for link colors, but the document makes no change to MPLS itself and only provides IGP advertisement. Second opinion: **agrees**. The document only adds an IGP (OSPF/IS-IS) TE sub-TLV for link colors; MPLS-TE is the motivating use, but it changes nothing in MPLS itself and explicitly provides no signaling (RSVP-TE/PCEP) support. The subject is covered by traffic engineering, OSPF and IS-IS.

## RFC7349 (2014) LDP Hello Cryptographic Authentication

LDP, HMAC, routing security → LDP, HMAC, routing security, SHA, authentication

The document extends LDP with a Cryptographic Authentication TLV for Hello messages and chooses HMAC with SHA-1/256/384/512 (HMAC-SHA-256 mandatory) for it. Under the algorithm-choice ruling, HMAC and SHA are therefore about. It is also about authentication of Hello messages, and it secures a routing protocol.

- add **SHA** (secondary): The document chooses SHA-1, SHA-256, SHA-384 and SHA-512 for LDP and sets HMAC-SHA-256 as the default, which the algorithm-choice ruling counts as being about SHA. Quote (1. Introduction): "implementations MUST include support for at least HMAC-SHA-256, SHOULD include support for HMAC-SHA-1, and MAY include support for HMAC-SHA-384 and HMAC-SHA-512."
- add **authentication** (secondary): The document specifies a cryptographic authentication mechanism, with SA IDs and replay protection, for LDP Hello messages. Quote (1. Introduction): "It enhances the authentication mechanism for LDP by securing the Hello message against spoofing attacks."

## RFC7350 (2014) Datagram Transport Layer Security (DTLS) as Transport for Session Traversal Utilities for NAT (STUN)

STUN, TURN, DTLS, ICE → STUN, TURN, DTLS, transport mapping

The RFC defines STUN and TURN over DTLS, which is a transport binding. It updates RFC 5389 and RFC 5928 and constrains DTLS with mandatory cipher suites and DoS countermeasures. ICE is only discussed as one STUN usage and the document changes nothing in it, so it is mentioned. The rejected "transport mapping" tag fits the document's central subject.

- remove **ICE** (mentions): ICE connectivity checks and keep-alives are discussed only as one STUN usage; nothing about ICE is changed or newly learnt. Second opinion: **agrees**. ICE connectivity checks and keep-alives appear only as STUN usages. Section 4.2 says DTLS would delay the ICE process, but that is a brief remark. It is not a real analysis that teaches something new about ICE, and the document changes nothing in ICE.
- add **transport mapping** (primary): The document is a binding of STUN and TURN over DTLS/UDP, which is the X-over-transport topic. Quote (3. DTLS as Transport for STUN): "This document adds DTLS as a valid transport for STUN."

## RFC7393 (2014) Using the Port Control Protocol (PCP) to Update Dynamic DNS

PCP, DNS update, DS-Lite, CGN → PCP, DNS update

The document is an operational/deployment memo on using PCP to detect external address/port changes and trigger DDNS updates, with DS-Lite as the reference context. PCP and DDNS are the subject; DS-Lite and CGN are the deployment setting and are used, not analysed (it says it "does not specify any protocol extension").

- remove **DS-Lite** (uses): DS-Lite is the reference deployment context (AFTR/B4), used in the ordinary way; the document adds nothing new about DS-Lite itself. Second opinion: **keep**. The document says it has a particular focus on DS-Lite. It analyses the DS-Lite context, where no public IPv4 address is assigned to the CPE, and how DDNS and PCP behave there. It also complements RFC 6908's DS-Lite deployment considerations, so it counts as a real analysis of an interaction with DS-Lite.
- remove **CGN** (uses): The CGN is where PCP port mappings are installed; the document uses it as the address-sharing device and does not analyse CGN itself. Second opinion: **keep**. Address sharing at the CGN is the problem the document addresses. It covers port forwarding on the CGN and how external ports differ from the well-known ones. It analyses how CGN address sharing breaks DDNS, so it is about CGN deployment and not just a use of it.

## RFC7397 (2014) Report from the Smart Object Security Workshop

IoT, workshop reports, authorization, key management → IoT, workshop reports

RFC 7397 is a workshop report on smart object security; under the ruling, subjects reported on in a workshop report are mentions, and only the workshop's own subject is about. IoT (the workshop subject) and workshop reports stay; authorization and key management are sections within the report, so they are mentions.

- remove **authorization** (mentions): Authorization is one discussion slot in the workshop report, so it is a listed subject and a mention. Second opinion: **agrees**. Under the ruling on workshop reports, subjects covered in one discussion slot (Section 3.3) are mentions; only the workshop's own subject, smart object security, is about. Authorization here is a listed topic, not the document as a whole.
- remove **key management** (mentions): Credential provisioning is one discussion slot in the report, so it is a listed subject and a mention. Second opinion: **agrees**. Credential provisioning (Section 3.4) is one of four discussion slots in a workshop report. The ruling treats listed subjects as mentions, and the report's overall subject is smart object security, not key management.

## RFC7426 (2015) Software-Defined Networking (SDN): Layers and Architecture Terminology

SDN, ForCES, NETCONF, YANG, I2RS, SNMP → SDN, terminology

The document is a survey and taxonomy of SDN layers and planes (SDNRG work item "Survey of SDN approaches and Taxonomies"). Only SDN, the subject of the whole document, is about. The technologies mapped in Section 4 are mentions, and terminology is added because the document aims to fix SDN's definitions.

- remove **ForCES** (mentions): ForCES is one surveyed technology mapped onto the model, and in a survey such subjects are mentions even with their own section. Second opinion: **agrees**. ForCES is one of seven technologies surveyed in Section 4 and mapped onto the layer model. The document describes it without changing or analysing it, so under the survey ruling it is a mention.
- remove **NETCONF** (mentions): NETCONF is one surveyed example in Section 4.2, not the document's subject. Second opinion: **agrees**. NETCONF is covered in a short survey subsection (4.2) as the management-plane southbound interface. The document defines SDN terminology and architecture, not NETCONF, so this is a mention.
- remove **YANG** (mentions): YANG is described as a DAL model within the survey, not the document's subject. Second opinion: **agrees**. YANG appears only as a DAL model within the Section 4 survey and as a passing example. Nothing new is learned about YANG, so it is a mention.
- remove **I2RS** (mentions): I2RS is one surveyed technology placed in the layer model. Second opinion: **agrees**. I2RS is one surveyed technology placed in the layer model (4.4). The document does not specify or extend I2RS, so it is a mention under the survey ruling.
- remove **SNMP** (mentions): SNMP is one surveyed technology in Section 4.5. Second opinion: **agrees**. SNMP is one surveyed technology in Section 4.5, described and mapped to the MPSI and DAL. The document is not about SNMP, so it is a mention.
- add **terminology** (secondary): The title and Section 2 and the Summary make clarifying SDN terminology and reference definitions a stated purpose. Quote (5. Summary): "it aims to clarify SDN terminology and establish commonly accepted reference definitions across the SDN community"

## RFC7431 (2015) Multicast-Only Fast Reroute

multicast, IP fast reroute, PIM, LDP, ECMP → multicast, IP fast reroute

The document defines MoFRR, a fast-reroute mechanism for multicast trees whose secondary path is an LFA. It states that "No changes to the protocols themselves are required", so PIM, mLDP and ECMP are used in the ordinary way and not specified or changed.

- remove **PIM** (uses): MoFRR runs over PIM's ordinary RPF/UMH procedures without changing PIM. Second opinion: **keep**. MoFRR is explicitly a mechanism for PIM (and mLDP) trees: the abstract says it enhances PIM, and Section 4.1 defines how PIM's UMH/RPF selection and packet acceptance work under MoFRR. A reader browsing PIM would expect to find it.
- remove **LDP** (uses): MoFRR uses mLDP's standard upstream LSR election and labels without any protocol change. Second opinion: **keep**. The abstract names mLDP as a protocol being enhanced, and Section 4.2 specifies how mLDP upstream LSR election and label-based acceptance behave with primary/secondary UMH. That defines mLDP's behaviour in a new setting, so the document is about LDP.
- remove **ECMP** (uses): ECMP paths are used as designed to supply the secondary UMH; ECMP itself is not changed or analysed. Second opinion: **agrees**. ECMP is only the source of the secondary path (ECMP-mode, Section 3.1) and a topology property. The document says nothing new about ECMP itself, so it only uses ECMP as designed.

## RFC7455 (2015) Transparent Interconnection of Lots of Links (TRILL): Fault Management

TRILL, OAM, Ethernet → TRILL, OAM

RFC 7455 specifies TRILL OAM fault management: it updates RFC 6325 with an Alert flag and defines new OpCodes, TLVs and capability flags. TRILL and OAM stay about. Ethernet is only used as the CFM (IEEE 802.1Q) message format and Ethernet link framing, so it is uses.

- remove **Ethernet** (uses): It reuses IEEE 802.1Q CFM message formats and Ethernet link framing as designed, without analysing or changing Ethernet. Second opinion: **agrees**. The document is about TRILL OAM and reuses IEEE 802.1Q CFM formats and Ethertype as designed. It does not change, profile or analyse Ethernet. The CFM code points it adds are TRILL-specific, so Ethernet is uses.

## RFC7487 (2015) Configuration of Proactive Operations, Administration, and Maintenance (OAM) Functions for MPLS-Based Transport Networks Using RSVP-TE

MPLS-TP, GMPLS, BFD, performance measurement → MPLS-TP, GMPLS, BFD, performance measurement, RSVP-TE, OAM

The RFC specifies how proactive MPLS-TP OAM (BFD CC/CV, loss/delay measurement, fault management signals) is configured through new GMPLS RSVP-TE sub-TLVs, error codes and registries. That extends RSVP-TE's own OAM configuration space and is about OAM, so RSVP-TE and OAM are added; MPLS is only an ancestor of MPLS-TP.

- add **RSVP-TE** (secondary): It defines new sub-TLVs, error codes and registries in the RSVP-TE OAM Configuration Registry, which extends RSVP-TE. Quote (Abstract): "using a set of TLVs that are carried by the GMPLS RSVP-TE protocol"
- add **OAM** (primary): OAM is not an ancestor of MPLS-TP in the taxonomy, and the document is about configuring OAM functions. Quote (1. Introduction): "describes the configuration of proactive MPLS-TP OAM functions for a given LSP"

## RFC7518 (2015) JSON Web Algorithms (JWA)

JOSE, elliptic curve, RSA, AES, HMAC, PBKDF2 → JOSE, elliptic curve, RSA, AES, HMAC, PBKDF2, SHA, ECDSA

JWA chooses and specifies cryptographic algorithms for JOSE (RS*/PS*, ES*, HS*, AES KW/GCM, AES_CBC_HMAC_SHA2, PBES2, ECDH-ES). Under the ruling that algorithm choice is a subject, the algorithms it selects are about, including SHA (SHA-2 variants chosen throughout) and ECDSA (Section 3.4 defines its use with P-curves). JSON, IANA and Base64 are substrate or boilerplate, and JWT is not in the body.

- add **SHA** (secondary): The document chooses SHA-256/384/512 as the hash for each algorithm, which the ruling treats as algorithm choice. Quote (3.2. HMAC with SHA-2 Functions): "using SHA-256 as the hash algorithm "H""
- add **ECDSA** (secondary): Section 3.4 chooses and specifies ECDSA with P-256/384/521 for JWS signatures, an algorithm choice. Quote (3.4. Digital Signature with ECDSA): "This specification defines the use of ECDSA with the P-256 curve and the SHA-256 cryptographic hash function"

## RFC7552 (2015) Updates to LDP for IPv6

LDP, IPv6 → LDP

RFC 7552 updates LDP (RFC 5036) and its GTSM extension (RFC 6720) for IPv6-only and dual-stack operation, so LDP is about. IPv6 is only the family LDP is being adapted to: the document uses IPv6 addresses, multicast groups and headers in the ordinary way, and changes nothing in IPv6 itself, so IPv6 is uses.

- remove **IPv6** (uses): It runs LDP over IPv6 using IPv6's addresses, link-local multicast and hop limit as designed, and extends nothing in IPv6 itself. Second opinion: **keep**. The document exists to make LDP work in IPv6-only and dual-stack networks. It closes the "IPv6 MPLS gap" and covers IPv6-specific matters: choosing among the three all-routers multicast scopes, link-local versus global addresses, prohibiting IPv4-mapped addresses, and duplicate link-local next hops. Someone browsing IPv6 deployment and coexistence would expect to find it, so I'm not confident it only uses IPv6.

## RFC7560 (2015) Problem Statement and Requirements for Increased Accuracy in Explicit Congestion Notification (ECN) Feedback

ECN, TCP, ConEx, DCTCP → ECN, TCP, DCTCP

The document is a problem statement and requirements for more accurate ECN feedback in TCP, so ECN and TCP are about. ConEx and DCTCP are use cases motivating the requirements; the DCTCP appendix does analyse its feedback ambiguity, so DCTCP stays about, while ConEx is only a consumer of the feedback and is uses.

- remove **ConEx** (uses): ConEx is a consumer of the feedback; the document does not analyse or change ConEx itself. Second opinion: **agrees**. ConEx is one of two motivating use cases that consume the more accurate ECN feedback. The document specifies requirements for TCP ECN feedback and neither changes nor analyses ConEx. Under the survey/analysis rulings, ConEx is only used or mentioned.

## RFC7589 (2015) Using the NETCONF Protocol over Transport Layer Security (TLS) with Mutual X.509 Authentication

NETCONF, TLS, X.509 → NETCONF, transport mapping

RFC 7589 specifies the NETCONF-over-TLS transport mapping, so NETCONF is about. TLS is used as designed (client/server roles, application data, cipher suites per RFC 7525). X.509 is used for path validation per RFC 5280 and certificate-to-username mapping, without constraining X.509 itself.

- remove **TLS** (uses): It runs NETCONF over TLS as designed, with the TLS client/server roles and application data, and only defers to RFC 5246/7525 for cipher suites, without extending or analysing TLS. Second opinion: **agrees**. The document maps NETCONF onto TLS as designed (client/server roles, application data, closure) and defers cipher suites to RFC 5246 and RFC 7525. It doesn't extend or analyse TLS, so TLS is the substrate and NETCONF is the subject.
- remove **X.509** (uses): It applies standard RFC 5280 path validation and maps certificate fields to usernames, which is ordinary use of X.509 certificates, not a profile of them. Second opinion: **agrees**. It requires standard RFC 5280 path validation and RFC 6125 identity checks. Its certificate-to-username mapping is NETCONF's own algorithm, not a profile or extension of X.509. This is ordinary use of certificates.
- add **transport mapping** (primary): The document is a transport mapping of NETCONF onto TLS/TCP, exactly the topic the tag covers. Quote (1. Introduction): "This document defines how NETCONF messages can be exchanged over Transport Layer Security (TLS)"

## RFC7593 (2015) The eduroam Architecture for Network Roaming

RADIUS, EAP, federated authentication, WiFi, TLS, DNS-SD → RADIUS, EAP, federated authentication

RFC 7593 describes the eduroam architecture (802.1X, EAP, a RADIUS hierarchy) and analyses where it fails in operation, such as server failover, UDP fragmentation and EAP supplicant validation. RADIUS, EAP and federated authentication are about. Wi-Fi, TLS and the NAPTR/SRV discovery are used as designed, so they are uses or wrong-meaning.

- remove **WiFi** (uses): It uses 802.1X over 802.11 with an SSID convention and WPA2; it does not specify or analyse Wi-Fi itself. Second opinion: **keep**. The document describes eduroam's Wi-Fi roaming architecture (802.1X on 802.11, SSID convention, WPA2 requirements, rogue-network issues, Interworking). It is a service architecture for wireless network access, so Wi-Fi readers would expect it; when in doubt, keep.
- remove **TLS** (uses): TLS is used as the transport for RADIUS (RFC 6614) and for EAP tunnels as designed; the document does not extend or analyse TLS. Second opinion: **agrees**. TLS is only the transport for RADIUS (RFC 6614) and for tunneled EAP, used as designed. The document adds nothing to TLS itself; its TLS-PSK vs X.509 remark is a deployment choice, so TLS is only used.
- remove **DNS-SD** (wrong-meaning): It uses S-NAPTR and SRV records for peer discovery, not DNS-Based Service Discovery (RFC 6763). Second opinion: **agrees**. The discovery uses S-NAPTR/SRV records with a private service tag for RADIUS peer discovery (RFC 3958 style), not DNS-Based Service Discovery (RFC 6763). The tag's meaning does not fit, and the dynamic discovery is a use of DNS.

## RFC7609 (2015) IBM's Shared Memory Communications over RDMA (SMC-R) Protocol

RDMA, TCP → RDMA

RFC 7609 specifies SMC-R, an RDMA-over-RoCE protocol for TCP socket traffic, so RDMA is about. It defines an experimental TCP option and TCP-handshake rendezvous but is a user of TCP as designed (ExID per RFC 6994), not an extension of TCP itself, so TCP is uses.

- remove **TCP** (uses): It uses an experimental TCP option per RFC 6994 and the normal handshake to rendezvous; it does not change TCP itself. Second opinion: **keep**. Beyond using an experimental TCP option per RFC 6994, the document defines how a TCP connection behaves once its data path moves to RDMA: keepalives must still be answered, FIN/RST termination is coordinated with SMC-R flows, and socket options and urgent data are mapped (Sections 4.5, 4.8, Appendix B). That is TCP behaviour in a new setting, and the case is borderline, so keep.

## RFC7620 (2015) Scenarios with Host Identification Complications

NAT, CGN, QoS, emergency services → NAT

RFC 7620 is a catalogue of scenarios (CGN, A+P, proxies, overlay, PCC, emergency calls, WLAN, femtocells, TDF, FMC) sharing one problem: identifying a host behind a shared address. Under the ruling on catalogues, only the document's overall subject, address sharing/NAT, is about; the individual scenarios it lists (CGN, QoS/PCC, emergency services) are mentions.

- remove **CGN** (mentions): CGN is one listed scenario in a catalogue, so it is a mention. Second opinion: **keep**. The document's whole subject is host identification under address sharing, and CGN is the first scenario and the model the others (overlay, cellular, WLAN, emergency) are compared to. A reader browsing CGN would expect to find it, so I'm keeping it given the doubt.
- remove **QoS** (mentions): PCC/policy enforcement appears only in individual listed scenarios, not as the document's subject. Second opinion: **agrees**. This is a scenario catalogue, and PCC/PCRF/TDF/FMC policy enforcement shows up only in individual scenarios. Under the ruling on catalogues these are mentions; the document says nothing new about QoS architecture.
- remove **emergency services** (mentions): Emergency calls are a single scenario within the catalogue. Second opinion: **agrees**. Emergency calls are one of many catalogued scenarios (Section 9). The document doesn't address emergency calling itself, so under the catalogue ruling this is a mention.

## RFC7657 (2015) Differentiated Services (Diffserv) and Real-Time Communication

Diffserv, RTP, RTCP, WebRTC → Diffserv, RTP, RTCP, WebRTC, congestion control

The memo analyses how Diffserv DSCP marking and remarking interacts with RTP/RTCP/WebRTC traffic sharing one 5-tuple, and learns new things about reordering, jitter buffers and congestion control (Sections 5.1-5.4). Congestion control is added as about because the analysis finds that mixed PHBs would need a separate controller per class and make coupled controllers unsafe. The other transports are only discussed as single-DSCP guidance or background.

- add **congestion control** (secondary): The abstract names congestion-control interactions, and Section 5.1 analyses what mixed PHBs do to congestion controllers, including coupled RTP congestion control. Quote (5.1. Diffserv, Reordering, and Transport Protocols): "The result for congestion-controlled protocols is that a separate instance of congestion control functionality is needed per QoS-based traffic class."

## RFC7660 (2015) Diameter Congestion and Filter Attributes

Diameter, ECN → Diameter

The document extends RFC 5777 Diameter filter AVPs, so Diameter is about. ECN is only matched on as a codepoint in a filter and used as defined, with no new learning about ECN (Sections 3.1, 5.1), so it is uses. Congestion-Treatment is a Diameter action, not congestion control.

- remove **ECN** (uses): It only matches the RFC 3168 ECN codepoints in a Diameter classifier, using ECN as designed without changing or analysing it. Second opinion: **agrees**. The document defines Diameter AVPs (ECN-IP-Codepoint, Congestion-Treatment) that match RFC 3168 codepoints in a filter classifier. It adds nothing to ECN itself, so ECN is only used as designed. The ECN-IP-Codepoint enumeration just copies the RFC 3168 values.

## RFC7677 (2015) SCRAM-SHA-256 and SCRAM-SHA-256-PLUS Simple Authentication and Security Layer (SASL) Mechanisms

SASL → SASL, SHA, TLS

RFC 7677 registers the SCRAM-SHA-256(-PLUS) SASL mechanisms and updates the SCRAM registration procedure, so SASL is about. Under the ruling on algorithm choice, moving SCRAM from SHA-1 to SHA-256 (§1, §3) makes SHA about. TLS gets real guidance: the PLUS variants MUST be used over TLS with the session hash extension or without resumption (§4), so TLS is about. HMAC is used as SCRAM requires, and the other rejected tags are only mentioned or used.

- add **SHA** (secondary): It chooses SHA-256 in place of SHA-1 for SCRAM and gives the reasons, which is an algorithm choice and counts as about under the ruling. Quote (1. Introduction): "SHA-256 has stronger security properties than SHA-1, and it is expected that SCRAM mechanisms based on it will have greater predicted longevity"
- add **TLS** (secondary): It gives normative guidance on using tls-unique channel binding securely, requiring the TLS session hash extension or no session resumption, which says something new about how TLS must be used for channel binding. Quote (4. Security Considerations): "MUST be used over a TLS channel that has had the session hash extension [RFC7627] negotiated, or session resumption MUST NOT have been used."

## RFC7687 (2015) Report from the Strengthening the Internet (STRINT) Workshop

privacy, security, captive portal → privacy, security

RFC 7687 is an IAB workshop report on strengthening the Internet against pervasive monitoring, so privacy and security are the subject of the document as a whole. Under the survey/workshop-report ruling, captive portals and the protocols the report cites as examples (TLS, SSH, SIP, LEDBAT, CT) are only mentions, even though captive portals get their own section.

- remove **captive portal** (mentions): Captive portals are one topic reported on in a workshop report, not the workshop's own subject, so they are a mention. Second opinion: **agrees**. RFC 7687 is a workshop report on strengthening the Internet against pervasive monitoring. Captive portals get one section (5.7), one break-out mention and one recommendation among many. Under the ruling on workshop reports, subjects it reports on are mentions. Only the workshop's own subject, pervasive monitoring and security, is about.

## RFC7712 (2015) Domain Name Associations (DNA) in the Extensible Messaging and Presence Protocol (XMPP)

XMPP, DANE, authentication → XMPP, authentication

RFC 7712 is XMPP's framework for domain name associations (prooftypes) and secure delegation; it defines the DANE and POSH prooftypes for XMPP and registers POSH service names. DANE is used as designed (TLSA via SRV per RFC 7673), so it is uses, not about; XMPP and authentication stay.

- remove **DANE** (uses): It defines an XMPP prooftype that uses DANE TLSA with SRV as RFC 7673 specifies, adding nothing to DANE itself. Second opinion: **agrees**. Section 5.1's DANE prooftype uses TLSA with SRV as RFC 7673 specifies. Its XMPP-specific rules (fallback to RFC 6120, reference identifier from the stream 'to' address) concern XMPP, not DANE. DANE is one of three prooftypes, and Section 10 defers to RFC 7673 for its security considerations.
- note: uses_also: 'SRV' is not a tag

## RFC7714 (2015) AES-GCM Authenticated Encryption in the Secure Real-time Transport Protocol (SRTP)

SRTP, AES, MIKEY → SRTP, AES

The document chooses AES-GCM (AEAD_AES_128/256_GCM) as the SRTP/SRTCP cipher, so SRTP and AES stay about under the algorithm-choice ruling. The MIKEY section only adds registry values and a parameter mapping so that MIKEY can signal the suite, which is ordinary use of MIKEY.

- remove **MIKEY** (uses): It registers MIKEY code points and maps MIKEY parameters to AEAD algorithms, which is ordinary registration use; key establishment is out of scope. Second opinion: **agrees**. MIKEY is only a signalling channel here. Section 14.3 adds code points to MIKEY registries and Section 15 maps MIKEY parameters to AEAD algorithms. That is the registration use the AES-GCM-in-SRTP document needs. It doesn't change or analyse MIKEY, and it leaves key establishment out of scope (Section 3d). The document is about SRTP and AES.

## RFC7721 (2016) Security and Privacy Considerations for IPv6 Address Generation Mechanisms

IPv6, SLAAC, privacy → IPv6, SLAAC, privacy, addressing

The document is a privacy and security analysis of IPv6 address generation mechanisms, mostly SLAAC IID methods (Sections 3-4, Table 1). IPv6, SLAAC and privacy stay about, and addressing is added because address generation is the document's subject. DHCPv6, SEND, Teredo, neighbor discovery and IPv6 transition are named only as compared mechanisms or examples.

- add **addressing** (secondary): IPv6 address generation, and the security and privacy properties of addresses, is the subject of the document. Quote (Abstract): "This document discusses privacy and security considerations for several IPv6 address generation mechanisms"

## RFC7728 (2016) RTP Stream Pause and Resume

RTCP, SDP → RTCP

RFC 7728 defines new RTCP feedback messages (FMT 9) and updates RFC 5104's TMMBR/TMMBN, so RTCP is about. The SDP "ccm pause" parameter is a small extension to the "rtcp-fb" attribute that uses SDP as designed. RTP is the stream being controlled, and the document extends RTP's own control protocol, so RTP is implied by RTCP.

- remove **SDP** (uses): Signalling just adds a 'pause' parameter to the existing rtcp-fb ccm attribute with ordinary offer/answer rules; SDP itself is not changed. Second opinion: **agrees**. The document adds a 'pause' parameter (with config/nowait attributes) to the existing rtcp-fb ccm attribute and registers it in the CCM registry. It uses SDP's ordinary attribute and offer/answer mechanism and does not change SDP itself. It is about RTCP feedback, and SDP is only the signalling vehicle.
- note: uses_also: IANA is a topic, not a technology

## RFC7745 (2016) XML Schemas for Reverse DNS Management

domain registration, XML, DNSSEC → domain registration, XML

The document defines RelaxNG XML schemas for ICANN's reverse DNS delegation management service. That is registry-style provisioning, so domain registration stays about. The XML schemas are the document's own formats, so XML stays about. DNSSEC appears only as DS record data carried in the schema, which is use, not a DNSSEC specification or analysis. HTTP, TLS and X.509 are used as designed.

- remove **DNSSEC** (uses): DS records are carried as data in the schema and the document specifies nothing new about DNSSEC itself. Second opinion: **agrees**. The document defines XML schemas for registry NS/DS updates; DS records are merely carried as data fields in the schema. It specifies nothing new about DNSSEC itself, such as signing, validation or key rollover procedure, and DNSSEC is only the motivation.
- note: uses_also: 'HTTPS' is not a tag

## RFC7759 (2016) Configuration of Proactive Operations, Administration, and Maintenance (OAM) Functions for MPLS-Based Transport Networks Using Label Switched Path (LSP) Ping

MPLS-TP, BFD, performance measurement, OAM → MPLS-TP, OAM

The document defines the MPLS OAM Functions TLV and sub-TLVs, carried in LSP Ping, to configure proactive MPLS-TP OAM (its abstract and Section 2). It is about MPLS-TP OAM configuration. BFD and the PM protocols are configured here, not changed, so they are uses; OAM is kept as the general topic.

- remove **BFD** (uses): BFD sessions are bootstrapped and parameterised through sub-TLVs, but BFD itself is unchanged and used as designed (RFC 5880/5884). Second opinion: **keep**. Four of the sub-TLVs (BFD Configuration, Local Discriminator, Negotiation Timer Parameters, Authentication) are about setting up BFD sessions. The document also adds a new use of BFD authentication, an empty-key Keyed SHA1 Integrity flag for error detection, and defines BFD-specific return codes. BFD readers would want this, and I'm not confident enough to call it only a use.
- remove **performance measurement** (uses): The PM sub-TLVs only configure the existing RFC 6374/6375 loss and delay measurement; they add nothing to performance measurement itself. Second opinion: **keep**. Configuring proactive loss, delay, jitter and throughput measurement is one of the document's three core functions. It has its own PM, PM Loss and PM Delay sub-TLVs, flags and return codes, so performance measurement is a subject of the document and not just something it touches.

## RFC7786 (2016) TCP Modifications for Congestion Exposure (ConEx)

ConEx, TCP, ECN → ConEx, TCP

RFC 7786 specifies the TCP sender changes needed for ConEx: congestion counting, flag setting and credit. ConEx and TCP are about. ECN is only used as the feedback source, and it proposes a non-RFC3168 "advanced compatibility mode" in a single subsection, which is not a real analysis of ECN, so ECN is uses.

- remove **ECN** (uses): ECN feedback is consumed as a congestion signal as designed; the compatibility mode is a sender trick rather than an analysis or change of ECN. Second opinion: **keep**. Section 3.2 builds ECN congestion counting for ConEx. It also defines an "advanced compatibility mode" that deliberately departs from RFC 3168 by setting CWR continuously. Sections 3.2.2 and 7 analyse how classic ECN feedback hides marks, is lost with delayed ACKs, and whether suppressing ECE repetition is safe. That is a new ECN sender behaviour plus real analysis, not plain use of ECN, so ECN readers would want it.

## RFC7788 (2016) Home Networking Control Protocol

home networking, DHCPv6, DHCP, DNS-SD → home networking

RFC 7788 specifies HNCP, a DNCP profile and extension for home networks, including border discovery, prefix and address assignment, host-configuration elections and naming, so home networking is about. DHCP/DHCPv6 and DNS-SD are used as components: HNCP elects servers, carries DHCP options in TLVs and sets DNS-SD browse bits, but does not change or analyse them. MD5 is used only because the DNCP profile requires it, so it is uses.

- remove **DHCPv6** (uses): HNCP uses DHCPv6 and DHCPv6-PD in the ordinary way (server election, options carried in TLVs, user class detection) without extending DHCPv6 itself. Second opinion: **keep**. HNCP defines new DHCPv6 behaviour: the HOMENET user class that internal servers must ignore, DHCPv6 server and PD server election, and DHCPv6-PD handling tied to prefix assignment. It also adapts the RFC 7084 DHCPv6 requirements, so it does more than use DHCPv6 as designed.
- remove **DHCP** (uses): DHCPv4 and DHCPv6 are used as host configuration mechanisms and for border auto-detection via the existing user class option, not modified. Second opinion: **keep**. Section 5.2 defines special DHCP server and client behaviour (the HOMENET user class) for border auto-detection. Sections 7.1-7.3 define DHCPv4 server election, and Section 11 adapts the DHCP requirements, so the document is about DHCP behaviour in homenets.
- remove **DNS-SD** (uses): DNS-SD browse bits in the delegated zone TLV use DNS-SD as designed; the document does not extend or analyse it. Second opinion: **agrees**. The DNS-SD L/B/S bits in the DNS-Delegated-Zone TLV just point to DNS-SD browse domains as RFC 6763 designed them. HNCP carries only DNS server addresses and does not extend or analyse DNS-SD.

## RFC7798 (2016) RTP Payload Format for High Efficiency Video Coding (HEVC)

HEVC, SDP, RTCP, media types → HEVC

RFC 7798 defines the HEVC RTP payload format, so HEVC is about, and the RTP payload format tag is implied by it. The SDP parameters, RTCP feedback and media type registration are the payload format's own definitions or ordinary uses. The SDP and RTCP sections apply existing mechanisms to HEVC and teach nothing new about SDP or RTCP.

- remove **SDP** (uses): It defines fmtp parameters and offer/answer rules for its own media type, which is ordinary use of SDP. Second opinion: **agrees**. Section 7.2 maps the video/H265 parameters into fmtp and gives offer/answer rules for its own payload format. This is ordinary SDP use and does not extend SDP itself.
- remove **RTCP** (uses): It says how existing PLI, SLI, RPSI and FIR feedback messages apply to HEVC, without extending or analysing RTCP. Second opinion: **agrees**. Section 8 only says how the existing PLI, SLI, RPSI and FIR messages from RFC 4585 and RFC 5104 apply to HEVC. It adds no new RTCP message or extension and does not analyse RTCP.
- remove **media types** (uses): It registers video/H265, the registration its payload format ordinarily requires. Second opinion: **agrees**. Section 7.1 registers video/H265, which is the registration an RTP payload format ordinarily requires. The document is not about media type rules or the registry.

## RFC7826 (2016) Real-Time Streaming Protocol Version 2.0

RTSP, RTP, SDP → RTSP

The document defines RTSP 2.0: its methods, headers, state machine, proxies and caching. RTP (Appendix C) and SDP (Appendix D) are used as RTSP's media transport and session description, not defined or changed here, so they are uses. The rejected tags (TCP, TLS, HTTP authentication, URI) are likewise uses, HTTP caching is a mention, and streaming is implied by RTSP.

- remove **RTP** (uses): RTSP carries media over RTP and defines RTP-Info and interleaving for that use, but does not change RTP itself. Second opinion: **keep**. Appendix C is a large normative section on RTP with RTSP. It covers RTP/AVP, AVPF and SAVP profile use, RTCP usage, RTP over independent TCP, media-clock time jumps and timestamp handling after PAUSE. Section 21.2.2 also analyses RTP security. This goes beyond ordinary use, and I'm not confident enough to remove it.
- remove **SDP** (uses): Appendix D describes how SDP is used for RTSP presentation descriptions, which is ordinary use of SDP. Second opinion: **keep**. Appendix D normatively defines how SDP describes RTSP presentations. Section 20.3 gives an SDP extension syntax, and Section 22.15 registers new SDP attributes (control, range, mtag) in SDP's own attribute registry. That counts as extending SDP, not just using it.

## RFC7843 (2016) Port Control Protocol (PCP) Third-Party ID Option

PCP, CGN → PCP

The document extends PCP with the THIRD_PARTY_ID option and new result codes (Sections 4, 4.1, 5), so PCP is about. The CGN is the deployment context for the option; the document defines nothing about CGN itself, and it only uses a CGN as the PCP-controlled device, so CGN is uses.

- remove **CGN** (uses): A CGN is the PCP-controlled device the option is used with; the document does not change, operate or analyse CGN itself. Second opinion: **agrees**. The RFC extends PCP with the THIRD_PARTY_ID option and result codes. It doesn't change, profile, operate or analyse CGN. The CGN L2NAT is only the PCP-controlled device the option is used with in the example scenarios.

## RFC7850 (2016) Registering Values of the SDP 'proto' Field for Transporting RTP Media over TCP under Various RTP Profiles

SDP, RTP, SRTP → SDP, transport mapping

The document registers new SDP 'proto' identifiers in the SDP parameters registry, which is about SDP. It maps RTP/SRTP onto TCP using RFC 4571 framing, which is ordinary transport use of RTP and SRTP, so those two are uses. It also carries the transport-mapping subject. TCP, TLS, DTLS, ICE and RTCP are used or mentioned only.

- remove **RTP** (uses): It carries RTP over TCP using existing RFC 4571 framing, without changing RTP. Second opinion: **keep**. The document defines how RTP media and the AVPF/SAVPF profiles are realized over TCP (Sections 3.1-3.7), and registers new RTP transport identifiers. RTP is the carried protocol and TCP the substrate, so the first reviewer has the roles reversed; RTP readers would want it.
- remove **SRTP** (uses): SRTP and DTLS-SRTP are used over TCP according to RFC 3711 and RFC 5764, with nothing new defined for them. Second opinion: **keep**. Four of the seven identifiers (TCP/RTP/SAVP, TCP/RTP/SAVPF, TCP/DTLS/RTP/SAVP, TCP/DTLS/RTP/SAVPF) define SRTP and DTLS-SRTP realizations over TCP. SRTP is the carried protocol here, so the document is about SRTP in a new transport setting, not just using it.
- add **transport mapping** (secondary): The document defines how RTP, SRTP and RTP over TLS or DTLS are bound to TCP, which is a transport mapping. Quote (3.1. TCP/RTP/AVPF Transport Realization): "The RTP/AVPF stream over TCP is realized using the framing method defined in [RFC4571]."
- note: uses_also: media types: possible quote error

## RFC7852 (2016) Additional Data Related to an Emergency Call

emergency services, SIP, media types, vCard, geolocation → emergency services, SIP

RFC 7852 defines emergency-call additional data blocks and their SIP Call-Info and PIDF-LO provided-by transport, so emergency services and SIP (new Call-Info purpose value) are about. Media types are registered only as a consequence of defining the blocks, vCard/xCard is reused as a component (the 'main-number' value is a small registration), and geolocation is used only as a carrier via provided-by.

- remove **media types** (uses): Registering media types for its own blocks is the ordinary registration that defining new payloads requires, not a document about media type rules. Second opinion: **agrees**. The five application/EmergencyCallData.*+xml registrations are the ordinary registrations needed for the document's own payloads. The document sets no media type rules, so the subject is used, not covered.
- remove **vCard** (uses): xCard is reused as a component for contact data; the added 'main-number' TYPE value is a minor registration and the document is not about vCard itself. Second opinion: **keep**. The document extends vCard itself. It registers a new 'main-number' value in the vCard Parameter Values registry (Section 11.7), which is a code point in vCard's own registry. It also adds an xCard XML schema appendix (Appendix A) that applies an erratum to RFC 6351. That is more than using xCard as designed.
- remove **geolocation** (uses): The PIDF-LO provided-by element is used as a carrier for the data; no location format or semantics are defined. Second opinion: **keep**. The document defines a new namespace and the EmergencyCallDataReference and EmergencyCallDataValue elements for the PIDF-LO <provided-by> element, and registers them in RFC 4119's provided-by registry. That extends the location object, and it is aimed at access networks supplying location. A geolocation reader would want it, and when in doubt the tag stays.

## RFC7859 (2016) Identity-Based Signatures for Mobile Ad Hoc Network (MANET) Routing Protocols

MANET, elliptic curve → MANET, elliptic curve, routing security

The document adds ECCSI identity-based signature ICV functions to secure MANET routing packets and messages (RFC 7182 framework). MANET and elliptic curve (ECCSI curve and parameter choice) stay about. Routing security is not an ancestor of MANET and is the document's purpose (Security Considerations: "extends the security framework for MANET routing protocols"), so it is added.

- add **routing security** (primary): The document secures MANET routing protocol messages with signatures; routing security is not an ancestor of MANET, so it is not implied. Quote (6. Security Considerations): "extends the security framework for MANET routing protocols specified in [RFC7182]"

## RFC7860 (2016) HMAC-SHA-2 Authentication Protocols in User-Based Security Model (USM) for SNMPv3

SNMP, MIB, HMAC → SNMP, MIB, HMAC, SHA

The document chooses HMAC with the SHA-2 family, with specified truncation lengths, as new authentication protocols for SNMPv3 USM, and defines a small MIB module of object identities. Under the algorithm-choice ruling, SHA-2 is about, alongside SNMP, MIB and HMAC. MD5 appears only as the older protocol it contrasts with.

- add **SHA** (secondary): Choosing SHA-224/256/384/512 for the USM protocols is an algorithm choice that the ruling counts as being about the algorithm. Quote (4. The HMAC-SHA-2 Authentication Protocols): "use the SHA-2 hash functions (described in FIPS PUB 180-4 [SHA] and RFC 6234 [RFC6234]) in the HMAC mode"

## RFC7912 (2016) Message Authorizing Email Header Field and Its Use for the Draft and Release Procedure

message format, S/MIME, X.400 → message format, X.400

The document defines the MMHS-Authorizing-Users header field, a draft-and-release procedure, and an updated MIXER mapping to X.400, so message format and X.400 are about. S/MIME is only used to countersign messages (Section 3.3.2 applies existing S/MIME and triple wrapping as specified elsewhere), so it is uses.

- remove **S/MIME** (uses): It uses S/MIME review signatures and triple wrapping as already specified, without changing or profiling S/MIME itself. Second opinion: **keep**. Section 3.3.2 "Authorizing S/MIME Signatures" sets rules for S/MIME itself in this setting. Every verifiable signature SHOULD get a review signature, unverifiable ones MUST be stripped, a chain of review signatures is valid only if all of its signatures verify, and authorizing signatures go on the outer layer of triple wrapping. That goes beyond ordinary use, and the document is largely about how S/MIME countersigning realizes the procedure, so I'm keeping it given the doubt.

## RFC7933 (2016) Adaptive Video Streaming over Information-Centric Networking (ICN)

ICN, streaming, PPSP → ICN, streaming, PPSP, IPTV

The RFC is an ICNRG study of adapting video streaming (DASH, layered coding, PPSP, IPTV, DRM) to ICN, so ICN, streaming and PPSP stay about. IPTV is one of the four named scenarios, with its own analysis of challenges and ICN benefits (Section 7), so it is added as secondary. HTTP, P2P, reliable multicast and AAA are only touched on.

- add **IPTV** (secondary): IPTV is one of the four named scenarios, with a dedicated section analysing its challenges and ICN benefits. Quote (7.2. ICN Benefits for IPTV Delivery): "ICN presents significant advantages for the delivery of IPTV traffic."

## RFC7952 (2016) Defining and Using Metadata with YANG

YANG, JSON, XML → YANG

RFC 7952 defines the YANG "md:annotation" extension and updates RFC 6110, so it is about YANG itself. JSON and XML are only encodings the metadata is expressed in, which counts as use under the encoding rule. The document also places no requirements on NETCONF/RESTCONF beyond naming them.

- remove **JSON** (uses): It defines how annotations are expressed in JSON, but this is encoding data in JSON as designed; JSON itself is not extended. Second opinion: **keep**. The document introduces a new JSON metadata encoding, with the "@" member, the metadata object and the leaf-list array rules, because JSON has no established way to encode metadata (Section 5.2). That is a new convention for JSON-encoded data, not ordinary encoding of data in JSON, so readers of the JSON page would expect it. When in doubt, keep.
- remove **XML** (uses): It encodes annotations as XML attributes and maps them to RELAX NG, which is ordinary use of XML. Second opinion: **agrees**. The XML encoding is ordinary use of XML attributes, and the DSDL/RELAX NG mapping is a YANG-to-schema mapping that extends RFC 6110. Neither changes or extends XML itself, so the document uses XML and is not about it.

## RFC7957 (2016) DISPATCH-Style Working Groups and the SIP Change Process

IETF process, SIP → IETF process

The document is an IETF process BCP defining DISPATCH-style working groups and decoupling the SIP change process from the RAI area. It does not change or analyse SIP itself. SIP is only the subject of the change procedures, so it is a mention. The rejected parents are implied or not about the document.

- remove **SIP** (mentions): The document updates the process for changing SIP and does not change SIP's behaviour, so SIP is named as the object of the process rather than the subject. Second opinion: **agrees**. RFC 7957 only changes IETF area and working-group structure and generalizes DISPATCH triage. It leaves the SIP Change Process unchanged and doesn't alter SIP or add to its specification. SIP is only the object the process governs, so a reader browsing SIP would find little about SIP itself.

## RFC7982 (2016) Measurement of Round-Trip Time and Fractional Loss Using Session Traversal Utilities for NAT (STUN)

STUN, performance measurement, ICE → STUN, performance measurement

The document extends STUN with a new attribute and updates its retransmission rule, so STUN is about. It is a mechanism for measuring RTT and loss, so performance measurement is about. ICE is only a motivating use whose actual use is explicitly out of scope, so it is uses.

- remove **ICE** (uses): The attribute is carried in ICE connectivity checks as designed, but ICE is not extended and how ICE uses the data is out of scope. Second opinion: **agrees**. The document extends STUN, not ICE. The attribute can ride in ICE connectivity checks, but the text says how ICE uses the measurements is out of scope. ICE is a use case and a motivation, not the subject.

## RFC8023 (2016) Report from the Workshop and Prize on Root Causes and Mitigation of Name Collisions

DNS, special-use domain names → DNS, workshop reports

RFC 8023 is a report on a community workshop about DNS name collisions. Under the ruling on workshop reports, only the workshop's own subject (DNS name collisions) and the fact that the document is a workshop report count as about. Reserved and special-use names, IANA and certificates are background items it reports on, so they are mentions.

- remove **special-use domain names** (mentions): RFC 2606 and RFC 6761 reserved names, .home/.corp and 127.0.53.53 are reported as background and ICANN plans, not as the workshop's subject. Second opinion: **agrees**. This is a workshop report, so under the ruling its listed subjects are mentions. RFC 2606/6761 reserved names, .home/.corp and 127.0.53.53 appear as background and ICANN plans. The workshop's own subject is name collisions in the DNS, which the DNS tag covers.
- add **workshop reports** (secondary): The document as a whole is a report of a community workshop, which is what this tag covers. Quote (1. Introduction): "This document is primarily a report on the March 2014 workshop that set out to examine the causes and mitigation of such name collisions"

## RFC8054 (2017) Network News Transfer Protocol (NNTP) Extension for Compression

NNTP, DEFLATE → NNTP, DEFLATE, TLS

The RFC extends NNTP with a COMPRESS command and capability. It chooses DEFLATE as the mandatory algorithm and gives zlib-specific guidance (Section 4), so DEFLATE stays about under the algorithm-choice ruling. It also has a real analysis of compression combined with TLS (CRIME/BREACH), so TLS becomes about. The other rejected tags are uses or mentions.

- add **TLS** (secondary): Section 1.1 and the Security Considerations analyse compression's interaction with TLS (CRIME/BREACH leaking credentials, layering order), so something is learnt about TLS-level compression. Quote (1.1. About TLS-Level Compression): "COMPRESS can be activated after authentication has completed, thus reducing the chances that authentication credentials can be leaked"

## RFC8064 (2017) Recommendation on Stable IPv6 Interface Identifiers

SLAAC, privacy → SLAAC, privacy, addressing

The RFC changes the recommended default IID generation scheme for SLAAC to RFC 7217 and updates RFC 4291 and the link-layer mappings (Section 3), so it is about SLAAC and IPv6 addressing. Privacy is its motivation and is kept. The link-layer and 6LoWPAN/neighbor discovery documents appear only as lists of updated or future-work documents, so they are mentions.

- add **addressing** (secondary): It changes the recommended IID generation default and updates RFC 4291 (IPv6 Addressing Architecture), so it is about IP address architecture and use. Quote (1. Introduction): "this document changes the recommended default IID generation scheme for generating stable IPv6 addresses with SLAAC"

## RFC8073 (2017) Coordinating Attack Response at Internet Scale (CARIS) Workshop Report

workshop reports, incident response, DDoS → workshop reports, incident response

RFC 8073 is an IAB workshop report on coordinating attack response. Under the ruling that subjects listed in a workshop report are mentions, DDoS is only one of five sessions and is judged mentions. Workshop reports and incident response are the subject of the whole document and stay.

- remove **DDoS** (mentions): DDoS is one session among five in a workshop report; listed subjects of a report are mentions. Second opinion: **agrees**. The document is a workshop report whose subject as a whole is coordinating attack response and incident information exchange. DDoS and botnets are one of five sessions, so under the ruling on workshop reports it is a mention. The incident response tag already places the RFC for readers.

## RFC8085 (2017) UDP Usage Guidelines

UDP, congestion control, UDP-Lite, ECN, multicast, tunneling, Diffserv → UDP, congestion control, UDP-Lite, ECN, multicast, tunneling, Diffserv, checksum

RFC 8085 is a BCP of usage guidelines for UDP, with congestion control as the main focus, plus multicast, tunnels, UDP-Lite, ECN and DSCP. All carried tags have dedicated guideline sections and are kept. The checksum tag is added because Section 3.4, Section 3.4.1 and Appendix A set requirements for the UDP checksum itself, including zero-checksum mode.

- add **checksum** (secondary): Sections 3.4 and 3.4.1 and Appendix A constrain use of the UDP checksum, including the IPv6 zero-checksum mode. Quote (3.4. Checksum Guidelines): "The UDP header includes an optional, 16-bit one's complement checksum that provides an integrity check."

## RFC8088 (2017) How to Write an RTP Payload Format

RTP payload format, RTP, media types, SDP → RTP payload format, RTP

RFC 8088 is a guide for authors of RTP payload format specifications, so only RTP payload format is about, and RTP is implied as its parent. Media type and SDP sections (3.4, 7.4, template A.11) show how a payload format uses those technologies, not new learning about them. IETF process, codecs, SIP, SRTP and RTCP are background that a guide mentions, which ruling 3 treats as mentions.

- remove **media types** (uses): The guide describes how a payload format uses media type registration as designed; this is a use, not a change to media types. Second opinion: **agrees**. The document is a how-to guide for RTP payload format authors. Its media type material (Section 3.4.1, Section 7.4, the registration template) describes ordinary use of media type registration per RFC 4855 and RFC 6838, and defines nothing new for media types. Under the ruling on guides, that makes it a mention.
- remove **SDP** (uses): Mapping payload parameters to SDP and offer/answer is ordinary use of SDP by payload formats. Second opinion: **agrees**. Section 3.4.2 explains how payload parameters are mapped to SDP and how they behave under Offer/Answer and declarative use. That is guidance on using SDP as designed, with no SDP extension or real analysis of SDP, inside a guide whose subject is RTP payload formats.

## RFC8091 (2017) A Media Type Structured Syntax Suffix for JSON Text Sequences

media types, JSON → media types

The document registers the +json-seq structured syntax suffix under RFC 6838, so it is about media types. It does not change or extend JSON. It defines a suffix for JSON text sequences (RFC 7464) and uses JSON in the ordinary way, so JSON is uses. The IANA registration is only the vehicle, and fragment identifier text is a registration template field.

- remove **JSON** (uses): It builds a media type suffix on JSON text sequences as designed, without changing or extending JSON itself. Second opinion: **keep**. The document defines the +json-seq suffix for JSON text sequences, a JSON-based format that the JSON tag explicitly covers. It also sets suffix-specific fragment-identifier and processing rules, so readers browsing JSON formats would expect it. The case is doubtful, so I keep the tag.

## RFC8114 (2017) Delivery of IPv4 Multicast Services to IPv4 Clients over an IPv6 Multicast Network

multicast, IPv6 transition, DS-Lite, IGMP, MLD, PIM-SM, SSM → multicast, IPv6 transition, DS-Lite

The document specifies IPv4 multicast delivery over IPv6 multicast, an extension of DS-Lite with mB4/mAFTR and stateless address mapping, so multicast, IPv6 transition and DS-Lite are about. IGMP, MLD, PIM-SM and SSM are run as designed (RFC 4605 proxying, PIM interworking, SSM prefixes) and are not changed, so they are uses.

- remove **IGMP** (uses): The mB4 performs the router portion of IGMP as specified and proxies it per RFC 4605, without changing IGMP. Second opinion: **keep**. The mB4's IGMP-MLD Interworking Function (Section 6.1) is a named new component. Appendix B analyses IGMP/MLD version mismatches, so this is more than ordinary IGMP use.
- remove **MLD** (uses): The mB4 acts as an MLD host sending reports with synthesized addresses, which is ordinary MLD use. Second opinion: **keep**. The IGMP-to-MLD interworking with synthesized addresses is a core specified function. Appendix B covers MLD version interaction and the MLDv2 requirement for SSM, and Section 8.1.1 adds an MLD-to-PIMv4 mode. A reader of MLD would want this.
- remove **PIM-SM** (uses): The mAFTR processes PIM Join/Prune and SPT switching per RFC 7761 without altering PIM-SM. Second opinion: **keep**. Sections 7.2 and 7.3 specify a PIMv6-to-PIMv4 interworking function for the mAFTR, with TIB bridging and shared-tree to SPT switching. This defines PIM behaviour in a new setting, which makes it about PIM-SM.
- remove **SSM** (uses): It supports SSM and ASM modes using SSM address ranges from RFC 4607 as designed. Second opinion: **agrees**. SSM is used as designed: the document takes SSM address ranges from RFC 4607 and supports SSM and ASM modes, without changing or analysing SSM. It is not what the document is about.

## RFC8122 (2017) Connection-Oriented Media Transport over the Transport Layer Security (TLS) Protocol in the Session Description Protocol (SDP)

SDP, TLS → SDP, TLS, SHA

The document defines the SDP 'TCP/TLS' proto and 'fingerprint' attribute and specifies TLS certificate choice and presentation for media, so SDP and TLS stay about. It also chooses the fingerprint hash, moving the preferred hash from SHA-1 to SHA-256 and forbidding MD2/MD5. Under ruling 1 that makes SHA about. TCP and X.509 are only used, and SIP and RTP are only mentioned.

- add **SHA** (secondary): The document chooses the fingerprint hash functions, makes SHA-256 preferred over SHA-1 and deprecates MD2/MD5, which ruling 1 counts as about the algorithm. Quote (7. Security Considerations): "It updates the preferred hash function from SHA-1 to SHA-256 and deprecates the usage of the MD2 and MD5 hash functions."

## RFC8124 (2017) The Session Description Protocol (SDP) WebSocket Connection URI Attribute

SDP, WebSocket → SDP

The document defines a new SDP attribute, "websocket-uri", with offer/answer procedures and IANA registration, so SDP is about. It carries the WebSocket URI and uses WebSocket as designed as a transport (RFC 6455 defines the URI and handshake), so WebSocket is uses.

- remove **WebSocket** (uses): It carries a ws/wss URI and follows RFC 6455 for the handshake without changing or profiling WebSocket itself. Second opinion: **agrees**. The RFC extends SDP with a "websocket-uri" attribute and offer/answer rules. WebSocket is only the transport whose ws/wss URI is advertised. Section 5 and the handshake just follow RFC 6455, and nothing changes WebSocket itself, so it is uses and SDP is the subject.
- note: uses_also: transport mapping is a topic, not a technology

## RFC8143 (2017) Using Transport Layer Security (TLS) with Network News Transfer Protocol (NNTP)

NNTP, TLS → NNTP, TLS, RC4, transport mapping

RFC 8143 updates the NNTP-over-TLS binding (RFC 4642) by requiring TLS BCP 195, preferring implicit TLS on port 563, and dropping the mandatory RC4 cipher suite. NNTP and TLS stay about. RC4 becomes about because the document chooses cipher suites (Section 2 and Appendix A.3), and transport mapping becomes about because it revises the NNTP-over-TLS binding.

- add **RC4** (secondary): The document removes the mandatory RC4 cipher suite and prohibits RC4. Under the ruling that choosing algorithms counts, this is about RC4 as a secondary subject. Quote (2. Updates/Changes to RFC 4642): "NNTP implementations and deployments MUST NOT negotiate RC4 cipher suites"
- add **transport mapping** (secondary): The document revises the binding of NNTP over TLS, including implicit TLS on a dedicated port versus STARTTLS. Quote (Appendix A.2. Related to Implicit TLS): "TCP port 563 is dedicated to NNTP over TLS"

## RFC8146 (2017) Adding Support for Salted Password Databases to EAP-pwd

EAP, scrypt, PBKDF2, PRECIS → EAP, scrypt, PBKDF2, PRECIS, SHA

The document updates EAP-pwd by choosing password preprocessing/salting algorithms (scrypt, PBKDF2, SHA variants, crypt, OpaqueString/SASLprep) and modifying the Commit payload. Under the cryptographic-algorithm ruling, the chosen algorithms (scrypt, PBKDF2, SHA) are about; PRECIS is about because it chooses OpaqueString preprocessing.

- add **SHA** (secondary): The document chooses SHA-1/256/512 as salting hash functions for EAP-pwd, which the ruling counts as about the algorithm. Quote (2.1. Password Preprocessing): "a random salt with SHA-256"

## RFC8148 (2017) Next-Generation Vehicle-Initiated Emergency Calls

eCall, SIP → eCall

The document extends NG eCall to vehicle-initiated ACN calls with VEDS data, new control actions, registries and an INFO package, so eCall is about. The SIP INFO package is a new SIP usage defined for this application, but SIP itself is used as designed, not changed, so SIP is uses. The VEDS media type and the new registries are the document's own, with the media type a registration serving its use.

- remove **SIP** (uses): It carries data in SIP INVITE and INFO with Call-Info per RFC 7852 and RFC 6086, using SIP as designed, including an INFO package registration. Second opinion: **keep**. The document defines a new SIP INFO package (EmergencyCallData.VEDS) in the Info Packages Registry, with a full RFC 6086 section including an applicability analysis of INFO versus MESSAGE, OPTIONS, re-INVITE and SUBSCRIBE. That is an extension of SIP's own registry and framework, not just ordinary use, so it is about SIP.

## RFC8152 (2017) CBOR Object Signing and Encryption (COSE)

COSE, CBOR → COSE, ECDSA, AES, ChaCha20, HMAC, EdDSA

RFC 8152 specifies COSE itself (messages, headers, keys, registries) and also chooses and profiles specific algorithms in Sections 8-10 (ECDSA, EdDSA, HMAC, AES-GCM/CCM/KW, ChaCha20/Poly1305), which under the algorithm-choice ruling makes it about those algorithms. CBOR is the encoding COSE is built on (uses); JOSE is a comparison (mentions); CoAP is used for content formats (uses).

- remove **CBOR** (uses): COSE builds on CBOR as its serialization; the document does not extend or change CBOR itself. Second opinion: **agrees**. COSE is a CBOR-based serialization of signing/encryption; the document uses CBOR as designed (CBOR tags assigned, canonical encoding rules applied to its own structures, CDDL used for description) and does not change or extend CBOR itself, so it is uses.
- add **ECDSA** (secondary): Section 8.1 chooses and profiles ECDSA for COSE (curves, hashes, encoding, key checks), which the ruling counts as about the algorithm. Quote (8.1. ECDSA): "This document defines ECDSA to work only with the curves P-256, P-384, and P-521."
- add **AES** (secondary): Sections 9.2, 10.1, 10.2 and 12.2.1 choose and parameterize AES-CBC-MAC, GCM, CCM and Key Wrap for COSE. Quote (10.2. AES CCM): "We define a matrix of algorithms in this document over the values of L and M."
- add **ChaCha20** (secondary): Section 10.3 registers ChaCha20/Poly1305 as a COSE content encryption algorithm with its own identifier and rules. Quote (10.3. ChaCha20 and Poly1305): "We define one algorithm identifier for this algorithm in Table 11."
- add **HMAC** (secondary): Section 9.1 defines HMAC algorithm variants including truncated forms for COSE. Quote (9.1. Hash-Based Message Authentication Codes (HMACs)): "For use in constrained environments, we define a set of HMAC algorithms that are truncated."
- add **EdDSA** (secondary): Section 8.2 selects pure EdDSA for COSE and defines its identifier and key checks. Quote (8.2. Edwards-Curve Digital Signature Algorithms (EdDSAs)): "For use with COSE, only the pure EdDSA version is used."

## RFC8155 (2017) Traversal Using Relays around NAT (TURN) Server Auto Discovery

TURN, DNS-SD, mDNS, anycast, DNS → TURN, anycast, service discovery

The document is about auto-discovery of TURN servers. It updates RFC 5766 to relax STUN authentication, and it defines an anycast discovery address. Its DNS, DNS-SD and mDNS mechanisms use those technologies in their ordinary way, so those tags are uses. The subject of discovering a service is what the document as a whole covers, so service discovery is added.

- remove **DNS-SD** (uses): It registers TURN service instance names in DNS-SD as DNS-SD was designed to be used, without changing DNS-SD. Second opinion: **agrees**. The document only names TURN service instances (_turn._udp etc.) under DNS-SD's ordinary naming rules; it adds nothing to DNS-SD itself, so it uses DNS-SD.
- remove **mDNS** (uses): It uses ordinary mDNS PTR queries and announcements for _turn service names. Second opinion: **agrees**. Section 5.1 just has clients multicast ordinary PTR queries and servers send standard gratuitous answers; this is ordinary mDNS use, not a change or analysis of mDNS.
- remove **DNS** (uses): It performs S-NAPTR lookups per RFC 5928, which is ordinary DNS use and does not change DNS. Second opinion: **agrees**. S-NAPTR lookups are done as RFC 5928 already defines; the document uses DNS records as designed and adds nothing about DNS itself.
- add **service discovery** (secondary): The whole document is about discovering TURN services on a network, which is the service discovery topic. Quote (Abstract): "need auto-discovery mechanisms that a TURN client could use with minimal or no configuration"

## RFC8157 (2017) Huawei's GRE Tunnel Bonding Protocol

GRE, DSL, cellular → GRE

The document defines a GRE-based tunnel bonding protocol, with a new control channel (GRE protocol type 0xB7EA) and Key and Sequence Number use, so GRE is about. DSL and LTE are the access links it runs over; the document gives no analysis of them, so both are uses.

- remove **DSL** (uses): DSL is one of the two access links the tunnels run over; DSL sync rate is just an attribute, with no analysis of DSL itself. Second opinion: **agrees**. DSL is one of two access links the GRE tunnels run over; the DSL sync rate, bandwidth and link-failure attributes are parameters of the bonding protocol, and nothing new is learned about DSL itself.
- remove **cellular** (uses): LTE is the second access link carrying a GRE tunnel; PDP/PGW address acquisition and 3GPP authentication are used as designed, not analysed. Second opinion: **agrees**. LTE is the second access link carrying a GRE tunnel; obtaining the address via PDP/PGW and 3GPP authentication per TS23.401 are used as designed, with no analysis or extension of cellular networking.
- note: uses_also: anycast is a topic, not a technology

## RFC8206 (2017) BGPsec Considerations for Autonomous System (AS) Migration

BGPsec, RPKI → BGPsec

The document changes BGPsec signing behaviour (double signing with pCount=0, signing in iBGP) for AS migration and updates RFC 8205, so BGPsec is about. RPKI is only used: the ROA requirement is the ordinary application of RFC 6480 ("does not require modification"), and the keys are ordinary RPKI router keys. BGP is the background that RFC 7705 migration works on.

- remove **RPKI** (uses): Origin validation and ROAs are applied as RFC 6480 already defines them, with no change to RPKI itself, so the document uses RPKI. Second opinion: **agrees**. Section 3.1 says origin validation needs no modification and just applies RFC 6480's existing multiple-ROA case. The document's change is to BGPsec signing (pCount=0 double signing), so RPKI is only used.

## RFC8208 (2017) BGPsec Algorithms, Key Formats, and Signature Formats

BGPsec, ECDSA, RPKI → BGPsec, ECDSA, RPKI, SHA

The document chooses ECDSA P-256 with SHA-256 for BGPsec, defines key and signature formats, updates RFC 7935 and creates the BGPsec algorithm suite registry. Under the algorithm-choice ruling, ECDSA and SHA are about. RPKI is about because it updates the RPKI algorithm profile (RFC 7935). BGP only carries the UPDATE messages.

- add **SHA** (secondary): The document mandates SHA-256 as the hash and registers it in the suite, so under the algorithm-choice ruling SHA is about. Quote (2. Algorithms): "The hash algorithm used MUST be SHA-256 [SHS]."

## RFC8284 (2017) Lightweight Directory Access Protocol (LDAP) Schema for Supporting the Extensible Messaging and Presence Protocol (XMPP) in White Pages

LDAP, XMPP → LDAP

The document defines an LDAP schema (JIDObject class and jid attribute) for storing XMPP JIDs, so it extends LDAP's own schema and is about LDAP. XMPP is only the source of the identifier: the document uses the XMPP address format (RFC 7622) and does not change or analyse XMPP, so XMPP is uses.

- remove **XMPP** (uses): It stores XMPP bare JIDs, following the XMPP address format as defined elsewhere, and does not change or analyse XMPP. Second opinion: **agrees**. The document extends LDAP with a JIDObject class and a 'jid' attribute, and it only stores bare JIDs in the format RFC 7622 already defines. It adds nothing to XMPP's behaviour, formats or registries, so XMPP is used and LDAP is the subject.

## RFC8323 (2018) CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets

CoAP, transport mapping, WebSocket, URI → CoAP, transport mapping, URI

RFC 8323 defines CoAP over TCP, TLS and WebSockets, updating RFC 7641 and 7959, and registers four new CoAP URI schemes, so CoAP, transport mapping and URI stay. WebSocket is only used as a substrate: the document defines a subprotocol and handshake use but does not change WebSocket. TCP, TLS, HTTP and UDP are used as intended, and DTLS is only mentioned.

- remove **WebSocket** (uses): CoAP is carried over WebSockets as a subprotocol with the ordinary handshake, and WebSocket itself is not changed. Second opinion: **agrees**. The document carries CoAP over WebSockets using the ordinary RFC 6455 handshake and binary frames. Its only WebSocket-side additions are the "coap" subprotocol registration and the ws/wss URI mapping, which are the registrations such use ordinarily requires. WebSocket itself isn't changed, so this is a use of WebSocket, with CoAP as the subject.

## RFC8331 (2018) RTP Payload for Society of Motion Picture and Television Engineers (SMPTE) ST 291-1 Ancillary Data

RTP payload format, SDP, media types → RTP payload format

RFC 8331 defines a new RTP payload format for SMPTE ANC data. It registers the video/smpte291 media type and gives SDP mappings and offer/answer rules. The SDP and media-type sections are the defined parameters and registration for this payload, so they are uses of those technologies, not changes to them.

- remove **SDP** (uses): It maps its media type and parameters into SDP fmtp lines, FID grouping and offer/answer in the ordinary way. It does not extend SDP. Second opinion: **agrees**. The SDP section (Sections 4-5) maps the media type's parameters into a=rtpmap/a=fmtp lines, FID grouping and offer/answer in the ordinary way per RFC 4855. It adds no new SDP attribute or semantics, so SDP is used, not the subject.
- remove **media types** (uses): It registers video/smpte291, which is the registration an RTP payload format ordinarily requires. It does not change media type rules. Second opinion: **agrees**. It registers video/smpte291, the registration an RTP payload format ordinarily needs under RFC 4855 and RFC 6838. It doesn't change media type rules or the registry, so the media types tag is a use.

## RFC8341 (2018) Network Configuration Access Control Model

NETCONF, RESTCONF, YANG → NETCONF, RESTCONF, YANG, authorization

RFC 8341 defines NACM, the access control model and ietf-netconf-acm YANG module for NETCONF, and extends it to RESTCONF. NETCONF, RESTCONF and YANG are kept as about, since the document defines access control for them and extends the YANG module and statements. The rejected tags are transports or encodings that the document uses or mentions only in passing, except authorization, which is a topic the document is about.

- add **authorization** (primary): The document is an access control and authorization model, which is its central subject, not just a property of it. Quote (Abstract): "There is a need for standard mechanisms to restrict NETCONF or RESTCONF protocol access for particular users"

## RFC8351 (2018) The PKCS #8 EncryptedPrivateKeyInfo Media Type

media types, PKI, PRECIS → media types, PKI, PRECIS, character sets

The RFC registers the application/pkcs8-encrypted media type, so media types is about. The password-mapping parameter defines charset values and PRECIS profile choices, which is part of the registration, so PRECIS and character sets are about. PKI is only a context for the carried key, and PBKDF2, ASN.1 and password hashing are not specified or changed here.

- add **character sets** (secondary): The parameter specifies which charset a recipient tries first when mapping a password to octets, and it defines special values beyond the IANA Character Sets registry. Quote (2. Registration Application): "this parameter specifies the charset (see Section 1.3 of [RFC2978]) that a recipient should attempt first, in "reverse", when mapping from a sequence of characters to an octet string"

## RFC8352 (2018) Energy-Efficient Features of Internet of Things Protocols

IoT, CoAP, 6LoWPAN, RPL, energy management → IoT, energy management

RFC 8352 is an informational overview of energy-saving techniques across the constrained-node protocol stack. Its abstract says it "provides an overview of energy-efficient mechanisms available at each layer". Under the survey ruling, the protocols it reviews (CoAP, 6LoWPAN, RPL) are mentions. Only the document's own subjects, IoT energy efficiency and energy management, are about.

- remove **CoAP** (mentions): CoAP gets its own section, but as one layer in an overview; the survey ruling makes it a mention. Second opinion: **agrees**. The document is a layered overview (abstract: 'overview of energy-efficient mechanisms available at each layer'). CoAP's features (observe, proxies, timers) are summarised from RFC 7252 and other work, and it specifies nothing new for CoAP, so it is a listed subject.
- remove **6LoWPAN** (mentions): Section 4 reviews 6LoWPAN's energy effects as one part of the layered overview; it is a listed subject, not the document's subject. Second opinion: **agrees**. Section 4 summarises existing 6LoWPAN fragmentation, header compression and 6LoWPAN-ND as one layer of the survey. It changes or profiles nothing in 6LoWPAN.
- remove **RPL** (mentions): Section 5 summarises RPL control traffic and metrics from other work (Powertrace, RFC 6551) as part of the survey. Second opinion: **agrees**. Section 5 is two short paragraphs reporting Powertrace findings and RFC 6551's Node Energy metric. That is a survey mention of RPL, not a document about RPL.

## RFC8385 (2018) Transparent Interconnection of Lots of Links (TRILL) Transparent Transport over MPLS

TRILL, VPLS, pseudowire → TRILL, VPLS

The document specifies how to interconnect TRILL sites over an MPLS provider network, via a VPLS model and a new VPTS/TIR model (Sections 3-6). TRILL is about; VPLS is used unchanged in Model 1 and compared in Section 5, so it is kept. Pseudowires are used as RFC 7173 defines, so that tag is uses.

- remove **pseudowire** (uses): It uses PPP or Ethernet pseudowires exactly as RFC 7173 specifies, with no changes to the packet format, so it uses them as designed. Second opinion: **agrees**. The document states the VPTS model uses PPP or Ethernet pseudowires as RFC 7173 specifies, with no packet-format changes, and the VPLS model likewise needs no change. It defines no new pseudowire behaviour or registrations, so pseudowires are used as designed. The section on packet processing between pseudowires only describes TRILL forwarding across them.

## RFC8390 (2018) RSVP-TE Path Diversity Using Exclude Route

RSVP-TE, GMPLS, PCE → RSVP-TE

The RFC extends RSVP-TE (updates RFC 4874) with new XRO/EXRS diversity subobjects, processing rules and error sub-codes, so RSVP-TE is about. GMPLS UNI is the motivating scenario but the document only runs in that setting. PCE Path Key is used as an identifier type, which uses PCE and does not extend it.

- remove **GMPLS** (uses): The GMPLS UNI overlay is a motivating deployment scenario; the document does not extend or analyse GMPLS itself. Second opinion: **keep**. The GMPLS UNI overlay model drives the document: the EN/CN scenario, UNI-N path computation, crankback, and L1VPN/PIT handling shape the mechanism, and it extends GMPLS-era RSVP-TE signalling (RFC 3473/4874 XRO/EXRS). The tagger's secondary tag is defensible; when in doubt, keep.
- remove **PCE** (uses): A PCE-allocated Path Key, defined in RFC 5553, is used as one identifier type; PCE itself is not changed or analysed. Second opinion: **keep**. One of the three identifier types, the PCE-Allocated Identifier, is defined here. Its Diversity Identifier Source Address carries the PCE ID. Section 2.3 specifies how the processing node consults a PCE for diverse path computation, so PCE users would expect to find this RFC. When in doubt, keep.

## RFC8392 (2018) CBOR Web Token (CWT)

CBOR, COSE, JWT → CBOR, JWT

RFC 8392 defines CWT, a CBOR-encoded claims set protected with COSE, derived from JWT. CBOR is used as the encoding but the document also defines a CBOR tag (61) and registers it in the CBOR Tags registry. COSE is used as a component. JWT is the counterpart whose claims it reuses, so it stays under the doubt rule.

- remove **COSE** (uses): Creating and validating a CWT simply applies COSE sign, MAC and encrypt operations as RFC 8152 defines them, with no change to COSE itself. Second opinion: **keep**. CWT is a COSE-based token: its creation and validation are defined as COSE sign/MAC/encrypt operations, including nesting, and it defines a CWT tag that must prefix a COSE tag and an application/cwt content type. It is the principal COSE application, and the tagger made COSE a primary tag, so a reader on the COSE page would expect it. The document does more than use COSE as designed. When in doubt, keep.
- note: flag: removes COSE, the tagger's primary tag

## RFC8403 (2018) A Scalable and Topology-Aware MPLS Data-Plane Monitoring System

segment routing, OAM, MPLS → OAM

The document describes an MPLS/SR path monitoring system (PMS) for OAM: continuity checks, connectivity verification and fault localization. SR is the mechanism it builds on (label stacks of Node-SIDs and Adj-SIDs) and MPLS is the data plane it monitors, so both are used as designed. The document defines OAM monitoring and does not extend SR or MPLS.

- remove **segment routing** (uses): The PMS builds SR label stacks from existing SIDs as SR was designed to be used. It does not change, extend or analyse SR. Second opinion: **keep**. This is an SR OAM document from the spring working group. Its abstract and title centre on how SR's topology awareness and Node-SID and Adj-SID label stacks enable domain-wide data-plane monitoring. Section 6 also applies SR to monitoring non-SR LDP and RSVP-TE LSPs. Readers browsing SR would expect it, and the first reviewer's "merely uses SR" call is doubtful.
- remove **MPLS** (uses): The monitoring packets are ordinary MPLS label-stacked packets, and the document does not change or profile MPLS. Second opinion: **keep**. The whole document is about monitoring the MPLS data plane: LSP continuity checks, connectivity verification and fault localization, building on MPLS ping/traceroute (RFC 8029). That is measuring and operating MPLS itself, which the instructions count as about, so MPLS readers would want it.
- note: flag: removes segment routing, the tagger's primary tag

## RFC8404 (2018) Effects of Pervasive Encryption on Operators

operational security, privacy, TLS, IPFIX, performance measurement → operational security, privacy

RFC 8404 is a catalogue/summary of operator, hosting and enterprise practices affected by encryption, written to inform protocol work. Under ruling 3, subjects it lists (TLS, IPFIX, performance measurement, IPsec, SFC, etc.) are mentions; only operational security and privacy reflect the document as a whole.

- remove **TLS** (mentions): TLS is one of the encryption types listed in a catalogue of affected practices, so it is a mention under the survey ruling. Second opinion: **agrees**. The document is a catalogue of operator practices affected by encryption; TLS (SNI, ALPN, interception) is one of several encryption types discussed, a listed subject under the survey ruling, and the document doesn't define or extend TLS.
- remove **IPFIX** (mentions): IPFIX gets a short section within a catalogue of affected practices; it is a listed subject, not the document's subject. Second opinion: **agrees**. IPFIX has a single short section (6.1) in a survey; it only notes that some IEs become unavailable, with no new IPFIX behaviour or analysis. It is a listed subject, not the document's subject.
- remove **performance measurement** (mentions): Passive performance monitoring is one of many catalogued practices, a recurring theme but not the document's subject. Second opinion: **agrees**. Passive performance monitoring is one of many catalogued operator practices (Sections 3.2.1, 4.1.2). Under the survey ruling it is a mention, since the document as a whole is about encryption's effect on operations.

## RFC8424 (2018) Extensions to RSVP-TE for Label Switched Path (LSP) Ingress Fast Reroute (FRR) Protection

RSVP-TE, IP fast reroute → RSVP-TE

The RFC extends RSVP-TE with a new INGRESS_PROTECTION object and procedures for protecting the LSP ingress, so RSVP-TE and its parent traffic engineering are about. The "IP fast reroute" tag is IP/LDP FRR, and this document is MPLS TE FRR built on RFC 4090, so it is wrong-meaning. MPLS-TP and BFD are only mentioned as background and as a detection example.

- remove **IP fast reroute** (wrong-meaning): The tag means IP and LDP fast reroute (loop-free alternates); this is RSVP-TE MPLS TE LSP FRR, a different mechanism. Second opinion: **agrees**. The tag means IP and LDP fast reroute (loop-free alternates). RFC 8424 extends RSVP-TE MPLS TE LSP FRR (RFC 4090) to the ingress node, which is a different mechanism. RSVP-TE already covers it.

## RFC8432 (2018) A Framework for Management and Control of Microwave and Millimeter Wave Interface Parameters

YANG, SDN, network management → YANG, network management

The RFC is a framework, use-case, requirements and gap analysis for a YANG data model for microwave radio link interfaces, so YANG and network management are about. The SDN section only describes how an SDN controller would select operation modes, so SDN is a use or mention. It is not an analysis that teaches something new about SDN.

- remove **SDN** (mentions): SDN is one possible management approach discussed briefly in Section 3.2; the document neither defines nor analyses SDN. Second opinion: **agrees**. SDN is only one of two possible management approaches (Section 3.2 plus a terminology entry and the operation-mode example). The document is about a YANG model framework for radio-link interfaces, and it neither defines nor analyses SDN. It only notes that an SDN controller could use the model.

## RFC8443 (2018) Personal Assertion Token (PASSporT) Extension for Resource Priority Authorization

STIR, SIP, JWT → STIR

The document extends PASSporT and STIR with a new "rph" ppt type and defines SIP authentication and verification behaviour for it. JWT is only used as the claim container with a registry entry, and SIP is used as the carrier for the Identity header.

- remove **SIP** (uses): It uses SIP's Resource-Priority header and Identity header as designed, and defines no new SIP behaviour beyond STIR verification. Second opinion: **keep**. The document has a section specifying SIP-specific behaviour. It covers how an authentication service derives the claim from the Resource-Priority header, how a verifier handles it for INVITEs, and that the header SHOULD be stripped when verification fails. It secures the SIP Resource-Priority header, so it is more than ordinary use of SIP.
- remove **JWT** (uses): It defines a claim carried in a JWT and registers it in the JWT Claims registry, which is ordinary use of JWT's extension mechanism. Second opinion: **keep**. The document defines a new JWT claim, "rph", and registers it in the JWT Claims registry, which is JWT's own registry. That is an extension of JWT, not merely carrying data in a JWT. The tagger also treats the claim structure as the core of the document, so with doubt this stays.

## RFC8460 (2018) SMTP TLS Reporting

SMTP, TLS, DANE, media types, JSON → SMTP, TLS, DANE, media types

RFC 8460 defines SMTP TLS Reporting: a TXT policy, JSON report schema, and delivery over email or HTTPS, covering STARTTLS, DANE and MTA-STS failures. SMTP and DANE stay as about (it adds reporting for DANE with its own result types, Sec 4.3.2.1). TLS is about because the reports analyse TLS negotiation failures. Media types are registered here, so they stay. JSON is only the report encoding, so it is uses.

- remove **JSON** (uses): JSON is used as the encoding for the report, which is the ordinary use of I-JSON, not a change to JSON itself. Second opinion: **agrees**. The document uses I-JSON (RFC 7493) as the encoding for its report schema, which is ordinary use of JSON. It adds nothing to JSON itself: no JSON extension, profile or JSON registry entry. The tlsrpt+json media type is a registration for the report format, not a change to JSON.

## RFC8461 (2018) SMTP MTA Strict Transport Security (MTA-STS)

SMTP, TLS, DANE → SMTP, TLS

RFC 8461 defines MTA-STS, a policy mechanism that secures SMTP delivery with authenticated TLS. SMTP is about. TLS is kept as about because the document sets certificate validation, SNI and minimum-version rules for SMTP. DANE is a comparison only (Section 2), so it is mentions. DNS, HTTP, X.509 and ABNF are used as designed.

- remove **DANE** (mentions): DANE appears as a related technology to compare with, and senders must not let MTA-STS override a failing DANE validation. The document neither specifies, extends nor analyses DANE. Second opinion: **agrees**. DANE is only a related technology in Section 2 and a rule that MTA-STS must not override a failing DANE validation. The document doesn't specify, extend or profile DANE. The comparison is a mention, not a real analysis that teaches something new about DANE.
- note: uses_also: IANA is a topic, not a technology

## RFC8462 (2018) Report from the IAB Workshop on Managing Radio Networks in an Encrypted World (MaRNEW)

workshop reports, cellular, congestion control, privacy, CDN → workshop reports

RFC 8462 is an IAB/GSMA workshop report, so under ruling 3 only the workshop itself is about; the subjects it lists or reports on (cellular, congestion control, privacy, CDN, TCP, QUIC and so on) are mentions. Only workshop reports is kept.

- remove **cellular** (mentions): Mobile radio networks are the workshop's setting, but in a workshop report the subjects it covers are mentions. Second opinion: **keep**. The workshop's own subject is managing mobile radio access networks (RAN differences, 3GPP PCC-QoS, base stations, 5G), so cellular is the subject of the workshop as a whole rather than a listed item.
- remove **congestion control** (mentions): Congestion control is one recurring suggestion listed in the report, so it is a mention under the workshop-report ruling. Second opinion: **agrees**. Congestion control is one of many suggested solutions listed in the report (alongside caching, APIs, AQM and others). Under the workshop-report ruling that makes it a mention.
- remove **privacy** (mentions): Privacy is a recurring theme and has a session, but the workshop report only reports on it. Second opinion: **keep**. The workshop aims to reconcile network management with user privacy. The abstract and Security Considerations name privacy versus performance as the central interaction, and there is a dedicated privacy session and a privacy principle.
- remove **CDN** (mentions): CDNs have a session, but the report only reports on them, so the subject is a mention. Second opinion: **agrees**. CDNs get one session and some suggested solutions, but the workshop as a whole is about radio network management. Under the workshop-report ruling CDNs are a mention.

## RFC8465 (2018) Using the Mobile Equipment Identity (MEID) URN as an Instance ID

SIP, URN, cdma2000 → SIP

The document specifies how the MEID URN is used as a SIP Instance ID, with UAC, UAS and registrar procedures, so SIP is about. The URN namespace is defined in RFC 8464, and this document only uses it as an identifier in "+sip.instance". The cdma2000 context is background and use cases, not the subject.

- remove **URN** (uses): The URN namespace and NSS are defined in RFC 8464; this document only uses that URN as an Instance ID value. Second opinion: **agrees**. The namespace and NSS are defined in RFC 8464. This document only says how an existing MEID URN is placed in the SIP "+sip.instance" parameter, which is the ordinary use of a URN as an identifier value.
- remove **cdma2000** (mentions): 3GPP2 networks supply the background and use cases, but nothing is learnt about or specified for cdma2000 itself. Second opinion: **keep**. The document is written for 3GPP2 networks. It defines 3GPP2-specific UAC and registrar procedures for IMS registration and emergency sessions, using the MEID as the device identifier common to 1xCS and IP. Readers of cdma2000 would plausibly want it, and I'm not confident it only mentions the subject.

## RFC8470 (2018) Using Early Data in HTTP

HTTP, TLS → HTTP

The document defines the Early-Data header field and the 425 status code and sets HTTP client, server and intermediary rules, so HTTP is about. TLS 1.3 early data is the thing being mitigated, but the document only works within the TLS mechanism as designed and adds nothing to TLS itself, so TLS is uses.

- remove **TLS** (uses): It relies on TLS 1.3 early data and its anti-replay mechanisms as specified, defining only HTTP-level signalling and not changing or analysing TLS itself. Second opinion: **keep**. The document is about using TLS 1.3 early data (0-RTT) safely. It gives guidance on how servers and clients should handle it, including rejecting it at the TLS layer, deferring processing until the handshake completes, and replay across server instances. It also analyses how early-data replay behaves in HTTP, so a reader browsing TLS would want it. I'm keeping it because I'm in doubt.

## RFC8477 (2018) Report from the Internet of Things (IoT) Semantic Interoperability (IOTSI) Workshop 2016

IoT, YANG → IoT, workshop reports

RFC 8477 is an IAB workshop report on IoT semantic interoperability, so IoT is the subject of the document as a whole. Under the ruling on workshop reports, the technologies it lists (YANG, XML, JSON, SNMP, SenML, CoAP) are only mentions. The document is itself a workshop report, so that tag is added.

- remove **YANG** (mentions): YANG is one of several data modelling languages listed in a workshop report, so it is only a mention. Second opinion: **agrees**. This is a workshop report, and under the ruling on workshop reports the subjects it lists are mentions. YANG appears as one of several modelling languages (alongside RAML, RDF and XML Schema) and in a pyang example. The workshop's own subject is IoT semantic interoperability, not YANG.
- add **workshop reports** (primary): The document is an IAB workshop report, which is what this tag covers. Quote (Abstract): "this document is a report on the proceedings of the workshop"

## RFC8484 (2018) DNS Queries over HTTPS (DoH)

DoH, media types, HTTP caching → DoH, HTTP caching

RFC 8484 defines DoH, mapping DNS query-response pairs onto HTTP exchanges. Section 5.1 is a real analysis of how DNS TTLs and HTTP caches interact, so HTTP caching stays. Registering application/dns-message is the ordinary registration this use needs, so media types is uses. HTTP, TLS, HTTP/2 and URI are used as designed.

- remove **media types** (uses): It defines and registers application/dns-message, the registration its own protocol needs, rather than being about media type rules. Second opinion: **agrees**. The document registers application/dns-message because DoH needs a media type for its own messages. That is the ordinary registration a using protocol requires, and it adds nothing to media type rules or the registry. The document is about DoH, not about media types.

## RFC8517 (2019) An Inventory of Transport-Centric Functions Provided by Middleboxes: An Operator Perspective

TCP, NAT, firewall, transport, MPTCP → TCP, transport

The document is an inventory of middlebox functions that act on transport-layer information, written to inform transport protocol design. Under the catalogue ruling, the functions it lists (NAT, firewall, MPTCP proxy) are mentions. Only transport, the subject of the whole document, and TCP, its declared focus in the abstract, remain about.

- remove **NAT** (mentions): NAT is one entry in the catalogue of middlebox functions (Section 3.1), so it is only mentioned. Second opinion: **agrees**. The document is an inventory of middlebox functions, and NAT is one short entry (Section 3.1). Under the ruling on surveys and catalogues, a listed subject is only a mention.
- remove **firewall** (mentions): Firewall is one listed function (Section 3.2) in a catalogue, so it is only mentioned. Second opinion: **agrees**. Firewalls get one short entry (Section 3.2) in a catalogue of middlebox functions. Under the ruling on surveys and catalogues, that is only a mention.
- remove **MPTCP** (mentions): MPTCP proxies are one catalogued function (Section 3.7), so MPTCP is only mentioned. Second opinion: **agrees**. MPTCP proxies and Conversion Points are one catalogued function (Section 3.7). The document does not extend or analyse MPTCP, so under the catalogue ruling it is only a mention.

## RFC8522 (2019) Looking Glass Command Set

HTTP APIs, BGP, traceroute → HTTP APIs, network management

The RFC defines a Looking Glass HTTP/JSON API, so HTTP APIs is about. Its BGP and traceroute commands only expose router output through that API; the document does not specify or analyse BGP or traceroute. It also defines a command set for querying routers, which makes network management about.

- remove **BGP** (mentions): The show bgp commands only return router CLI output through the API; BGP itself is not specified, extended or analysed. Second opinion: **keep**. Looking glasses exist to expose BGP routing table, neighbor and summary data (Intro; three of the commands are show bgp, with its own query parameters for address family). That makes it a borderline case that BGP operators would plausibly want, so I resolved the doubt toward keeping.
- remove **traceroute** (mentions): The traceroute command is one API function that returns raw router output; traceroute itself is not defined or changed. Second opinion: **agrees**. Traceroute is just one optional command (Section 3.1.2) that passes through raw router output. The document doesn't define, change or analyse traceroute, so it only uses it.
- add **network management** (primary): The document defines a command set and API for querying routers for diagnostics and routing information, which is operational router access. Quote (Abstract): "provide application programmers uniform access to the Looking Glass service"
- note: uses_also: IANA is a topic, not a technology

## RFC8572 (2019) Secure Zero Touch Provisioning (SZTP)

autonomic networking, YANG, RESTCONF, DHCP, CMS → autonomic networking

RFC 8572 defines SZTP, a bootstrapping protocol with its own YANG modules, a RESTCONF-based bootstrap API and DHCP options. YANG, RESTCONF, DHCP and CMS are all used in the ordinary way as encoding, transport or component, so only the bootstrapping topic stays about. The DHCP options are new but DHCP's own specification is not changed; the CMS content types are registrations required by use.

- remove **YANG** (uses): The YANG modules just encode SZTP's own data and API; YANG is used as designed, not extended. Second opinion: **agrees**. The two YANG modules just model SZTP's own conveyed information and bootstrap API, and the example device model is non-normative. This uses YANG as designed and does not extend or profile it.
- remove **RESTCONF** (uses): The bootstrap server API is defined as RPCs on a standard RESTCONF server, using RESTCONF as designed. Second opinion: **agrees**. The bootstrap server is defined as a standard RESTCONF server exposing two RPCs. RESTCONF is used as designed and is not extended or changed.
- remove **DHCP** (uses): New DHCP redirect options are defined to carry SZTP data, a use of DHCP's option mechanism rather than a change to DHCP itself. Second opinion: **keep**. Section 8 defines new DHCPv4 and DHCPv6 SZTP redirect options (143 and 136). It specifies client and server behaviour for them and makes IANA registrations in the DHCP registries. That is a new option in DHCP's own option space, so it counts as about DHCP.
- remove **CMS** (uses): The artifacts are encoded as CMS structures (signed/enveloped data) with content type registrations, which is ordinary use of CMS as a component. Second opinion: **agrees**. The artifacts are ordinary CMS SignedData and EnvelopedData structures, and the two content-type OIDs are the registrations that use ordinarily requires. The document does not change CMS or profile it beyond using it as a component.

## RFC8578 (2019) Deterministic Networking Use Cases

DetNet, 6TiSCH → DetNet

RFC 8578 is a use-case catalogue for DetNet; the DetNet tag is about the document as a whole. Under the ruling on surveys and catalogues, 6TiSCH (one use-case section) is only a mention, and all rejected tags stay rejected.

- remove **6TiSCH** (mentions): In a catalogue of use cases, 6TiSCH is one section's subject and under the ruling that is a mention, not the document's subject. Second opinion: **agrees**. RFC 8578 is a use-case collection for DetNet, and under the ruling on surveys and catalogues the subjects it reports on are mentions. Section 5 is one industry's use case and does not change or specify 6TiSCH. The document as a whole is about DetNet.

## RFC8601 (2019) Message Header Field for Indicating Message Authentication Status

email authentication, message format, DKIM, SPF → email authentication, message format, DKIM

RFC 8601 specifies the Authentication-Results header field and its registries, reporting email authentication results. Email authentication, message format and DKIM (which it extends with header.a/header.s) stay about; SPF is only reported as a method with results defined by the SPF spec, so it is uses. The rejected tags are mentions, uses or implied.

- remove **SPF** (uses): SPF result values are incorporated by reference from the SPF spec; the document only reports SPF results with the usual smtp ptype and adds a policy result within its own framework. Second opinion: **keep**. Section 2.7.2 is a dedicated SPF section that defines an additional SPF result, "policy". It also fixes how SPF results are reported (smtp.mailfrom, smtp.helo) and updates the SPF entries in the IANA registries. That is more than using SPF as designed, and it parallels the DKIM treatment, so I'm not confident enough to drop SPF.

## RFC8608 (2019) BGPsec Algorithms, Key Formats, and Signature Formats

BGPsec, RPKI, ECDSA → BGPsec, RPKI, ECDSA, SHA

The document chooses the signature and hash algorithms (ECDSA P-256 with SHA-256) for BGPsec and defines key and signature formats and the algorithm suite registry. Under the algorithm-choice ruling, ECDSA and SHA are about; BGPsec is about; RPKI is profiled and updated (RFC 7935), so it is kept.

- add **SHA** (secondary): The document chooses SHA-256 as the hash for the BGPsec suite and registers it in the algorithm suites, which the ruling counts as about. Quote (2.2.1. Algorithm ID 0x01 (1) - (ECDSA P-256)): "The hash algorithm used MUST be SHA-256 [SHS]."

## RFC8618 (2019) Compacted-DNS (C-DNS): A Format for DNS Packet Capture

DNS, CBOR, packet capture → DNS, packet capture

RFC 8618 defines the C-DNS capture format, so DNS and packet capture are about. It builds the format in CBOR, with a CDDL schema, and that is use as intended, so CBOR is uses. The Section 5 and Appendix C comparisons of serialisation formats do not make it about CBOR.

- remove **CBOR** (uses): CBOR is the encoding for the format's maps and arrays. The document does not change or profile CBOR; Section 5 and Appendix C only justify the choice. Second opinion: **agrees**. C-DNS is defined in CBOR maps and arrays with a CDDL schema, which is ordinary use of CBOR as an encoding. It adds no CBOR tags, profile or extension, and its only CBOR-specific discussion is why CBOR was chosen (Section 5, Appendix C) and a note that it makes no Canonical CBOR recommendation (Section 11).

## RFC8643 (2019) An Opportunistic Approach for Secure Real-time Transport Protocol (OSRTP)

SRTP, SDP → SRTP

RFC 8643 defines OSRTP, a way to negotiate SRTP with fallback to plain RTP, so it is about SRTP. It uses SDP offer/answer in the ordinary way: the abstract says it "does not require Session Description Protocol (SDP) extensions or features". SDP is therefore uses.

- remove **SDP** (uses): OSRTP adds no SDP extensions or attributes and only uses existing offer/answer and keying attributes as designed. Second opinion: **keep**. The normative core is Section 3, "SDP Offer/Answer Considerations". It defines new offer/answer procedures: an RTP/AVP offer that carries SRTP keying attributes signals OSRTP, the answerer must pick one keying method, and the rules for subsequent offers. That goes beyond using SDP as designed, even though no new attributes are added, so a reader browsing SDP would expect it. When in doubt, keep.

## RFC8686 (2020) Application-Layer Traffic Optimization (ALTO) Cross-Domain Server Discovery

ALTO, DNS, service discovery → ALTO, service discovery

The document specifies a DNS U-NAPTR-based discovery procedure for ALTO servers, so ALTO and service discovery are about. DNS is used as designed (NAPTR lookups in reverse trees) rather than extended or analysed, so DNS is uses. DNSSEC, DoT, HTTP, NAT and DHCP are only required, mentioned or used; P2P is an example scenario.

- remove **DNS** (uses): It uses reverse-DNS U-NAPTR lookups as designed, without extending or analysing DNS itself. Second opinion: **keep**. The document specifies a DNS-based procedure in its own right: it defines reverse-tree name construction and truncation, U-NAPTR lookups in in-addr.arpa/ip6.arpa, and error handling. It also covers DNS load, delegation (BCP 20) and DNSSEC operator guidance, so it goes beyond using DNS as designed and a reader browsing DNS would expect it.

## RFC8691 (2019) Basic Support for IPv6 Networks Operating Outside the Context of a Basic Service Set over IEEE Std 802.11

vehicular networking, WiFi, IPv6, SLAAC → vehicular networking, WiFi, IPv6, SLAAC, neighbor discovery, privacy

The document specifies IPv6 over 802.11-OCB for vehicular links, so the four carried tags stay. Appendix I and Section 4.6 analyse where IPv6 ND works and fails on OCB links, which is a real analysis, so neighbor discovery is added. Sections 5.1 to 5.3 give a substantial privacy treatment, so privacy is added as well.

- add **neighbor discovery** (secondary): Section 4.6 and Appendix I analyse how ND, DAD and AR behave and fail on OCB links, which is new learning about ND. Quote (Appendix I): "the operation of DAD and AR as specified by [RFC4861] cannot be guaranteed"
- add **privacy** (secondary): Sections 5.1-5.3 substantially treat privacy risks of MAC addresses and IIDs and pseudonymization for vehicles. Quote (5.1 Privacy Considerations): "there is a strong necessity to use protection tools such as dynamically changing MAC addresses"

## RFC8705 (2020) OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens

OAuth, JWT, TLS, X.509 → OAuth, JWT, X.509, SHA

RFC 8705 extends OAuth 2.0 with mutual-TLS client authentication and certificate-bound tokens, and defines a new JWT confirmation member (x5t#S256) and an introspection "cnf" registration. TLS is used as a mechanism, and the document adds no new behaviour to TLS itself. X.509 is used and given matching rules, with Section 7.4–7.5 analysing pitfalls. SHA-256 is chosen as the thumbprint hash, and Section 7.2 discusses that choice, so SHA is about.

- remove **TLS** (uses): Uses mutual TLS as designed as a proof-of-possession and authentication mechanism, without changing TLS; its configuration notes only say how TLS is used. Second opinion: **agrees**. The RFC extends OAuth and uses mutual TLS as designed, for client authentication and proof of possession. It adds no TLS extension, option or registry entry. Its TLS notes (stack configuration, termination, endpoint aliases, version and privacy remarks) only say how TLS is used, so TLS is uses.
- add **SHA** (secondary): Choosing SHA-256 as the thumbprint hash is a deliberate algorithm choice, discussed in Section 7.2, so it counts under the algorithm ruling. Quote (7.2 Certificate Thumbprint Binding): "The SHA-256 hash function was used because it meets the aforementioned requirement while being widely available."

## RFC8709 (2020) Ed25519 and Ed448 Public Key Algorithms for the Secure Shell (SSH) Protocol

SSH, EdDSA, Curve25519 → SSH, EdDSA

The document specifies the ssh-ed25519 and ssh-ed448 public key algorithms for SSH and updates RFC 4253. Under the ruling on algorithm choice, choosing Ed25519/Ed448 for SSH is about EdDSA, and it is about SSH. Curve25519 is only the underlying curve family. The document does not use or change Curve25519/Curve448 key agreement. The SSHFP section only adds a code point.

- remove **Curve25519** (mentions): Curve25519/Curve448 are only the curves underlying EdDSA. The document specifies signatures and never addresses the curves or their key agreement, so this is a passing link. Second opinion: **agrees**. The document specifies Ed25519/Ed448 signature algorithms for SSH and defers all key and signature details to RFC 8032. It never addresses Curve25519/Curve448 or their key agreement, so it is about EdDSA rather than the curves.

## RFC8731 (2020) Secure Shell (SSH) Key Exchange Method Using Curve25519 and Curve448

SSH, Curve25519 → SSH, Curve25519, SHA

The document specifies SSH key exchange methods built on Curve25519/Curve448 and fixes the hash for each (SHA-256 for curve25519-sha256, SHA-512 for curve448-sha512). Under the algorithm-choice ruling, choosing those hashes makes SHA a subject, so it is added as secondary. The IANA registration is the ordinary registration this kind of use requires.

- add **SHA** (secondary): The document chooses SHA-256 and SHA-512 as the hash for each method and discusses that choice in its security considerations, which the algorithm-choice ruling treats as being about the algorithm. Quote (3. Key Exchange Methods): "The hash used is SHA-256 for "curve25519-sha256" and SHA-512 for "curve448-sha512"."

## RFC8732 (2020) Generic Security Service Application Program Interface (GSS-API) Key Exchange with SHA-2

GSS-API, SSH, elliptic curve → GSS-API, SSH, elliptic curve, SHA, Curve25519

RFC 8732 updates RFC 4462 to move SSH GSS-API key exchange from SHA-1 to SHA-2 and adds ECDH methods with NIST curves, X25519 and X448. Under the algorithm-choice ruling, the hashes and curves it selects are subjects, so SHA and Curve25519 are added. MD5 is only used for method-name derivation, as RFC 4462 specifies.

- add **SHA** (secondary): The document replaces SHA-1 with SHA-256/384/512 in the exchange hash, which is a significant algorithm choice that counts as a subject under the ruling. Quote (2. Rationale): "we propose the use of hashes based on SHA-2 [RFC6234] with DH group14, group15, group16, group17, and group18"
- add **Curve25519** (secondary): The document chooses X25519 and X448 for the ECDH methods, which is an algorithm choice under the ruling. Quote (2. Rationale): "as well as the X25519 and X448 [RFC7748] curves."

## RFC8754 (2020) IPv6 Segment Routing Header (SRH)

SRv6, HMAC → SRv6, IPv6, ICMP

RFC 8754 defines the SRH, its TLVs and endpoint processing, so SRv6 is about. The HMAC TLV uses HMAC as RFC 2104 defines it and mandates SHA-256 only as a Key ID option, so it does not make a new algorithm choice; HMAC is uses. IPv6 is extended with a new routing type and ICMP code, so it is about; ICMP gets a new Parameter Problem code, so it is about too.

- remove **HMAC** (uses): The HMAC TLV computes HMAC per RFC 2104 and leaves algorithm and key selection to the Key ID; it uses HMAC rather than specifying or changing it. Second opinion: **keep**. Section 2.1.2 defines the SRH HMAC TLV. It chooses HMAC as the SRH integrity mechanism, specifies the text it covers and the Key ID semantics, and requires SHA-256 support. Under the ruling on choosing a cryptographic algorithm for a protocol, that makes the document about HMAC as well as SRv6. It also gives an HMAC-based delegation use case.
- add **IPv6** (primary): The document extends IPv6 with a new routing header type (Routing Type 4), a new header format and registrations in IPv6's own parameter registries. Quote (2. Segment Routing Header): "The Segment Routing Header (SRH) has a new Routing Type (4)."
- add **ICMP** (secondary): The document registers a new ICMPv6 Parameter Problem code (4) and defines ICMP error handling for SRH, which extends ICMP's own registry. Quote (8. IANA Considerations): "| 4    | SR Upper-layer Header Error |"

## RFC8756 (2020) Commercial National Security Algorithm (CNSA) Suite Profile of Certificate Management over CMS

PKI, CMS, cryptography → PKI, CMS, cryptography, ECDSA, RSA, HMAC

The document profiles CMC (a CMS-based PKI enrollment protocol) by fixing CNSA Suite algorithm choices (ECDSA P-384, RSA-3072/4096 with PSS parameters, SHA-384, HMAC-SHA384). Under the ruling that choosing algorithms for a protocol is about those algorithms, ECDSA, RSA and HMAC become about; X.509 and S/MIME are not.

- add **ECDSA** (secondary): The profile chooses ECDSA on P-384 for signatures and certification requests, which counts as algorithm choice. Quote (4.1. Tagged Certification Request): "signatureAlgorithm MUST be ecdsa-with-sha384 for P-384 certification requests"
- add **RSA** (secondary): It specifies RSA-3072/4096 key sizes and RSASSA-PSS parameters as algorithm choices. Quote (3. Requirements and Assumptions): "RSA signature key pairs used in CNSA Suite-compliant implementations are either RSA-3072 or RSA-4096."
- add **HMAC** (secondary): It mandates HMAC-SHA384 as the MAC for shared-secret controls, an algorithm choice. Quote (4. Client Requirements: Generating PKI Requests): "macAlgId MUST be HMAC-SHA384"

## RFC8772 (2020) The China Mobile, Huawei, and ZTE Broadband Network Gateway (BNG) Simple Control and User Plane Separation Protocol (S-CUSP)

network management, CGN, L2TP, PPPoE → network management, CGN

RFC 8772 specifies S-CUSP, a new BNG control/user plane separation protocol. It defines CGN address allocation messages and TLVs, so CGN stays about. L2TP and PPPoE only appear as access types whose flows and TLVs carry subscriber state, which is use, not about. The closest taxonomy fit for the protocol is network management.

- remove **L2TP** (uses): L2TP LAC/LNS access appears as call flows and subscriber/tunnel TLVs that carry state; L2TP itself is not changed or analysed. Second opinion: **agrees**. S-CUSP defines its own TLVs and call flows that carry L2TP LAC/LNS subscriber and tunnel state between CP and UP. It doesn't change, extend or analyse L2TP, which the standard L2TP negotiation already covers, so this only uses L2TP.
- remove **PPPoE** (uses): PPPoE access is a call flow in which PPPoE packets are relayed over the Si and session state is sent in S-CUSP; PPPoE itself is not extended or analysed. Second opinion: **agrees**. PPPoE discovery and PPP negotiation are relayed over the Si and the resulting session state is sent in S-CUSP's own PPP Subscriber TLV. PPPoE itself isn't extended, profiled or analysed, so this only uses it.

## RFC8790 (2020) FETCH and PATCH with Sensor Measurement Lists (SenML)

SenML, CoAP → SenML, media types

RFC 8790 extends SenML with Fetch and Patch Pack formats and new media types (selection and update semantics), so SenML is about. It defines how CoAP FETCH/PATCH/iPATCH are used with SenML, but it only uses CoAP's methods as designed and registers Content-Formats, so CoAP is uses. The media types it defines are a registered artifact of the document, so media types is about.

- remove **CoAP** (uses): It uses CoAP's existing FETCH/PATCH/iPATCH methods and error codes as designed, plus a Content-Format registration, without changing CoAP. Second opinion: **agrees**. The document defines SenML media types and their FETCH/(i)PATCH semantics. CoAP is the substrate: it uses RFC 8132's existing methods and error codes as designed, and registers Content-Format IDs that this use ordinarily requires. It doesn't change or extend CoAP, so SenML is the subject and CoAP is only used.
- add **media types** (secondary): The document's core deliverable is two new media types, with registrations and fragment identifier rules for them. Quote (1. Introduction): "This document defines two new media types, one using the JavaScript Object Notation (JSON) [RFC8259] and one using the Concise Binary Object Representation (CBOR)"

## RFC8794 (2020) Extensible Binary Meta Language

Matroska → IANA

RFC 8794 specifies EBML, a generic binary container meta-format, with its own element types, header, schema and IANA registries. Matroska is only the main user of the format (Introduction: "EBML is used by the multimedia container, Matroska"), and the document defines no Matroska semantics, so Matroska is mentions. Under the taxonomy no carried tag is about the document. The IANA registries it creates in its own section are secondary but real, so IANA is added as about. The strongest remaining tag is kept.

- remove **Matroska** (mentions): Matroska and WebM are named as users of EBML, but the document defines the generic EBML format and none of Matroska's own semantics. Second opinion: **keep**. The document names Matroska and WebM only as users of EBML. But EBML is the binary foundation Matroska is built on, defined by the same cellar WG as a container format "designed for audio/video storage". It also reserves the "matroska" and "webm" DocTypes. The taxonomy has no EBML tag, and the tagger chose this as the primary tag for that reason. A reader of the Matroska page would expect to find this RFC there, so I'm keeping it given the doubt.
- add **IANA** (secondary): The document creates two new IANA registries, EBML Element IDs and EBML DocTypes, with allocation policies per octet range, which is a substantial part of the document. Quote (17.1. EBML Element IDs Registry): "This document creates a new IANA registry called the "EBML Element IDs" registry."
- note: flag: removes Matroska, the tagger's primary tag

## RFC8796 (2020) RSVP-TE Summary Fast Reroute Extensions for Label Switched Path (LSP) Tunnels

RSVP-TE, IP fast reroute → RSVP-TE

RFC 8796 updates RFC 4090 facility-backup fast reroute for RSVP-TE, defining Extended ASSOCIATION objects and PLR/MP procedures, so it is about RSVP-TE itself. MPLS fast reroute of TE LSPs is not IP fast reroute (LFA/LDP), so that tag is a mismatch. The tag text lists "IP and LDP fast reroute", and this RFC covers neither.

- remove **IP fast reroute** (wrong-meaning): In the taxonomy this tag means IP and LDP fast reroute (loop-free alternates); this document covers RSVP-TE MPLS LSP facility backup, a different mechanism. Second opinion: **agrees**. The taxonomy tag covers IP and LDP fast reroute (loop-free alternates). RFC 8796 only extends RSVP-TE facility backup (RFC 4090) with Extended ASSOCIATION objects, so it is not about IP/LDP FRR. RSVP-TE already carries it.

## RFC8821 (2021) PCE-Based Traffic Engineering (TE) in Native IP Networks

PCE, BGP, traffic engineering → PCE, traffic engineering

The document defines the CCDR architecture, where a PCE controls routing and PCEP is extended (Section 6) to push peer, next-hop route and prefix data. That makes PCE and traffic engineering about. BGP is used in the ordinary way, with multiple sessions and loopback next hops, and the document does not change BGP, so it is uses.

- remove **BGP** (uses): It sets up multiple ordinary BGP sessions and advertises prefixes over them, without extending or analysing BGP itself. Second opinion: **agrees**. The document sets up ordinary BGP sessions via different loopbacks and advertises prefixes over them, with PCEP as the only extended protocol (Section 6). It says the BGP session 'is not different from that configured manually', so BGP is used as designed, not extended or analysed.

## RFC8850 (2021) Controlling Multiple Streams for Telepresence (CLUE) Protocol Data Channel

telepresence, SDP, WebRTC → telepresence, WebRTC

The document specifies the CLUE data channel: it profiles the WebRTC data channel for CLUE, fixing SCTP options (PPID 51, ordered, fully reliable, no multihoming) and the SDP m=line and dcmap values, and it registers the "clue" subprotocol. Under the amended test, SDP and SCTP are used as designed. WebRTC data channels are profiled and constrained, so they are about. DTLS and SIP are only used or mentioned.

- remove **SDP** (uses): It sets m= line and dcmap values for the CLUE channel as RFC 8841 and RFC 8864 define them, which is ordinary use of SDP and not a change to it. Second opinion: **agrees**. The document sets m= line values and dcmap attributes exactly as RFC 8841 and RFC 8864 define them, with no new SDP attribute, option or registry entry. That is ordinary use of SDP. It is not an analysis of SDP, and the only registration is the WebSocket subprotocol name "clue".

## RFC8857 (2021) The WebSocket Protocol as a Transport for the Binary Floor Control Protocol (BFCP)

BFCP, WebSocket, SDP → BFCP, WebSocket, SDP, transport mapping

The document defines the "bfcp" WebSocket subprotocol, a new transport binding for BFCP, so BFCP and WebSocket are about. Its SDP sections define new "proto" values and offer/answer rules, so SDP stays about. HTTP, TLS, TCP, cookies and HOBA are only used or mentioned; "transport mapping" is an ancestor-style topic that fits this document.

- add **transport mapping** (secondary): The document is a transport mapping, carrying BFCP over WebSocket, which is exactly this topic's definition. Quote (4. The WebSocket BFCP Subprotocol): "This document specifies the WebSocket BFCP subprotocol for carrying BFCP messages over a WebSocket connection."

## RFC8873 (2021) Message Session Relay Protocol (MSRP) over Data Channels

MSRP, WebRTC, SDP → MSRP

The document defines MSRP as a WebRTC data channel subprotocol, updates RFC 4975, and specifies the SDP offer/answer usage for it. MSRP is about; the data-channel and SDP parts are mostly uses of WebRTC data channels and SDP. SDP is used via dcmap/dcsa as RFC 8864 designed, but it does also register SDP attribute usage levels.

- remove **WebRTC** (uses): It maps MSRP onto a WebRTC data channel as a transport and substrate using RFC 8831 as designed, without changing WebRTC. Second opinion: **agrees**. The document carries MSRP over a WebRTC data channel as RFC 8831 designs it, defining only an MSRP subprotocol; this is substrate use, as with EPP over QUIC, and it does not change or analyse WebRTC.
- remove **SDP** (uses): It negotiates the channel with SDP offer/answer, dcmap and dcsa as RFC 8864 defines, and registers attribute usage levels the use ordinarily requires. Second opinion: **keep**. A large part of the document is SDP work: it defines how dcmap, dcsa and setup are used for MSRP data channels. It also changes the usage level of about 15 SDP attributes in the IANA att-field registry, which is more than ordinary use of SDP and amounts to extending SDP's own registry.

## RFC8882 (2020) DNS-Based Service Discovery (DNS-SD) Privacy and Security Requirements

DNS-SD, mDNS, privacy → DNS-SD, privacy

The document is a privacy and security threat analysis of DNS-SD with requirements for a privacy extension (Sections 3-4). DNS-SD and privacy are about. mDNS is the on-link transport and is analysed only as the setting for the threats, so it is uses. The document is not a survey.

- remove **mDNS** (uses): mDNS is the multicast transport DNS-SD runs over in the scenarios; the document does not analyse mDNS itself, and the privacy analysis concerns DNS-SD records. Second opinion: **keep**. The document is a threat analysis of DNS-SD over mDNS. It uses mDNS's multicast, on-link exposure to define its attacker model (Sections 2, 3.1, 3.2.5) and says what mDNS exposes. That is analysis of mDNS's behaviour in this setting, so mDNS readers would want it. The doubt resolves to keep.

## RFC8888 (2021) RTP Control Protocol (RTCP) Feedback for Congestion Control

RTCP, RTP congestion control, SDP, ECN → RTCP, RTP congestion control

RFC 8888 defines a new RTCP feedback packet (PT=205, FMT=11) for sender-based RTP congestion control, so RTCP and RTP congestion control are about. The "ccfb" SDP parameter is a registration the feedback format ordinarily needs, so SDP is uses. ECN is only carried as a field and the document says how it relates to RFC 6679, so ECN is uses and not an analysis.

- remove **SDP** (uses): It defines the 'ccfb' value for the existing rtcp-fb attribute, which is the registration this feedback format needs, and it extends SDP in no other way. Second opinion: **agrees**. Section 6 only registers the 'ccfb' value for the existing rtcp-fb attribute and defers offer/answer to RFC 4585. That is the ordinary registration the new feedback format needs, so SDP is used, not extended.
- remove **ECN** (uses): The packet carries ECN marks as a field and says to follow RFC 6679 for ECN use, so it uses ECN as designed and learns nothing new about it. Second opinion: **keep**. Section 7 ('Relationship to RFC 6679') sets out how ECN for RTP works with this feedback format. It replaces the RTCP ECN Feedback Packet and says which RFC 6679 procedures still apply. The packet also carries per-packet ECN marks and reports duplicate-packet CE handling. This changes how ECN is used with RTP, so a reader on the ECN page would want it. When in doubt, keep.

## RFC8921 (2020) Dynamic Service Negotiation: The Connectivity Provisioning Negotiation Protocol (CPNP)

QoS, network management → network management

RFC 8921 defines CPNP, a generic service-negotiation protocol with provisioning, order-management and state-machine behaviour; this is network operations/management automation. QoS is only a clause area in the CPP template carried by CPNP, so it is a mention. DTLS, NETCONF, YANG, VPN and COPS appear only as the default transport, downstream provisioning, use-case context and prior work.

- remove **QoS** (mentions): QoS guarantees are just one clause in the CPP template CPNP carries; the document does not address QoS architecture or signalling. Second opinion: **agrees**. CPNP is a generic negotiation protocol; QoS guarantees are only one clause of the CPP template it carries, and the document defines no QoS architecture or signalling. It only mentions DSNP's QoS focus as a contrast, so QoS is a mention.

## RFC8922 (2020) A Survey of the Interaction between Security Protocols and Transport Services

TAPS, TLS, IPsec, QUIC, tcpcrypt, SRTP → TAPS, security

The document is a survey of network security protocols and their transport and application interfaces, written to inform Transport Services (TAPS). Under the survey ruling, the individually surveyed protocols (TLS, IPsec, QUIC, tcpcrypt, SRTP, DTLS) are mentions; only TAPS and the overall security-protocol subject are about.

- remove **TLS** (mentions): TLS is one of many protocols listed in a survey, so it is a mention. Second opinion: **agrees**. The document is a survey of security protocols; under the ruling, subjects listed in a survey are mentions. TLS gets one subsection and rows in the interface lists, but the document as a whole is about TAPS.
- remove **IPsec** (mentions): IPsec is one entry in the survey catalogue. Second opinion: **agrees**. IPsec is one catalogue entry (3.4.1) in the survey. Under the survey ruling it is a mention.
- remove **QUIC** (mentions): QUIC is one entry in the survey catalogue. Second opinion: **agrees**. IETF QUIC and gQUIC are two of the surveyed protocols, each with a short subsection. Under the survey ruling they are mentions.
- remove **tcpcrypt** (mentions): tcpcrypt is one entry in the survey catalogue. Second opinion: **agrees**. tcpcrypt is one surveyed protocol with a short description. Under the survey ruling it is a mention.
- remove **SRTP** (mentions): SRTP is one entry in the survey catalogue. Second opinion: **agrees**. SRTP is one catalogue entry (3.2.1). Under the survey ruling it is a mention.
- add **security** (secondary): The document as a whole surveys network security protocols and their interfaces, so security is its overall subject. Quote (Abstract): "a survey of commonly used or notable network security protocols"

## RFC8949 (2020) Concise Binary Object Representation (CBOR)

CBOR, JSON → CBOR

RFC 8949 is the CBOR specification itself, so CBOR is about. JSON is the data model it derives from and Section 6 covers conversion, but the document specifies CBOR, not JSON; CBOR uses JSON's model and does not analyse it, so JSON is uses. Rejected tags are mentioned or used only in registrations and comparisons.

- remove **JSON** (uses): CBOR builds its data model on JSON and gives non-normative conversion advice, which uses JSON as designed rather than changing or analysing it. Second opinion: **agrees**. RFC 8949 specifies CBOR's own format; JSON is the origin of its data model, and Section 6 is non-normative conversion advice using JSON as designed. It doesn't change, extend or analyse JSON, so JSON is uses.
- note: uses_also: IANA is a topic, not a technology

## RFC8957 (2021) Synonymous Flow Label Framework

MPLS, performance measurement → MPLS, ECMP

The document defines Synonymous Flow Labels, a new MPLS label-stack technique, so MPLS stays about. Performance measurement is only the motivating action an SFL triggers. The document specifies the identification mechanism, not measurement methods, so it is uses. The ECMP section (Section 5) is a short analysis of how adding an SFL can change the path, which is something new about ECMP, so ECMP is about.

- remove **performance measurement** (uses): Packet counting for loss measurement is the example action the SFL triggers; the document defines flow identification, not a measurement method. Second opinion: **agrees**. The SFL framework defines flow identification labels in the MPLS stack. Packet counting for loss measurement is only the example action, and the document defines no measurement method or metric. A reader on the performance measurement page would not find measurement content here.
- add **ECMP** (secondary): Section 5 analyses how introducing an SFL can move a flow onto a different ECMP path and invalidate measurements, and gives mitigations. Quote (5. Equal-Cost Multipath Considerations): "The introduction of an SFL to an existing flow may cause that flow to take a different path through the network under conditions of Equal- Cost Multipath"

## RFC8967 (2021) MAC Authentication for the Babel Routing Protocol

Babel, routing security, HMAC → Babel, routing security, HMAC, BLAKE2

The document specifies a MAC authentication extension to Babel with replay protection, and in Section 4.1 it chooses the MAC algorithms (mandatory HMAC-SHA256, SHOULD keyed BLAKE2s). Under the algorithm-choice ruling, BLAKE2 becomes about. UDP is only used, and DTLS, password hashing and authentication are only mentioned.

- add **BLAKE2** (secondary): The document chooses keyed BLAKE2s as a SHOULD-implement MAC algorithm for the protocol, so under the algorithm-choice ruling it is about. Quote (4.1. MAC Computation): "SHOULD implement keyed BLAKE2s [RFC7693] with 128-bit (16-octet) digests"

## RFC9022 (2021) Domain Name Registration Data (DNRD) Objects Mapping

domain registration, CSV, XML → domain registration, CSV

RFC 9022 defines the object mappings (XML and CSV) for domain registry data escrow deposits, building on the EPP object mappings. Domain registration is the subject. CSV is defined as a whole model with its own file/field rules, so it is about. XML is used to define the schemas, which is use, not a subject. The EPP-related and other rejected tags are data fields or context.

- remove **XML** (uses): XML and XML Schema are used as the notation for defining the objects, as designed, not analysed or extended. Second opinion: **agrees**. XML and XML Schema are used as the notation for defining the escrow objects (schemas, namespaces, IANA XML registry entries). The document does not extend or change XML itself, so XML is uses.
- note: uses_also: ASN.1: possible quote error

## RFC9025 (2021) Deterministic Networking (DetNet) Data Plane: MPLS over UDP/IP

DetNet, MPLS, UDP → DetNet, MPLS

The document specifies the DetNet MPLS data plane over UDP/IP, mapping RFC 8964's encapsulation onto the DetNet IP data plane. DetNet is about. MPLS-in-UDP (RFC 7510) is used as designed, so UDP is uses. MPLS is the DetNet MPLS encapsulation being carried, which the document defines for this setting, so it stays about.

- remove **UDP** (uses): It uses UDP as a transport for MPLS as RFC 7510 designed, setting source ports and checksum per that RFC, without changing UDP. Second opinion: **agrees**. The document carries DetNet MPLS over UDP exactly as RFC 7510 designed, using the UDP source port for flow identification and provisioning the checksum. It adds nothing to UDP itself and offers no analysis of it, so this is mapping onto a substrate (uses).

## RFC9026 (2021) Multicast VPN Fast Upstream Failover

MVPN, BFD → MVPN, BGP

The document extends MVPN procedures (UMH selection, Standby PE community, hot root standby), so MVPN is about. It defines a new BGP attribute and community and registers BGP registries, which changes BGP itself, so BGP is about. BFD is carried: it defines the BFD Discriminator attribute, the BFD Mode registry and the P2MP BFD session procedures, a real use of RFC 8562 for P-tunnel monitoring. This is used as designed, so BFD is uses.

- remove **BFD** (uses): It runs multipoint BFD (RFC 8562) as designed to monitor P-tunnels and defines no changes to BFD itself, only a BGP attribute carrying the discriminator. Second opinion: **keep**. The document does more than use BFD as designed. Section 3.1.6 defines how P2MP BFD sessions are bootstrapped from a BGP BFD Discriminator attribute, with MultipointHead/Tail setup, a fixed inner loopback destination address, and demultiplexing rules. Section 3.1.7 gives bfd.LocalDiag Concatenated Path Down a new meaning for PE-CE link failure. A reader browsing BFD would expect to find it.
- add **BGP** (secondary): It defines a new optional transitive BGP path attribute (BFD Discriminator, code 38), a new well-known Standby PE community and new subregistries in BGP's own registries, which extends BGP. Quote (7.2. BFD Discriminator): "This document defines a new BGP optional transitive attribute called "BFD Discriminator"."
- note: uses_also: IANA is a topic, not a technology

## RFC9030 (2021) An Architecture for IPv6 over the Time-Slotted Channel Hopping Mode of IEEE 802.15.4 (6TiSCH)

6TiSCH, RPL, DetNet, 6LoWPAN → 6TiSCH, DetNet

RFC 9030 is the 6TiSCH architecture itself, so 6TiSCH is about. RPL, 6LoWPAN and DetNet are components it builds on or instantiates, not subjects it changes. It reaffirms how they are used and adds a few architectural choices, such as the TSGI instance and Tracks. This is an architecture/applicability framework for the stack, which makes the 6TiSCH tag the subject.

- remove **RPL** (uses): RPL is used as the routing protocol of the stack, with a dedicated time-sync instance, but is not changed or specified here. Second opinion: **keep**. As an architecture for the stack, the document does more than use RPL as designed. It defines a dedicated Time Synchronization Global Instance (TSGI) with Join Priority tied to DAGRank, generalizes RPLInstanceID to identify Tracks, and describes how 6top and RPL objective functions interact (Sections 4.1, 4.3.3, 4.3.4, 4.7.1).
- remove **6LoWPAN** (uses): 6LoWPAN HC, ND and fragment forwarding are used as the adaptation layer, specified in other RFCs. Second opinion: **keep**. Section 4.1 ("6LoWPAN (and RPL)") is a dedicated architecture component covering 6LoWPAN ND registration, the 6LBR/RPL Root co-location and proxy registration to the 6BBR. Section 4.6.3 covers fragment forwarding, and the document also covers how 6LoWPAN compression interacts with Track tunnelling. The document is the stack's architecture, so a reader browsing 6LoWPAN would expect it; given the doubt, keep.

## RFC9031 (2021) Constrained Join Protocol (CoJP) for 6TiSCH

6TiSCH, OSCORE, CoAP → 6TiSCH

RFC 9031 defines CoJP, the 6TiSCH secure join protocol, so 6TiSCH is about. CoAP and OSCORE are building blocks it runs on, with the OSCORE context derived "per Section 3 of [RFC8613]", so both are uses. The CoAP proxy statelessness section and recommended settings are ordinary use. The rejected tags stay rejected.

- remove **OSCORE** (uses): It derives and uses an OSCORE context as RFC 8613 specifies, with default algorithms and no new OSCORE behaviour, so this is ordinary use as a secure channel. Second opinion: **keep**. Section 7.3 profiles OSCORE for CoJP. It fixes the context derivation (Master Secret = PSK, ID Context = pledge identifier, fixed Sender/Recipient IDs). It mandates the algorithms, requires persistent replay-window and sequence-number storage, requires silent dropping of OSCORE errors, and recommends the Appendix B.2 context renegotiation for recovery. Profiling and constraining OSCORE is about it, not ordinary use.
- remove **CoAP** (uses): CoJP messages are mapped onto CoAP requests and responses, with a forward proxy and recommended settings, which is use of CoAP as a transport. Second opinion: **keep**. The document profiles CoAP rather than just mapping messages onto it. Section 7.1 defines a stateless forward proxy that carries state in extended tokens and forwards only NON messages. Section 7.2 sets recommended CoAP parameter values (ACK_TIMEOUT, MAX_RETRANSMIT, PROBING_RATE, etc.), and the join rate parameter drives PROBING_RATE. That constrains and specifies CoAP behaviour in this setting.

## RFC9050 (2021) Path Computation Element Communication Protocol (PCEP) Procedures and Extensions for Using the PCE as a Central Controller (PCECC) of LSPs

PCE, MPLS, SDN → PCE, MPLS

RFC 9050 extends PCEP (new PST, capability sub-TLV, CCI object) for PCECC, so PCE is about. It provisions static MPLS LSPs via label download, so MPLS is kept as about. SDN is only the framing; the document uses PCEP as a southbound interface without analysing SDN itself, so SDN is mentions.

- remove **SDN** (mentions): SDN is background context for the PCECC concept; the document specifies PCEP extensions and does not define or analyse SDN. Second opinion: **agrees**. The document specifies PCEP extensions (PCECC capability, CCI object, PST=2) and does not define, extend or analyse SDN. SDN is framing taken from RFC 7399 and RFC 8283, so the document only mentions it.

## RFC9053 (2022) CBOR Object Signing and Encryption (COSE): Initial Algorithms

COSE, ECDSA, EdDSA, HMAC, AES, ChaCha20, key management, CBOR → COSE, ECDSA, EdDSA, HMAC, AES, ChaCha20, key management, Curve25519

RFC 9053 defines the initial COSE algorithm identifiers, key types and capabilities. Under the ruling, choosing algorithms (ECDSA, EdDSA, HMAC, AES modes, ChaCha20/Poly1305, key wrap, ECDH with X25519/X448) makes those algorithms about. CBOR is only the encoding COSE builds on, so it is uses; the rejected CoAP, IANA, hash-based signatures and JOSE are mentions.

- remove **CBOR** (uses): COSE builds on CBOR as a component and encodes its structures in it; the short encoding-restriction section does not make the document about CBOR itself. Second opinion: **agrees**. The document defines COSE algorithms and key parameters encoded in CBOR. The short CBOR encoding-restrictions section (Section 9) only constrains how COSE_KDF_Context is encoded. It is a use of CBOR as a component, not a change to CBOR itself.
- add **Curve25519** (secondary): The document chooses X25519/X448 (and Ed25519/Ed448) as curves for ECDH and EdDSA and defines their COSE key parameters, an algorithm choice that counts as a subject. Quote (6.3.1. Direct ECDH): "This document defines these algorithms to be used with the curves P-256, P-384, P-521, X25519, and X448."

## RFC9065 (2021) Considerations around Transport Header Confidentiality, Network Operations, and the Evolution of Internet Transport Protocols

transport, performance measurement, privacy, OAM → transport, performance measurement, privacy

RFC 9065 is an informational discussion of transport header encryption and its effect on network operations and measurement, so transport, performance measurement and privacy are about. OAM gets only a short section (Section 6) on IOAM and PDM as a way to expose information, and the document only describes how those are used, so it is a mention. The listed topics and protocols (QUIC, TLS, congestion control, header compression) are examples within a survey of operator practice.

- remove **OAM** (mentions): OAM is covered in a short section describing IOAM and PDM as options, not analysed as a subject; it is a survey-style mention. Second opinion: **keep**. Section 6 (with 6.1 and 6.2) is a dedicated analysis of OAM as a way to expose measurement data under encrypted transport headers. It notes limits such as incomplete measurement coverage and correlation difficulties, so something is learnt about OAM. The document is not a survey or catalogue, so OAM is not just a mention.

## RFC9075 (2021) Report from the IAB COVID-19 Network Impacts Workshop 2020

workshop reports, performance measurement, operational security → workshop reports, performance measurement

RFC 9075 is a report of an IAB workshop, so under the survey/workshop-report ruling only the workshop's own subject is about; workshop reports is kept. Performance measurement is the workshop's own subject, so it is also kept. Operational security is one section among several (3.2.4) and is a reported subject, so it is a mention.

- remove **operational security** (mentions): Security is one reported section (3.2.4) of a workshop report; under the ruling such listed subjects are mentions. Second opinion: **agrees**. This is a workshop report on COVID-19 network impacts; security is one subsection (3.2.4) among many, so under the ruling on workshop reports it is only a listed subject, a mention. The report does not specify or analyse operational security practices as the document's own subject.

## RFC9079 (2021) Source-Specific Routing in the Babel Routing Protocol

Babel, multihoming → Babel

The document extends Babel with a Source Prefix sub-TLV and the data-structure and compatibility changes that go with it, so Babel is about. Multihoming is only the main motivating application (Section 1.1). It explains how source-specific routing serves multihoming but doesn't change or analyse multihoming itself, so it is a mention. The rejected tags stay rejected.

- remove **multihoming** (mentions): Multihoming is the motivating application described in Section 1.1, but the document specifies a routing extension and does not change or analyse multihoming. Second opinion: **agrees**. The document extends Babel with a Source Prefix sub-TLV. Section 1.1 gives multihoming as the motivating application, and so do Sections 1.2 for tunnels and anycast. It says nothing new about multihoming itself, so multihoming is a mention.

## RFC9086 (2021) Border Gateway Protocol - Link State (BGP-LS) Extensions for Segment Routing BGP Egress Peer Engineering

segment routing, BGP, SR-MPLS → segment routing, BGP

The document extends BGP-LS (new Protocol-ID, node descriptor TLVs, attribute TLVs) to advertise SR BGP Peering Segments for EPE, so it is about segment routing and extends BGP-LS (BGP's own extension). SR-MPLS is only the data plane whose label encoding the SIDs use, with SRv6 left to another document, so it is uses.

- remove **SR-MPLS** (uses): SIDs are simply encoded as MPLS labels or SRGB indices for the SR-MPLS data plane, without changing or analysing SR-MPLS itself. Second opinion: **keep**. The document is explicitly scoped to the SR-MPLS data plane (SRv6 is left to another draft). It defines how SR-MPLS peering SIDs (labels, SRGB indices, V/L flags) are advertised. That is SR-specific, so an SR-MPLS reader would expect to find it. When in doubt, keep.

## RFC9103 (2021) DNS Zone Transfer over TLS

DNS, DoT → DNS, DNS privacy

The RFC specifies XFR over TLS and updates RFC 1995, 5936 and 7766, so it is about DNS zone transfer. It uses DoT's port, ALPN and RFC 8310 profiles as designed, so DoT is uses. It also compares XoT with authoritative DoT (section 7.7), but that is a comparison, not an analysis of DoT. TLS is only the substrate (TLS 1.3, ALPN, mutual TLS).

- remove **DoT** (uses): XoT reuses DoT's port 853, the "dot" ALPN and the RFC 8310 profiles as designed, and does not change or analyse DoT. Second opinion: **keep**. XoT is zone transfer carried over TLS using DoT's port 853, "dot" ALPN and RFC 8310 profiles, but it goes further: Section 7.7 compares XoT with authoritative DoT, and it discusses opportunistic, Strict and Mutual TLS profiles for DoT. It also defines how DoT-style connections are handled by servers (Appendix A). A reader on the DoT page would expect this DNS-privacy transport document, and when in doubt the tag stays.
- add **DNS privacy** (primary): The document's purpose is encrypting zone transfers to stop eavesdropping, which is encrypted, privacy-preserving DNS transport. It is not implied now that DoT is no longer carried. Quote (Abstract): "This document specifies the use of TLS, rather than cleartext, to prevent zone content collection via passive monitoring of zone transfers: XFR over TLS (XoT)."
- note: uses_also: ASN.1: possible quote error

## RFC9164 (2021) Concise Binary Object Representation (CBOR) Tags for IPv4 and IPv6 Addresses and Prefixes

CBOR, CDDL, addressing → CBOR

The document defines CBOR tags 52 and 54 for IP addresses and prefixes, so it is about CBOR. It does not change IPv4/IPv6 or CIDR; those are the data encoded. Its IANA section is a routine tag allocation, and the CDDL section only gives types for the tags.

- remove **CDDL** (uses): Section 5 only expresses the tag types in CDDL as designed; it does not specify or extend CDDL. Second opinion: **agrees**. Section 5 only expresses the tag types in CDDL as an ordinary use of the notation; nothing extends or specifies CDDL itself.
- remove **addressing** (mentions): IP addresses and prefixes are the data being encoded; the document does not deal with address architecture or allocation. Second opinion: **agrees**. The document is a CBOR encoding of IP addresses and prefixes; it does not change address architecture or allocation, so addressing is only the data being encoded.

## RFC9173 (2022) Default Security Contexts for Bundle Protocol Security (BPSec)

DTN, HMAC, AES → DTN, HMAC, AES, SHA

The RFC defines default BPSec security contexts for Bundle Protocol in DTN, choosing HMAC with SHA-2 and AES-GCM and specifying their parameters, so under the algorithm-choice ruling the chosen algorithms (HMAC, AES, and the SHA-2 variants) are about. CBOR, CDDL and the IANA registrations are ordinary use; COSE and key management are only referenced or put out of scope.

- add **SHA** (secondary): The document chooses the SHA-2 variants (256/384/512) for the integrity context and has a SHA Variant parameter, which counts under the algorithm-choice ruling. Quote (3.3. Parameters): "BIB-HMAC-SHA2 can be parameterized to select SHA-2 variants, communicate key information, and define the scope of the IPPT."

## RFC9176 (2022) Constrained RESTful Environments (CoRE) Resource Directory

CoAP, web linking, service discovery, neighbor discovery → web linking, service discovery, neighbor discovery

RFC 9176 specifies the CoRE Resource Directory: its registration, lookup and discovery interfaces, new target attributes, the RDAO ND option and security policies. CoAP is the transport the examples use, so it is uses; the RD itself is service discovery of web links, and the RDAO is a new ND option (§4.1.1, §9.2), which is about neighbor discovery.

- remove **CoAP** (uses): The RD interfaces run over CoAP as designed, with CoAP examples and registrations such as service names; the document does not change or extend CoAP itself. Second opinion: **agrees**. RFC 9176 defines RD web interfaces. CoAP is the example transport, and the text says the same interfaces apply equally to HTTP. Its CoAP service names and ports are ordinary registrations for using CoAP. It doesn't change or extend CoAP, so CoAP is only used.
- note: flag: removes CoAP, the tagger's primary tag

## RFC9180 (2022) Hybrid Public Key Encryption

key management, elliptic curve → key management, elliptic curve, Curve25519

HPKE defines a hybrid KEM/KDF/AEAD construction, its key schedule and secret export, and instantiates DHKEM over NIST curves and X25519/X448 with curve-specific serialization, clamping, DeriveKeyPair and validation rules, so Curve25519 is added as about. AES, ChaCha20 and HKDF/HMAC appear only as listed algorithm identifiers/components, and TLS and MLS are only cited applications.

- add **Curve25519** (secondary): The document specifies how X25519/X448 are used in DHKEM: serialization, clamping, DeriveKeyPair and validation, which constrains these curves' use. Quote (7.1.1. SerializePublicKey and DeserializePublicKey): "For X25519 and X448, the SerializePublicKey() and DeserializePublicKey() functions are the identity function"

## RFC9185 (2022) DTLS Tunnel between a Media Distributor and Key Distributor to Facilitate Key Exchange

SRTP, key management → key management

The document defines a TLS tunnel protocol that carries DTLS-SRTP handshakes between a Media Distributor and a Key Distributor and delivers HBH SRTP keys. Key management is the subject. SRTP is only the thing being keyed (it defines the MediaKeys message and no SRTP behaviour), and the SRTP protection profiles are defined elsewhere, so it is uses. DTLS and TLS are used as designed.

- remove **SRTP** (uses): It supplies keys and profiles for SRTP as RFC 5764 and RFC 8723 define them, and changes nothing in SRTP itself. Second opinion: **keep**. The protocol exists to deliver SRTP keying material: its MediaKeys message carries SRTP master keys, salts, MKI and protection profiles, and its SupportedProfiles message lists the Media Distributor's SRTP profiles. A reader browsing SRTP key establishment would expect it. It is also the tagger's primary tag. It is the SRTP key-delivery mechanism for PERC, not just a use of SRTP.
- note: flag: removes SRTP, the tagger's primary tag

## RFC9210 (2022) DNS Transport over TCP - Operational Requirements

DNS, TCP, DoT → DNS, TCP

RFC 9210 is a BCP on operational requirements for DNS over TCP. It updates RFC 1123 and 1536 and gives guidance on connection management and filtering risks. DNS and TCP stay about. DoT is only covered by a statement that the document applies equally to it, plus a short section on its extra burdens, so it is mentions. Appendix A is a catalogue of related RFCs, so what it lists is only mentioned.

- remove **DoT** (mentions): DoT gets one short section and a note that the document applies equally to it. The document neither specifies nor analyses DoT, and RFC 7858 does that. Second opinion: **agrees**. The document's subject is DNS over TCP operations. DoT gets one short section (4.4) that says the document applies equally to it and notes extra TLS burdens. It doesn't specify or analyse DoT (RFC 7858 does that), so DoT is only mentioned.

## RFC9231 (2022) Additional XML Security Uniform Resource Identifiers (URIs)

XML signatures, XMSS, ChaCha20, EdDSA → XML signatures

The document is a catalogue and registry update of URIs identifying algorithms and key types for XML Signature and Encryption. Only XML signatures is about the document as a whole. The listed algorithms (XMSS, ChaCha20, EdDSA, ECDSA, HMAC, RSA) are mentions under the catalogue ruling, because the document says that listing a URI "does not imply endorsement of the algorithm".

- remove **XMSS** (mentions): XMSS parameter sets are listed as URIs in a catalogue of many algorithms, with no algorithm choice made for a protocol. Second opinion: **keep**. Section 2.2.6 adds XMSS and XMSSMT to XML Signature, defining URIs for dozens of parameter sets and explaining the hash, tree height and layers. That is an algorithm choice for the XML security technology (ruling 1), so it is more than a passing catalogue entry.
- remove **ChaCha20** (mentions): ChaCha20 and ChaCha20+Poly1305 are catalogue entries; the document explicitly gives no endorsement. Second opinion: **keep**. Sections 2.6.7 and 2.6.8 add ChaCha20 and ChaCha20+Poly1305 to XML Encryption. They define the XML syntax (Nonce, Counter, AAD elements and the CipherData layout), so they say how the algorithm is used there. That is an algorithm choice, and the no-endorsement disclaimer doesn't change it.
- remove **EdDSA** (mentions): Ed25519 and Ed448 are listed as URIs in the catalogue; the document does not specify or choose EdDSA. Second opinion: **keep**. Section 2.3.12 adds the Ed25519 and Ed448 variants as new XML signature methods, with key and signature sizes and security levels. It is an algorithm choice for XML Signature (ruling 1), so the tag fits. When in doubt, keep.

## RFC9246 (2022) URI Signing for Content Delivery Network Interconnection (CDNI)

CDN, JWT, URI → CDN, JWT

The document specifies URI Signing for CDNI as a JWT profile, with new claims, CDNI metadata, FCI and logging extensions, and registrations. CDN and JWT are about (it defines new JWT claims and registers them). URI is only used: the token rides in ordinary URIs. DNS, JOSE and NTP are used or mentioned.

- remove **URI** (uses): It embeds a signed token in ordinary URIs as path- or form-style parameters; it does not change URI itself. Second opinion: **agrees**. The document embeds a signed JWT as a path- or form-style parameter in ordinary URIs, which uses URIs as designed. It does not change URI syntax or semantics, so URI is uses; the focus is CDNI access authorization and the JWT profile.

## RFC9277 (2022) On Stable Storage for Items in Concise Binary Object Representation (CBOR)

CBOR, media types → CBOR

The document defines CBOR file envelopes (tags 55799/55800/55801 and the CoAP Content-Format tag range), so CBOR is about. Media types are only the thing being identified by magic number and the CoAP Content-Format mapping; the document does not specify media type registration rules, so that tag is mentions. CoAP, SenML, CDDL, IANA and ASN.1 are used or cited only in passing.

- remove **media types** (mentions): Media types are cited as motivation (the registration template asks for a magic number) and as examples, but the document does not define media type registration rules or register media types. Second opinion: **agrees**. The document is about CBOR magic-number envelopes and tags. Media types and CoAP Content-Formats are only the motivation and examples, and it neither defines media type registration rules nor registers media types. Its IANA actions are in the CBOR tags registry.

## RFC9296 (2022) ifStackTable for the Point-to-Point (P2P) Interface over a LAN Type: Definition and Examples

YANG, MIB → MIB

The document advises how the ifStackTable (IF-MIB) should represent the p2pOverLan ifType 303, giving examples in the RFC 8343 YANG interface model. MIB is about; YANG examples only use the existing interface model, so YANG is uses. Ethernet, LAG, IS-IS and others are only example names.

- remove **YANG** (uses): The XML examples merely instantiate RFC 8343's interface model and iana-if-type; no YANG model is defined or extended. Second opinion: **agrees**. The document defines no YANG module or extension. Its XML examples only instantiate RFC 8343's interface model and the iana-if-type module, and the document is about the ifStackTable representation of ifType 303. That makes YANG a use, and the MIB tag stays.
- note: flag: removes YANG, the tagger's primary tag

## RFC9307 (2022) Report from the IAB Workshop on Analyzing IETF Data (AID) 2021

workshop reports, sustainability, IETF process → workshop reports, IETF process

RFC 9307 is an IAB workshop report on analysing IETF data, so workshop reports is about. Under the ruling that subjects in a workshop report are mentions, sustainability (one discussion section) is mentions. IETF process is the workshop's own subject, since it analyses how the IETF works, so it stays about.

- remove **sustainability** (mentions): Sustainability is one of several discussion topics in the workshop report, so it is a mention under the ruling on workshop reports. Second opinion: **agrees**. Under the workshop-report ruling, subjects covered within the report are mentions; sustainability is one of five discussion topics (Section 2.5 and two position papers), while the workshop's own subject is analysing IETF data.

## RFC9310 (2023) X.509 Certificate Extension for 5G Network Function Types

X.509, cellular → X.509

RFC 9310 defines a new X.509 v3 certificate extension (id-pe-nftype), its OID and ASN.1 module, so it is about X.509 and PKI is only an ancestor. 5G is the use context: the document specifies no cellular protocol behaviour and only carries 3GPP NF type strings, so cellular is a mention. ASN.1 is used to express the syntax.

- remove **cellular** (mentions): 5G network functions are the context and NF type strings are listed, but the document does not address cellular networking itself. Second opinion: **agrees**. The document defines an X.509 extension; 5G NF types are only the content and context (a list of strings from 3GPP). It doesn't address IP over 3GPP systems or cellular interworking, so a reader on the cellular page wouldn't expect it.

## RFC9317 (2022) Operational Considerations for Streaming Media

streaming, congestion control, QUIC → streaming, congestion control, QUIC, TCP

The document is an operational overview of streaming media delivery. Its sections on ABR and congestion-controller interaction (3.2, 5.5, 6) and on QUIC (6.3, 7.1) are real analyses. Sections 5.5.1, 5.5.2 and 6.1 do the same for TCP, so TCP is added as about. HTTP is only the carrier, and RTP, WebRTC, CDN and HTTP caching are mentioned or scoped out.

- add **TCP** (secondary): Sections 5.5 and 6.1 analyse how TCP slow-start restart and in-order delivery behave under ABR, which is new learning about TCP in this setting. Quote (5.5.1 Idle Time between Segments): "TCP slow-start, when restarting after idle, requires multiple RTTs to re-establish a throughput at the network's available capacity."

## RFC9321 (2022) Signature Validation Token

JWT, JOSE, XML signatures, LTANS, CMS → JWT, JOSE, XML signatures, LTANS

RFC 9321 defines the SVT as a JWT-based token and gives profiles for XML, PDF and JWS signatures, to support long-term validation of signatures. JWT, XML signatures and LTANS are about; JOSE is only used (the new "svt" header parameter is a JWS profile registration), and CMS is used as the container for PDF timestamps.

- remove **CMS** (uses): CMS signatures and RFC 3161 timestamp tokens merely serve as the carrier of the SVT extension in the PDF profile; CMS itself is not extended. Second opinion: **keep**. The document defines a new extension (OID 1.2.752.201.5.2) in RFC 3161 timestamp tokens, which are CMS signed data, and its PDF profile references CMS signature structures (SignedAttributes, SignerInfo, EncapsulatedContentInfo). The abstract says SVT supports CMS signatures. It is complementary to CAdES, and it extends a CMS-based structure rather than merely using CMS.

## RFC9337 (2022) Generating Password-Based Keys Using the GOST Algorithms

GOST, PBKDF2 → GOST, PBKDF2, HMAC

The document specifies PBKDF2, PBES2 and PBMAC1 with the GOST algorithms (HMAC_GOSTR3411 as PRF, Kuznyechik/Magma in CTR_ACPKM). Under the algorithm-choice ruling, choosing HMAC with GOST R 34.11-2012 as the PRF is about HMAC, so the rejected HMAC tag is added. ASN.1 is only used to express identifiers, so it is uses. password hashing is implied by PBKDF2.

- add **HMAC** (secondary): Choosing HMAC over GOST R 34.11-2012 as the PRF and for PBMAC1 is an algorithm choice that counts as about HMAC. Quote (4. Algorithm for Generating a Key from a Password): "using the HMAC_GOSTR3411 function as the PRF"

## RFC9362 (2023) Distributed Denial-of-Service Open Threat Signaling (DOTS) Signal Channel Configuration Attributes for Robust Block Transmission

DOTS, CoAP, YANG → DOTS, YANG

The document extends the DOTS signal channel with new negotiable attributes and a YANG module augmenting RFC 9132's module, so DOTS and YANG stay. It configures CoAP's Q-Block parameters but only uses CoAP, and the CBOR key mappings are ordinary use of CBOR. The congestion-control parameters are made configurable, not specified.

- remove **CoAP** (uses): It configures Q-Block parameters defined in RFC 9177 for DOTS, which uses CoAP as designed, and does not change CoAP or its options. Second opinion: **agrees**. The document defines DOTS signal channel attributes and a YANG module that echo parameters already defined in RFC 9177. It adds no CoAP options or code points and does not change CoAP. It only configures how DOTS uses CoAP's Q-Block options, so CoAP is used, not the subject.

## RFC9381 (2023) Verifiable Random Functions (VRFs)

cryptography, RSA, elliptic curve → cryptography, RSA, elliptic curve, SHA

The document specifies VRFs (RSA-FDH-VRF and ECVRF) with ciphersuites that choose RSA, P-256/edwards25519 and SHA-256/384/512, so under ruling 1 these algorithm choices are subjects. EdDSA and ECDSA are only borrowed for encodings and nonce generation, and DNSSEC appears only in references.

- add **SHA** (secondary): The ciphersuites explicitly choose SHA-256, SHA-384 and SHA-512 (for example RSA-FDH-VRF-SHA256), and ruling 1 makes that algorithm choice a subject. Quote (4.4. RSA-FDH-VRF Ciphersuites): "The hash function Hash is SHA-256 as specified in [RFC6234], with hLen = 32."

## RFC9393 (2023) Concise Software Identification Tags

CBOR, CDDL, COSE, URI → CBOR, CDDL

RFC 9393 defines CoSWID, a new CBOR data format specified in CDDL, so CBOR and CDDL are about (CDDL sockets and the full CDDL spec are core). It signs tags with COSE and registers the swid/swidpath schemes, but that is ordinary use of COSE and URIs, so those are uses. The media type and CoAP Content-Format registrations are use-related registrations.

- remove **COSE** (uses): Section 7 simply wraps CoSWID in COSE_Sign1/COSE_Sign as COSE was designed, restricting header parameters; it builds on COSE as a component. Second opinion: **agrees**. Section 7 only wraps CoSWID in COSE_Sign1/COSE_Sign with a restrictive header subset and optional countersignature; this is ordinary use of COSE as a component, with no new COSE algorithm, header parameter or registry entry.
- remove **URI** (uses): Registers swid and swidpath schemes for local use within CoSWID; this is the registration its own use of URIs requires, not a change to URI itself. Second opinion: **keep**. The document defines and registers the new 'swid' and 'swidpath' URI schemes (Sections 5 and 6.6), specifying their syntax and semantics. That is a new scheme in the URI registry, which readers browsing URI schemes would expect to find.
- note: uses_also: IANA is a topic, not a technology

## RFC9434 (2023) Drone Remote Identification Protocol (DRIP) Architecture

DRIP, HIP, DNS → DRIP, HIP, DNS, EdDSA

The document is the DRIP architecture. It defines HHIT-based identifiers, DRIP registries, trust and contact, so DRIP is about. HIP is about: HHITs are an extension of HIP's HITs, and section 3 frames them as self-asserting IPv6 identifiers. DNS is about: section 4.1.2 requires DRIP identifiers to be registered as domain names and specifies HIP RRs and PTRs, which defines how the public registry is built on DNS. The rejected tags (RDAP, EPP, DNSSEC, IPv6, EdDSA, privacy) are only mentioned or used. EdDSA is about, because choosing Ed25519 as the mandatory-to-implement signing algorithm is an algorithm choice and Jay's ruling counts that as a subject.

- add **EdDSA** (secondary): Choosing Ed25519 as the HHIT mandatory-to-implement signing algorithm is an algorithm choice, which Jay's ruling counts as about; it is a minor part of the document. Quote (3.3. HHIT as a Trustworthy DRIP Entity Identifier): "Ed25519 [RFC8032] is used as the HHIT mandatory-to-implement signing algorithm"

## RFC9456 (2023) Updates to the TLS Transport Model for SNMP

SNMP, MIB, TLS → SNMP, MIB

The RFC updates RFC 6353's SNMP TLS Transport Model and its SNMP-TLS-TM-MIB, so SNMP and MIB are about. It also sets TLS 1.3 rules for SNMP: it forbids 0-RTT, requires 1.2 or later, and addresses cipher-suite security levels. That constrains TLS use rather than changing TLS, so TLS is uses. The SHA tag is a registry of hash algorithm identifiers, and the document does not choose an algorithm, so it stays rejected.

- remove **TLS** (uses): SNMP is carried over TLS/DTLS 1.3 as TLS was designed to be used; the 0-RTT ban and the version and cipher-suite requirements constrain SNMP's use of TLS, and TLS itself is not changed. Second opinion: **keep**. The document updates the TLS Transport Model for TLS/DTLS 1.3 and sets rules for how it behaves there: it bans 0-RTT, forbids pre-1.2 versions, and sets cipher-suite and security-level rules. It also creates the SNMP-TLSTM HashAlgorithms registry spun off from the TLS HashAlgorithm registry. That is more than plain use of TLS, and a reader on the TLS page would be glad to find this profile of TLS 1.3 for SNMP, so the tag stays.

## RFC9477 (2023) Complaint Feedback Loop Address Header

ARF, DKIM, message format → ARF, message format

The document defines two new email header fields for complaint feedback loop addressing, extending RFC 6449 and specifying ARF/XARF feedback messages. DKIM is a component the header relies on for validation (uses, not about); HMAC is only recommended for feedback IDs.

- remove **DKIM** (uses): DKIM signatures are used as designed to authenticate the header field; the document does not change or profile DKIM itself. Second opinion: **keep**. Section 3.1 and its subsections lay down DKIM profile rules for these headers: strict and relaxed domain alignment, a mandatory second signature for third-party addresses, and required h= coverage. DKIM validity also gates sending and processing reports. That constrains how DKIM is applied, so it is more than plain use, and with doubt remaining the tag stays.

## RFC9490 (2024) Report from the IAB Workshop on Management Techniques in Encrypted Networks (M-TEN)

operational security, privacy, workshop reports → operational security, workshop reports

RFC 9490 is an IAB workshop report on network management in encrypted networks. Under ruling 3, the subjects it lists (privacy, security operations, TLS, MASQUE, MUD, ECN) are mentions. Only the workshop-report nature and the workshop's own subject (management of encrypted traffic, which fits operational security) are about.

- remove **privacy** (mentions): Privacy is a recurring theme the workshop reports on, but under the workshop-report ruling a recurring theme is a mention, not the subject of the document as a whole. Second opinion: **agrees**. This is a workshop report, and under the ruling a subject that is a recurring theme is only a mention. Privacy runs through the report (sections 2.1.3, 2.3.3) but the workshop's own subject is network management in encrypted networks, which the operational security and workshop reports tags already cover.

## RFC9494 (2023) Long-Lived Graceful Restart for BGP

BGP, BGP communities, L3VPN → BGP, BGP communities

RFC 9494 defines the LLGR capability and two well-known communities, so BGP and BGP communities are about. The VPN material (Section 4.7, updating RFC 6368) is PE-CE procedure for a BGP extension in an existing VPN setting. It does not change L3VPN itself, so L3VPN is uses.

- remove **L3VPN** (uses): It applies LLGR to BGP/MPLS VPN PE-CE sessions and handles ATTR_SET per RFC 6368, but it does not extend or analyse L3VPN itself. Second opinion: **keep**. The RFC formally updates RFC 6368, the IBGP PE-CE specification for BGP/MPLS VPNs. It adds PE-CE procedures to 4.7 and 5.1 and changes how ATTR_SET is handled. Its Security Considerations also analyse VPN label reuse under long stale times. That goes beyond using L3VPN as designed.

## RFC9495 (2023) Certification Authority Authorization (CAA) Processing for Email Addresses

PKI, DNS → PKI

RFC 9495 extends the CAA DNS resource record with a new "issuemail" Property Tag. The CAA record is a DNS RR and CAA is a PKI mechanism, so PKI stays about. DNS is only the carrier: the document uses the RR as designed and defines no new DNS behaviour, so DNS is uses. The rejected tags are used or mentioned only in passing.

- remove **DNS** (uses): It defines a CAA property inside an existing DNS RR type and follows the RFC 8659 lookup. It does not change DNS itself. Second opinion: **keep**. The document extends the CAA DNS resource record with a new Property Tag, "issuemail". It defines the tag's value syntax and RRSet lookup and processing rules, and it adds an entry to the CAA properties registry. That is extending a DNS RR type's own behaviour, not just using DNS, so readers of CAA/DNS RR material would expect to find it.

## RFC9497 (2023) Oblivious Pseudorandom Functions (OPRFs) Using Prime-Order Groups

cryptography, elliptic curve → cryptography, elliptic curve, SHA

RFC 9497 specifies OPRF/VOPRF/POPRF protocols over prime-order groups, with ciphersuites choosing groups and hashes. The ciphersuite choice (Section 4) makes the SHA hashes about, per the algorithm-choice ruling. PAKE, Privacy Pass and OPAQUE are only named as applications.

- add **SHA** (secondary): The ciphersuites choose specific hashes (SHA-256, SHA-384, SHA-512) for the protocol, which per the algorithm-choice ruling makes the document about them. Quote (4.3.  OPRF(P-256, SHA-256)): "This ciphersuite uses P-256 [NISTCurves] for the Group and SHA-256 for the hash function."

## RFC9505 (2023) A Survey of Worldwide Censorship Techniques

privacy, TLS, DNS, BGP → privacy

RFC 9505 is a survey of censorship techniques, so under the survey ruling the protocols it lists (TLS, DNS, BGP, HTTP, TCP and others) are mentions, even where one has its own section. Only the document's overall subject counts as about. The taxonomy has no censorship tag, so privacy is kept as the closest fit.

- remove **TLS** (mentions): TLS SNI, ESNI and certificate identification are one catalogued censor technique in a survey, so they are mentions. Second opinion: **agrees**. RFC 9505 is a survey of censorship techniques. Under the survey ruling, subjects it lists, including TLS SNI, ESNI and certificate identification, are mentions. TLS gets a subsection, but the document as a whole is about censorship.
- remove **DNS** (mentions): DNS interference is one section of the catalogue of censor techniques, so it is a mention under the survey ruling. Second opinion: **agrees**. DNS interference is one section of the technique catalogue. It adds no new DNS behaviour or analysis beyond describing the censor technique. The survey ruling makes it a mention.
- remove **BGP** (mentions): BGP withdrawal and hijacking are listed as censorship techniques in a survey, so they are mentions. Second opinion: **agrees**. Prefix withdrawal and hijacking appear as two short entries in the survey's catalogue of censorship techniques. They are mentions under the survey ruling, and the document does nothing with BGP itself.

## RFC9512 (2024) YAML Media Type

YAML, media types, JSON → YAML, media types

The document registers application/yaml and +yaml and gives YAML interoperability, fragment and security considerations, so YAML and media types are about. JSON is only a related format: the YAML-and-JSON section compares features, and JSON Pointer is used as a fragment syntax. That is a use of JSON, not a subject.

- remove **JSON** (uses): JSON is used as a comparison point and JSON Pointer is used for fragment syntax; the document learns nothing new about JSON itself. Second opinion: **agrees**. The document registers the YAML media type and +yaml suffix. Section 3.4 and the JSON Pointer fragment rule use JSON as a comparison point and borrow its pointer syntax. What they show is which YAML features don't map to JSON, so nothing new is learnt about JSON itself.

## RFC9521 (2024) Bidirectional Forwarding Detection (BFD) for  Generic Network Virtualization Encapsulation (Geneve)

BFD, Geneve → BFD

The document defines how BFD runs over Geneve tunnels, setting Geneve header fields (O bit, C bit, Protocol Type, VNI) and demultiplexing rules at the NVE. BFD is about because it is the subject being mapped. Geneve is a use of Geneve's existing encapsulation as designed, so it is uses. The other rejected tags are a parent, mentions or plain uses.

- remove **Geneve** (uses): It sets header fields per RFC 8926 and carries BFD over Geneve in the ordinary way, without changing or extending Geneve. Second opinion: **agrees**. This is "BFD over Geneve": it carries BFD in an ordinary Geneve tunnel and sets the O bit, C bit, Protocol Type and VNI as RFC 8926 allows. It adds no Geneve option, registry entry or change to Geneve, so Geneve is only used. BFD is the subject, so the Geneve tag goes.
- note: flag: removes Geneve, the tagger's primary tag

## RFC9522 (2024) Overview and Principles of Internet Traffic Engineering

traffic engineering, congestion control, PCE, RSVP-TE, MPLS, Diffserv → traffic engineering, congestion control

RFC 9522 is an overview and principles document for traffic engineering. It is a survey of TE techniques (Section 5, "not intended to be comprehensive"), so under the survey ruling the technologies it reviews (RSVP-TE, MPLS, Diffserv, PCE and the rejected ones) are mentions. Only traffic engineering, as the document's own subject, is about. Congestion control is kept because Sections 2.3.1 and 2.4.1 are a substantial analysis of congestion management.

- remove **PCE** (mentions): PCE is one technique listed in a survey of TE mechanisms; the document is not about PCE itself. Second opinion: **agrees**. PCE and PCEP get one survey subsection (5.1.3.11) and passing mentions in the SDN, multi-layer and operations text. The document neither specifies nor extends PCE, and the survey ruling makes listed subjects mentions.
- remove **RSVP-TE** (mentions): RSVP-TE is one surveyed technique in Section 5.1.3.4, and the survey ruling makes listed subjects mentions. Second opinion: **agrees**. RSVP-TE is one surveyed technique in 5.1.3.4. It is also cited as the signalling used in the survivability and operations sections, but the document only describes existing RFCs and adds nothing to RSVP-TE itself.
- remove **MPLS** (mentions): MPLS is a surveyed technique and a recurring example, but the document neither specifies nor extends it. Second opinion: **agrees**. MPLS is a recurring substrate and example (5.1.3.3, 6.6.1 on survivability), but the document is a TE overview that only uses it. Under the survey ruling a dedicated section or recurring theme is still a mention.
- remove **Diffserv** (mentions): Diffserv is reviewed as one TE mechanism, with a section on TE in Diffserv environments, but the document is an overview and not about Diffserv itself. Second opinion: **agrees**. Diffserv is a surveyed mechanism (5.1.1.2), and section 6.8 only gives recommendations for per-class TE by citing RFC 3270 and RFC 4124. Nothing new is learnt about Diffserv, so it is a mention.

## RFC9528 (2024) Ephemeral Diffie-Hellman Over COSE (EDHOC)

EDHOC, OSCORE → EDHOC, OSCORE, key management

RFC 9528 specifies EDHOC, an authenticated key exchange, with its own messages, key derivation, cipher suites and registries. It builds on CoAP, COSE and CBOR as components, so those are uses. The keying of OSCORE (Appendix A) stays about, and the key-exchange nature adds key management as about.

- add **key management** (secondary): EDHOC is a key establishment protocol with key derivation, exporter and key update, which is the key management subject. Quote (1.1. Motivation): "a lightweight authenticated key exchange protocol providing good security properties including forward secrecy, identity protection, and cipher suite negotiation"

## RFC9532 (2024) HTTP Proxy-Status Parameter for Next-Hop Aliases

HTTP, DNS → HTTP

The document extends HTTP Proxy-Status with a new next-hop-aliases parameter and registers it. It only reports CNAME data and encodes DNS names in a field value. It does not change or analyse DNS, so DNS is uses. The rejected tags are mentions, except URI, where percent-encoding is a use.

- remove **DNS** (uses): It reports CNAME chains from ordinary DNS resolution and encodes DNS names in a field, without extending or analysing DNS. Second opinion: **keep**. Large parts of the document concern DNS CNAME chains: how alias and canonical names are ordered, reported and escaped (RFC 1035 label rules), the limits of resolver APIs like getaddrinfo, and DNSSEC/resolver trust. It is more than ordinary use of DNS, and DNS readers would want it, so I keep the tag.

## RFC9592 (2024) Retiring the Tao of the IETF

IETF process, user guides, RFC series → IETF process, user guides

RFC 9592 retires the Tao of the IETF and reproduces its last edition, a newcomer's guide to the IETF. It is about the IETF process and is itself a user guide. The user guides tag is kept. The RFC series tag is only one of the many topics the archived guide covers, so it is a mention.

- remove **RFC series** (mentions): RFC publication and streams are one of many topics inside the archived guide. The document obsoletes RFC 6722 but is not about RFC series format or policy. Second opinion: **agrees**. The document retires the Tao and obsoletes RFC 6722 (its web-page publication process), but it isn't about RFC series format, style or policy. RFC streams, document types and the RPC appear only as topics inside the archived newcomer guide, which counts as mentions.

## RFC9625 (2024) EVPN Optimized Inter-Subnet Multicast (OISM) Forwarding

EVPN, MVPN, PIM-SM → EVPN, MVPN

RFC 9625 extends EVPN with OISM multicast procedures (SBD, SMET/IMET, IPMG), so EVPN is about. It defines MEG (MVPN gateway) and PEG (PIM gateway) procedures. MVPN is kept as about because the MEG section specifies interworking; PIM-SM is changed to uses because the PEG/transit sections only run standard PIM-SM procedures. Rejected IGMP, BGP, BIER, MPLS are uses/mentions; multicast is implied.

- remove **PIM-SM** (uses): PEG and transit procedures use standard PIM-SM (Join, Register, DR election) as specified in RFC 7761, without changing PIM. Second opinion: **keep**. Sections 6.1.4, 6.2 and 7 define the PEG gateway, FHR/Register and PIM Join handling, and PIM DR election in place of the MEG/PEG DR when the tenant domain is a transit network. That is a substantial treatment of PIM-SM interworking, not just running PIM over EVPN. It is a borderline case, so I keep the tag.

## RFC9645 (2024) YANG Groupings for TLS Clients and TLS Servers

YANG, TLS → YANG, TLS, IANA

The RFC defines YANG modules for configuring TLS clients and servers, so YANG and TLS are both about. It is a YANG model for TLS, not a profile of NETCONF, RESTCONF or PKI. Its IANA-maintained module and registry-update procedure (Section 6.3) are about IANA registries.

- add **IANA** (secondary): It defines an IANA-maintained YANG module and the procedure by which IANA keeps it in sync with the TLS Cipher Suites registry. Quote (6.3. Considerations for the "iana-tls-cipher-suite-algs" YANG Module): "When a value is added to the "TLS Cipher Suites" registry, a new "enum" statement must be added to the "iana-tls-cipher-suite-algs" YANG module."

## RFC9653 (2024) Zero Checksum for the Stream Control Transmission Protocol

SCTP, DTLS → SCTP, DTLS, checksum, sockets API

The document extends SCTP (new chunk parameter, procedures, EDMID registry) to allow a zero checksum when an alternate error detection method such as DTLS is used. The DTLS choice is a chosen error-detection method, so it stays about; CRC/checksum is the SCTP checksum being changed, which is about the SCTP checksum, but the CRC polynomial is only omitted, so CRC is uses/mentions.

- add **checksum** (secondary): The document changes how SCTP's packet checksum is handled, defining when zero checksum is acceptable, which is about the checksum's own integrity-check behaviour. Quote (Abstract): "This document provides a simple extension allowing SCTP to save these computing resources by using zero as the checksum in a backwards-compatible way."
- add **sockets API** (secondary): Section 7 extends the sockets API with a new option SCTP_ACCEPT_ZERO_CHECKSUM, a defined change to that API. Quote (7. Socket API Considerations): "A socket API implementation based on [RFC6458] is extended by supporting one new write-only IPPROTO_SCTP-level socket option."

## RFC9655 (2024) Egress Validation in Label Switched Path Ping and Traceroute Mechanisms

MPLS, segment routing → MPLS, OAM

The RFC extends RFC 8029 MPLS LSP ping/traceroute with a new Egress TLV and return code, so MPLS is about. It is motivated by SR Policy paths, but it only validates SR label stacks over MPLS using Nil FEC. It does not change segment routing itself, so segment routing is uses.

- remove **segment routing** (uses): It applies the MPLS echo mechanism to SR Policy label stacks but adds nothing to segment routing; the SR extensions it builds on are in RFC 8287. Second opinion: **keep**. The Egress TLV is designed for validating SR Policy label stacks. It derives the address from the SR Policy Endpoint and gives rules for Adj-SID and Binding SID last segments. It is SR OAM, like RFC 8287, so SR readers would expect to find it. When in doubt, keep.
- add **OAM** (secondary): The document is MPLS OAM: ping and traceroute validation of data-plane paths, which it names as an OAM requirement. Quote (1. Introduction): "A very useful Operations, Administration, and Maintenance (OAM) requirement is to be able to ping and trace these paths."

## RFC9659 (2024) Window Sizing for Zstandard Content Encoding

zstd, HTTP → zstd

The document updates RFC 8878 to make the 8 MB Window_Size limit mandatory for Zstandard in the HTTP "zstd" content coding. That is about zstd itself (it constrains zstd's own parameters). HTTP is only the carrier of the content coding, and the registry entry it updates is the HTTP content coding registry, so HTTP is uses.

- remove **HTTP** (uses): It uses HTTP's content coding mechanism as designed; it changes nothing in HTTP and only updates the registry entry for the zstd coding. Second opinion: **keep**. The document updates RFC 8878 specifically for the HTTP "zstd" content coding. It sets MUST requirements on encoders and decoders in HTTP contexts and updates the entry in the HTTP Content Coding Registry. That is a change to how the HTTP content coding behaves, not ordinary use of HTTP, so HTTP readers would expect it.

## RFC9666 (2024) Area Proxy for IS-IS

IS-IS, segment routing → IS-IS

RFC 9666 extends IS-IS itself with a new Area Proxy TLV, sub-TLVs, Proxy LSP generation and edge LSP filtering, so IS-IS is about. Segment routing appears only as SRGB and SID information copied into the Proxy LSP, plus an Area SID sub-TLV. That is IS-IS carrying SR data in its ordinary way (RFC 8667), so SR is uses. SRv6 and TE are likewise only copied TLVs.

- remove **segment routing** (uses): SRGB, prefix SIDs and adjacency SIDs are copied into the Proxy LSP as RFC 8667 defines them, and the Area SID is an anycast SID carried in an IS-IS sub-TLV; this is use of SR, not a change to it. Second opinion: **keep**. Beyond copying SIDs, the document defines SR behaviour for the proxy: Section 2.1 sets SRGB consistency and minimum-range rules, and it introduces a new area-wide anycast Area SID ("To further extend SR") with its own sub-TLV and forwarding behaviour. That extends SR, so SR readers would expect it. When in doubt, keep.

## RFC9688 (2024) Use of the SHA3 One-Way Hash Functions in the Cryptographic Message Syntax (CMS)

CMS, SHA, HMAC, ECDSA, RSA, key management → CMS, SHA, HMAC, ECDSA, RSA

The document chooses SHA3 hash functions for CMS digests, RSA and ECDSA signatures, HMAC and KDFs. Under Jay's ruling, choosing an algorithm for a protocol is about that algorithm, so SHA, HMAC, ECDSA and RSA stay about. Key management is only a loose fit: the KDF identifiers are algorithm choices, not key-management work, so it is a mention.

- remove **key management** (mentions): The KDF identifiers are algorithm choices. The document does no key establishment or provisioning work, so this is only a passing touch on the topic. Second opinion: **keep**. Under Jay's ruling, choosing algorithms for a protocol is about those algorithms. Section 5 is a substantial part of the document: it assigns KDF identifiers (HKDF, KMAC128/256, KDF2/KDF3 with SHA3) for KEMRecipientInfo. That is key-derivation algorithm choice for CMS, so a key management reader would expect it.

## RFC9689 (2024) Use Cases for a PCE as a Central Controller (PCECC)

PCE, segment routing, MPLS → PCE

The document is a use-case catalogue for PCECC, so PCE is about. Its use-case subjects (SR, MPLS, SFC, BIER, SRv6) are listed or reported on, which makes them mentions under the survey/catalogue ruling, even though SR has its own section. It specifies no new SR or MPLS behaviour, and the PCEP extensions are in separate documents.

- remove **segment routing** (mentions): SR is one catalogued use case among many; the survey ruling makes it a mention even with its own section. Second opinion: **agrees**. The document is about PCECC and PCEP. Section 3.2 shows a PCE allocating SIDs and delivering SR policies in the ordinary SR way. It adds nothing to SR itself, and SR is one of about ten use cases the document catalogues.
- remove **MPLS** (mentions): MPLS label management and LSPs are listed use-case subjects in a catalogue, not the document's subject. Second opinion: **agrees**. MPLS label space, static LSPs and P2MP LSPs appear as use cases that a PCE controller provisions over PCEP. The document defines no MPLS behaviour or extension and learns nothing new about MPLS, so MPLS is used here and not the subject.

## RFC9707 (2025) Report from the IAB Workshop on Barriers to Internet Access of Services (BIAS)

workshop reports, IDN, privacy → workshop reports

RFC 9707 is an IAB workshop report; only the workshop-reports subject is about the document as a whole. IDN and privacy are subjects of individual talks or takeaways in a report, so they are mentions under the ruling on workshop reports. The rejected tags are likewise only mentioned.

- remove **IDN** (mentions): Universal Acceptance of IDNs is one presentation summarised in a workshop report, so it is a mention. Second opinion: **agrees**. Under the ruling on workshop reports, subjects it lists are mentions. The IDN/Universal Acceptance item (Section 2.2.2) is one presentation among many, and the workshop's own subject is barriers to access.
- remove **privacy** (mentions): Privacy appears as a passing takeaway and in the VPN talk, not as the subject of the report. Second opinion: **agrees**. Privacy appears only in a single takeaway line (Sections 2.3.3 and 2.4) and in the VPN talk. The report as a whole is about barriers to access, so privacy is a mention.

## RFC9709 (2025) Encryption Key Derivation in the Cryptographic Message Syntax (CMS) Using HKDF with SHA-256

CMS, S/MIME → CMS, S/MIME, SHA

The document extends CMS enveloped, encrypted and authenticated-enveloped data with an HKDF-SHA-256 CEK derivation and a new algorithm identifier. It also defines SMIMECapabilities conventions. Under the algorithm-choice ruling, the explicit choice of SHA-256 makes SHA about (Sections 1.3 and 2). HMAC, AES and ASN.1 are only used or mentioned, and key management is only touched on.

- add **SHA** (secondary): The document deliberately chooses SHA-256 as the one hash for the derivation, which is an algorithm choice that counts as a subject under the ruling. Quote (2. Use of HKDF with SHA-256 to Derive Encryption Keys): "HKDF is used with the SHA-256 hash function [FIPS180]."

## RFC9711 (2025) The Entity Attestation Token (EAT)

remote attestation, JWT, COSE, CDDL → remote attestation, JWT

RFC 9711 defines EAT, a remote attestation token framework: claims, submodules, profiles. It is built on CWT/JWT, COSE/JOSE and CDDL. It is a CWT/JWT-based token that registers new claims in the CWT/JWT registries and constrains the JWT/CWT use, so JWT stays. The COSE and CDDL tags are judged uses, since the document protects tokens with COSE and defines its claims in CDDL without specifying either.

- remove **COSE** (uses): EAT uses COSE as its security envelope and only discusses profiling its options; it adds nothing to COSE itself. Second opinion: **agrees**. EAT uses COSE as its security envelope; the profile section only lists options to pick within COSE as RFC 9052 allows. It adds nothing to COSE, and its own registrations are in the CWT/JWT claims registries.
- remove **CDDL** (uses): Claims are expressed in CDDL, which is using CDDL as designed; the document does not extend or specify CDDL. Second opinion: **keep**. The document defines its claims in CDDL and has a collected-CDDL section. Section 7.1 and Appendix D also give new CDDL for CWT and JWT. It adds the JC<> generic that switches between JSON and CBOR encodings. This goes beyond using CDDL as designed, and the tagger had it as a secondary tag. When in doubt, keep.
- note: uses_also: IANA is a topic, not a technology

## RFC9715 (2025) IP Fragmentation Avoidance in DNS over UDP

DNS, EDNS, PMTUD → DNS, EDNS, UDP

The document gives recommendations to DNS responders, requestors and operators for avoiding IP fragmentation of DNS over UDP, so DNS is about. EDNS(0) payload size is a central parameter (R3, R5, Appendix A) and is kept. PMTUD is discussed in R2 and the security section, but only as a mechanism to avoid, with no new analysis, so it is a mention. UDP gets a secondary 'about' because the fragmentation behaviour of DNS/UDP is the core subject.

- remove **PMTUD** (mentions): PMTUD is mentioned as something to turn off or avoid for UDP (R2, Appendix C), with no new analysis of PMTUD itself. Second opinion: **keep**. The document is about avoiding IP fragmentation for DNS/UDP and analyses PMTUD in that setting: off-path attackers abusing PMTUD to force fragmentation, and enabling PMTUD for UDP on Linux (IP_MTU_DISCOVER) considered harmful (R2, Section 7.3, Appendix C). That is a real analysis that teaches something new about PMTUD, not mere mention.
- add **UDP** (secondary): The document is about avoiding IP fragmentation of UDP datagrams carrying DNS, with UDP payload sizing and fragment handling as its subject. Quote (1. Introduction): "This document describes various techniques to avoid IP fragmentation of UDP packets in DNS."

## RFC9727 (2025) api-catalog: A Well-Known URI and Link Relation to Help Discovery of APIs

web linking, HTTP APIs, URI, JSON → web linking, HTTP APIs

The document defines the api-catalog well-known URI and link relation, and a Linkset catalog for discovering APIs. That is about web linking (a new link relation) and HTTP APIs (discovery and publishing conventions). It uses the URI well-known mechanism and the JSON Linkset format as designed, so URI and JSON are uses. It also uses HTTP and TLS without being about them.

- remove **URI** (uses): It registers a well-known URI using the RFC 8615 mechanism as designed; it does not change URI syntax or schemes. Second opinion: **keep**. The document's core deliverable is the "api-catalog" well-known URI. It specifies how /.well-known/api-catalog resolves, redirects and acts as a canonical location, and it is in the title. A reader browsing the URI page for well-known URIs would expect it, and there is no narrower tag, so I keep it.
- remove **JSON** (uses): It mandates the existing Linkset JSON format and shows JSON examples, but does not define JSON or a new JSON format. Second opinion: **agrees**. The document only mandates the existing Linkset format (application/linkset+json) and shows JSON examples. It defines no new JSON format or JSON behaviour, so JSON is only used.

## RFC9730 (2025) Interworking of GMPLS Control and Centralized Controller Systems

GMPLS, PCE, RSVP-TE, SDN → GMPLS, PCE, SDN

The document describes interworking between GMPLS and centralized controllers (ACTN), so GMPLS and SDN are the subjects, and PCE is kept because Sections 6.3 and 8.3.1 map PCE models onto the controllers. RSVP-TE, NETCONF and YANG are used as designed in the provisioning scenarios; OSPF, IS-IS and TLS are only named.

- remove **RSVP-TE** (uses): RSVP-TE is used as designed for E2E sessions, stitching, H-LSP and FRR; the document does not extend or analyse it. Second opinion: **agrees**. The document defines no new RSVP-TE behaviour or analysis. Section 7.1 and the stitching, H-LSP and FRR scenarios only describe existing RSVP-TE extensions being used as designed. The subject is GMPLS-controller interworking, and GMPLS, PCE and SDN stay tagged.

## RFC9732 (2025) A Framework for NRP-Based Enhanced Virtual Private Networks

VPN, traffic engineering, DetNet, segment routing → VPN, traffic engineering

RFC 9732 is a framework for NRP-based enhanced VPNs: VPN is the subject, and TE is the underpinning. DetNet and SR appear in the Section 5 "Candidate Technologies" survey of options and are not what the document is about, so they are mentions. RSVP-TE gets a scalability section (7.2) but only reports existing work, so it stays rejected.

- remove **DetNet** (mentions): DetNet is one candidate in a survey of technologies (5.2.1) and is not itself the subject. Second opinion: **agrees**. DetNet appears as one candidate in the survey (5.2.1), plus brief mentions in 3.1 and 8. The document says only that it can be used for deterministic paths and learns nothing new about DetNet, so this is a mention.
- remove **segment routing** (mentions): SR is one candidate technology in the survey (5.2.3) and a scalability point; the document does not define or extend it. Second opinion: **keep**. SR gets more than a catalogue entry. Section 5.2.3 considers how SR could steer packets to specific queues and resources. Section 5.4 notes the SR control plane cannot signal reservations. Section 7 weighs SR's state-in-packet cost, and 7.1 covers stack depth. This is analysis of SR in this setting, and SR is a main mechanism for NRPs.

## RFC9733 (2025) BRSKI with Alternative Enrollment (BRSKI-AE)

BRSKI, CMP → BRSKI, CMP, EST

The document extends BRSKI to allow alternative enrollment protocols, changing its architecture and well-known URI scheme, and defines BRSKI-CMP, the CMP instantiation under the Lightweight CMP Profile. Both carried tags stay about. EST is replaced and compared against in Section 3, and that comparison teaches something new about EST: it lacks end-to-end proof of origin and has no support for KEM keys. That makes EST about, as a secondary tag. TLS, HTTP, CoAP, CMS and X.509 are used or mentioned.

- add **EST** (secondary): The document analyses EST's limits (no end-to-end authentication over multiple hops, no KEM proof of possession) and replaces its use in BRSKI, which teaches something new about EST. Quote (1.1. Supported Scenarios): "EST, which relies on CSRs in PKCS #10 format [RFC2986], does not accommodate these key types"

## RFC9743 (2025) Specifying New Congestion Control Algorithms

congestion control, AQM, ECN → congestion control

The document is a BCP on specifying and evaluating new congestion control algorithms, so congestion control is its subject. AQM and ECN appear only as evaluation scenarios (7.1), and the text says "evaluation of AQM techniques... is out of scope", so they are mentions. The rejected tags are examples or comparison points.

- remove **AQM** (mentions): AQM is one evaluation scenario, and the document explicitly puts evaluation of AQM itself out of scope, so nothing new is learnt about AQM. Second opinion: **agrees**. Section 7.1 only requires evaluating a congestion control algorithm under AQM disciplines (FQ-CoDel, PIE, L4S) and says evaluating AQM itself is out of scope. It teaches nothing new about AQM, so AQM is a mention.
- remove **ECN** (mentions): ECN appears as a signal the algorithm must react to within the AQM scenario and in a tunnel note, with no analysis of ECN itself. Second opinion: **agrees**. ECN appears only as a signal the algorithm must react to (Section 7.1) and in a one-line tunnel note (Section 6.2). The document does not define, extend or analyse ECN.

## RFC9761 (2025) Manufacturer Usage Description (MUD) for TLS and DTLS Profiles for Internet of Things (IoT) Devices

MUD, YANG, TLS → MUD, YANG, TLS, DTLS

The document extends MUD with YANG modules that profile TLS/DTLS handshake parameters (cipher suites, extensions, versions, groups), so MUD and YANG stay about. TLS stays about because it profiles TLS parameters; DTLS is a parallel part of the same (D)TLS profile and is added. Encrypted DNS, firewalls, JSON and NETCONF are only mentioned or used.

- add **DTLS** (secondary): DTLS profile parameters and versions are defined explicitly (supported-dtls-version, ACL DTLS Version registry), so the profile is about DTLS as much as TLS. Quote (11.4.  ACL DTLS Version Registry): "IANA has created a new registry titled "ACL DTLS Version Codes"."
- note: uses_also: IANA is a topic, not a technology

## RFC9781 (2025) A Concise Binary Object Representation (CBOR) Tag for Unprotected CBOR Web Token Claims Sets (UCCS)

CBOR, CDDL, JWT, media types → CBOR

The document defines CBOR tag 601 for UCCS and a CDDL definition of the claims set, so CBOR and CDDL stay about. JWT is the sibling format and its security guidance is only drawn on, and the media type registrations are the ordinary registrations the new format needs. The RATS/EAT context and the UJCS JSON registration are not the subject.

- remove **CDDL** (uses): CDDL is used as designed to give a formal definition of the Claims-Set structure and the EAT rules, with no extension of CDDL itself. Second opinion: **keep**. The normative Appendix A gives a new CDDL model for Claims-Set that works for both CBOR and JSON using CDDL features and sockets. Appendix C adds EAT extension rules. Defining a formal structure for CWT/JWT claims sets goes beyond simply using CDDL, and the intro says it fills a gap, so CDDL readers would want it.
- remove **JWT** (mentions): JWT is cited as an analogy for security considerations (BCP 225) and as a UJCS counterpart, but the document is about CWT claims sets and does not change JWT. Second opinion: **keep**. The document defines UJCS, the JWT Claims Set with no protective wrapper. It registers application/ujcs+json and gives CDDL that also covers JWT claims sets. It applies BCP 225 JWT security analysis to the 'none' algorithm case. So it extends JWT with a new unprotected format and is not only mentioning it.
- remove **media types** (uses): The media type registrations are the ordinary ones needed for the new format, not a subject about media type rules. Second opinion: **agrees**. The two media type registrations (uccs+cbor, ujcs+json) and the CoAP content-format are the ordinary registrations the new format needs. The document is about the UCCS tag and format, not media type rules.
- note: uses_also: 'CWT' is not a tag

## RFC9802 (2025) Use of the HSS and XMSS Hash-Based Signature Algorithms in Internet X.509 Public Key Infrastructure

XMSS, LMS, X.509 → XMSS, LMS, X.509, hash-based signatures

RFC 9802 specifies algorithm identifiers, key and signature encodings and key usage rules for HSS/LMS, XMSS and XMSS^MT in X.509, so XMSS, LMS and X.509 are about. Under the algorithm-choice ruling, choosing these hash-based signature algorithms for X.509 makes the parent hash-based signatures tag about too. ASN.1 is only the notation, CMS is only a source of an OID, and SLH-DSA appears in one contrast.

- add **hash-based signatures** (secondary): The document chooses and profiles the stateful hash-based signature family for X.509; the parent is the subject, with state and backup management discussed. Quote (Abstract): "This document specifies algorithm identifiers and ASN.1 encoding formats for the following stateful Hash-Based Signature (HBS) schemes"

## RFC9820 (2025) Authentication Service Based on the Extensible Authentication Protocol (EAP) for Use with the Constrained Application Protocol (CoAP)

EAP, CoAP, OSCORE → EAP, CoAP

The document defines CoAP-EAP, a new EAP lower layer registered in the EAP Lower Layers registry, so EAP is about. It specifies a CoAP application and uses OSCORE as the security protocol it derives keys for. OSCORE is used as designed, and its cipher suites come from RFC 8613 and COSE, so OSCORE is uses. COSE, CBOR and HKDF are used in a substantive way.

- remove **OSCORE** (uses): It derives an OSCORE context from the MSK and takes its cipher suites from RFC 8613 and COSE; it does not change or extend OSCORE. Second opinion: **keep**. The document's stated second goal is establishing an OSCORE security association. Sections 3.2, 6.1 and 6.2 specify cipher-suite negotiation for OSCORE and derivation of the OSCORE Master Secret, Master Salt and Sender/Recipient IDs from the MSK, so it is substantially about how OSCORE contexts get established. It is borderline against a plain 'uses' reading, so I'm keeping it.

## RFC9832 (2025) BGP Classful Transport Planes

BGP, MPLS, L3VPN → BGP, MPLS

The RFC defines a new BGP address family (SAFI 76), the Transport Class RT extended community and the procedures for them, so BGP is about. The MPLS label stitching and the MPLS OAM FEC sub-TLVs and code points are MPLS-specific content, so MPLS stays. L3VPN is only reused as a model and as a service that resolves over the classes, so it is uses. The rejected tags are mentions or uses.

- remove **L3VPN** (uses): It reuses RFC 4364 RD/RT mechanics, and L3VPN is only one service that resolves over the transport classes; it does not change L3VPN itself. Second opinion: **agrees**. BGP CT defines a new transport family (SAFI 76) and reuses RFC 4364 RD/RT procedures. L3VPN is only one of several service families (EVPN, VPLS, Internet, Flowspec) that resolve over it, and the document doesn't change L3VPN's own behaviour. The L3VPN option A/B/C appendices only show how those deployments use BGP CT.
- note: uses_also: IANA is a topic, not a technology

## RFC9835 (2025) A Network YANG Data Model for Attachment Circuits

YANG, VPN, BGP → YANG

The document defines the ietf-ac-ntw YANG network model for attachment circuits; YANG is about. BGP, OSPF, IS-IS, VRRP and BFD are modelled as PE-CE parameters (Sections 5.6, 5.7), so the model uses them rather than changes or analyses them. VPN is only the service context the ACs bind to.

- remove **VPN** (uses): It builds on the VPN common model and L2NM/L3NM and binds ACs to VPN services, but does not define or extend VPN technology. Second opinion: **keep**. The model is for provisioning attachment circuits that bind PE-CE connectivity to L2VPN/L3VPN services. It builds on and extends the VPN common model and the L2NM/L3NM, adds VPN-specific constructs (l2vpn-id, VPLS/pseudowire/VXLAN tunnel service, sham links), and has a VPLS example. A reader browsing VPN would expect it, so remove is wrong.
- remove **BGP** (uses): It models PE-CE BGP parameters in YANG, which is building on BGP in the ordinary way, without changing or analysing BGP. Second opinion: **agrees**. BGP appears only as one of several PE-CE routing protocols (static, OSPF, IS-IS, RIP, VRRP) that the YANG model configures. The model uses BGP as designed and neither changes nor analyses it, so it is not about BGP.

## RFC9871 (2025) BGP Color-Aware Routing (CAR)

BGP, segment routing, VPN → BGP, VPN

RFC 9871 defines new BGP SAFIs, NLRI types, TLVs and the LCM extended community, so BGP is about. SR-MPLS label index and SRv6 SID TLVs are carried in the BGP CAR encoding; it uses segment routing as designed rather than extending it. VPN CAR follows RFC 4364 semantics with RD-prefixed NLRI, defined as a CAR-specific SAFI, so VPN stays about.

- remove **segment routing** (uses): It carries SR-MPLS label indices and SRv6 SIDs in BGP TLVs and steers over SR Policy, using SR as designed without changing it. Second opinion: **keep**. The document defines SR-specific extensions: a Label-Index TLV equivalent to the BGP Prefix-SID one for SR-MPLS and an SRv6 SID TLV with transposition. It also has a whole CAR SRv6 section (7) on locator distribution and steering, and the BGP CAR NLRI is built to carry SR information. That goes beyond simply using SR as designed, so SR readers would expect to find it.

## RFC9879 (2025) Use of Password-Based Message Authentication Code 1 (PBMAC1) in PKCS #12 Syntax

PBKDF2, password hashing, HMAC, ASN.1 → PBKDF2, password hashing, HMAC, SHA

The document chooses PBKDF2 with HMAC-SHA-256 as the PBMAC1 algorithms for PKCS #12 integrity protection, and it sets parameters and deprecates SHA-1. Under the algorithm-choice ruling, PBKDF2, HMAC and SHA are about. ASN.1 is only the notation for the module in Appendix B, and UTF-8 is only the password encoding it requires, so both are uses.

- remove **ASN.1** (uses): It only expresses its structures in an ASN.1 module, which is the ordinary use of ASN.1. Second opinion: **agrees**. The ASN.1 module in Appendix B only expresses the PBMAC1-in-PKCS #12 structures and OIDs in ASN.1 in the ordinary way; the document does not define or extend ASN.1 itself, so this is a use.
- add **SHA** (secondary): It chooses SHA-2 for the HMAC, allows SHA-3, and forbids SHA-1 and digests of 160 bits or less, which is an algorithm choice under the ruling. Quote (5. Recommended Parameters): "MUST support the PBKDF2 key derivation function paired with SHA-256 HMAC"

## RFC9910 (2026) Registration Data Access Protocol (RDAP) Regional Internet Registry (RIR) Search

RDAP, web linking → RDAP

The document extends RDAP with new searches, extension identifiers and reverse-search registrations for IP networks and ASNs, so RDAP is about. Web linking is only used: the document registers its own RDAP link relations, which is ordinary use of the Link Relations registry. WHOIS is mentioned as the legacy service whose search features RDAP is matching.

- remove **web linking** (uses): It registers RDAP-specific link relations and uses link objects in ordinary fashion, without changing web linking itself. Second opinion: **agrees**. The document registers RDAP-specific link relations and uses link objects within RDAP JSON as designed; it doesn't change or extend web linking itself, and its subject is RDAP search.

## RFC9922 (2026) A Common YANG Data Model for Scheduling

YANG, iCalendar, MIB → YANG, iCalendar

The document defines the ietf-schedule YANG module, so YANG is about. It models iCalendar recurrence in its own YANG groupings, which counts as about iCalendar. The MIB mapping in Section 5 is a short comparison with DISMAN-SCHEDULE-MIB, not a MIB specification, so MIB is mentions. The rejected tags stay rejected.

- remove **MIB** (mentions): Section 5 only maps DISMAN-SCHEDULE-MIB objects to YANG nodes, and the document defines no MIB. Second opinion: **agrees**. Section 5 only maps DISMAN-SCHEDULE-MIB objects to YANG nodes and states that no data nodes are defined; the document is a YANG module, so a MIB reader would not look for it there. It neither defines, extends nor analyses a MIB.

## RFC9932 (2026) Mutually Authenticating TLS in the Context of Federations

TLS, federated authentication, JOSE, PKI → federated authentication, PKI

The document defines MATF, a federation trust framework using pinned keys and signed metadata; it does not modify TLS ("It does not modify the TLS protocol in any way"). Federated authentication is the core subject, and PKI (pinning as an alternative trust model) is kept. TLS 1.3 is used as designed, so TLS is uses. The JWS/JWK metadata signing is a component use of JOSE.

- remove **TLS** (uses): It runs mutual TLS 1.3 as designed and states it does not modify TLS; pin validation is the federation's own mechanism. Second opinion: **keep**. The title and the whole framework are about mutual TLS 1.3 authentication. The document defines pin validation of peer certificates and its placement (TLS stack, intermediary or application), certificate rotation and failure handling. That is a deployment profile of TLS, and the tagger's primary tag, so a reader browsing TLS would expect it.
- remove **JOSE** (uses): JWS, JWK Set and thumbprints are used as components to sign and distribute metadata, not extended or specified. Second opinion: **agrees**. JWS, JWK Set and JWK thumbprints are used as designed to sign and distribute the federation metadata. The document defines claims and a metadata schema but adds nothing to JOSE itself. It only recommends ES256, which is an algorithm choice for signing, not a new JOSE definition. This is use of JOSE as a component.
- note: flag: removes TLS, the tagger's primary tag

## RFC9941 (2026) Secure Shell (SSH) Key Exchange Method Using Hybrid Streamlined NTRU Prime sntrup761 and X25519 with SHA-512: sntrup761x25519-sha512

SSH, post-quantum, Curve25519 → SSH, post-quantum, Curve25519, SHA

The document specifies an SSH key exchange method and picks its algorithms: sntrup761, X25519 and SHA-512 as the combiner hash (Section 3). Under the ruling that algorithm choice is about the algorithm, SHA is added. Curve25519 and post-quantum stay.

- add **SHA** (secondary): SHA-512 is chosen as the hash that combines the two shared secrets, and the algorithm choice counts as being about it. Quote (3. Key Exchange Method: sntrup761x25519-sha512): "The shared secret K value MUST be the 64-byte output octet string of the SHA-512 hash"

## RFC9942 (2026) CBOR Object Signing and Encryption (COSE) Receipts

COSE, supply chain integrity → COSE

RFC 9942 extends COSE with new header parameters (394-396), registries and Receipt structures, so COSE is about. Supply chain integrity is mentioned only in the abstract as an application area of transparency. CBOR/CDDL are used as encoding tools; the RFC 9162 Merkle tree is mapped into CBOR rather than the CT protocol being analysed.

- remove **supply chain integrity** (mentions): Supply chain security is named only in the abstract/introduction as one application of transparency; the document defines a generic receipt format and does not address supply chain integrity. Second opinion: **keep**. The tag covers supply chain integrity and transparency for digital artefacts. This document defines the receipt and proof building blocks of transparency services (inclusion and consistency proofs, VDS and proof registries), so a reader on that page would expect it. Supply chain security is only one named application, but the transparency subject is the document's core, and with doubt remaining the tag stays.

## RFC9946 (2026) The UDP Speed Test Protocol (UDPSTP) for One-Way IP Capacity Metric Measurement

performance measurement, key management → performance measurement, key management, HMAC

RFC 9946 defines a measurement protocol for the IP-layer capacity metric, so performance measurement is about. Key management is only a KDF choice for deriving auth keys, using HMAC-SHA-256 as its PRF. Under the algorithm-choice ruling, choosing HMAC-SHA-256 as the KDF PRF and authentication primitive makes HMAC about; the document also uses UDP as a transport.

- add **HMAC** (secondary): The document chooses HMAC-SHA-256 as the authentication primitive and the KDF PRF, which the algorithm-choice ruling counts as about the algorithm. Quote (5.4.1 Key Derivation Function (KDF)): "The Pseudorandom Function (PRF) used in the KDF SHALL be HMAC-SHA-256"
- note: uses_also: IANA is a topic, not a technology

## RFC9953 (2026) DNS over CoAP (DoC)

CoAP, DNS, OSCORE, DNS privacy, service discovery → CoAP, DNS, DNS privacy, service discovery

The document defines DNS over CoAP: a new DNS transport mapped onto CoAP FETCH, with a new Content-Format, a core.dns resource type and a docpath SVCB key, so DNS and CoAP stay about. OSCORE is only a recommended protection option whose setup is out of scope, so it is uses. DNS privacy is kept as the encrypted DNS aim, and service discovery as the dedicated discovery section.

- remove **OSCORE** (uses): It only recommends carrying DoC over OSCORE, and the document says setting up the OSCORE context is out of scope, so this is use as designed. Second opinion: **agrees**. DoC only recommends carrying DNS messages over OSCORE; Section 5.2 says establishing the security context is out of scope and adds nothing to OSCORE itself. This is use as designed, so OSCORE is uses.
- note: uses_also: 'SVCB' is not a tag

## RFC9957 (2026) The DOCSIS Queue Protection Algorithm to Preserve Low Latency

DOCSIS, AQM, ECN → DOCSIS, AQM

The document explains the DOCSIS Queue Protection algorithm (Annex P of DOCSIS 3.1), so DOCSIS is about. AQM is kept, since the queuing score is driven by the low-latency AQM's native marking probability and the document relates the algorithm to dual-queue coupled AQM. ECN is only the signal that the score is built from, so it is uses. Diffserv, TCP, IPsec and ConEx are only mentioned, and congestion control is not the subject.

- remove **ECN** (uses): The document uses ECN marking probability as the input to the queuing score and uses the CE codepoint as designed. It does not change or analyse ECN. Second opinion: **keep**. The queuing score is defined from the ECN-marking probability (probNative), and Section 3 defines flow behaviour in terms of the ECN-marked congestion-rate. This makes ECN signalling visible and transparent, so the document analyses how ECN signalling relates to policing. It learns something new about ECN's role, so it is more than a plain use of CE marks. A reader browsing ECN would expect to find it.

## RFC9962 (2026) A Decentralized Locator/ID Separation Protocol Mapping System (LISP-Decent)

LISP, multicast → LISP

The document defines a decentralized LISP mapping system (LISP is about). Its push variant uses IP multicast groups and LISP overlay multicast as designed to find peers, so multicast is uses rather than about. The DNS pull variant uses DNS as a discovery substrate without changing it. SHA-256 is only used as the hash function, with no algorithm choice made for a protocol.

- remove **multicast** (uses): It uses IP multicast groups and overlay multicast replication as intended to carry Map-Registers, without extending or analysing multicast. Second opinion: **agrees**. The document is about a LISP mapping system. It uses IP multicast groups and LISP overlay multicast (RFC 8378) as designed to carry Map-Registers, and it says there are no LISP changes. It adds nothing to multicast itself and doesn't analyse it, so multicast is a use.

## RFC9963 (2026) Legacy RSASSA-PKCS1-v1_5 Code Points for TLS 1.3

TLS, RSA → TLS, RSA, SHA

The document extends TLS 1.3 with new SignatureScheme code points and negotiation rules, and chooses RSASSA-PKCS1-v1_5 with SHA-2 digests for client CertificateVerify. Under the algorithm-choice ruling, RSA is about and SHA is about too, because the code points name the hash algorithms (sha256/384/512). The other rejected tags stay rejected.

- add **SHA** (secondary): Each code point pairs RSASSA-PKCS1-v1_5 with a specific SHA-2 hash (SHA-256, SHA-384 or SHA-512), and the ruling counts that choice of algorithm as a subject. Quote (3. PKCS #1 v1.5 SignatureScheme Types): "signature algorithm using RSASSA- PKCS1-v1_5 [RFC8017] with the corresponding hash algorithm as defined in [SHS]"

## RFC9966 (2026) Bootstrapped TLS Authentication with Proof of Knowledge

TLS, EAP → TLS, EAP, ECDSA

The document profiles the TLS 1.3 handshake (EPSK, raw public key client auth) and defines its use with TEAP, including an EAP registry entry, so TLS and EAP stay. Under the algorithm-choice ruling, it mandates ECDSA for the bootstrap key and client authentication ("use ECDSA as defined in [NIST.FIPS.186-5]"), so ECDSA is added; elliptic curve is then implied.

- add **ECDSA** (secondary): The document chooses ECDSA for the BSK and for client authentication, which the algorithm-choice ruling counts as about. Quote (3. Bootstrapping in TLS 1.3): "use ECDSA as defined in [NIST.FIPS.186-5] for authentication"
- note: uses_also: RADIUS: possible quote error

## RFC9968 (2026) Report from the IAB Workshop on the Next Era of Network Management Operations (NEMOPS)

network management, YANG, NETCONF, workshop reports → network management, workshop reports

RFC 9968 is an IAB workshop report whose own subject is network management operations (follow-up to RFC 3535). Under the ruling on workshop reports, the protocols and models it reports on (YANG, NETCONF, RESTCONF, SNMP, telemetry, CoAP) are mentions, even though YANG and NETCONF are recurring themes. Only network management and workshop reports are about.

- remove **YANG** (mentions): YANG is a recurring theme reported on in the workshop, but the document as a whole is not about it; per the workshop-report ruling it is a mention. Second opinion: **agrees**. This is an IAB workshop report whose subject as a whole is network management. Under the ruling on workshop reports, YANG is a recurring theme but still only a mention, even though Section 4 says the discussion focused on it.
- remove **NETCONF** (mentions): NETCONF is one of the technologies the workshop reports on, not the subject of the report as a whole. Second opinion: **agrees**. NETCONF and RESTCONF are among the technologies the workshop assessed, but the report's own subject is network management operations. Under the workshop-report ruling, subjects reported on are mentions.

## RFC9969 (2026) Report from the IAB Workshop on AI-CONTROL

robots.txt, web → web, workshop reports

The document is an IAB workshop report on AI opt-out preference signalling for web content. Under the ruling on workshop reports, the surveyed attachment mechanisms (robots.txt, HTML, HTTP headers) are mentions even though robots.txt has its own section; the report itself, and its web-wide subject, are what it is about.

- remove **robots.txt** (mentions): robots.txt is one surveyed attachment mechanism with its own section in a workshop report, which the ruling treats as a mention; the report does not specify or update it. Second opinion: **agrees**. This is a workshop report whose subject as a whole is AI opt-out preference signalling. robots.txt is one surveyed attachment mechanism (Section 2.3.1), and the ruling treats a listed subject as a mention even when it has its own section or recurs. The report doesn't specify or update RFC 9309. It only lists extending robots.txt as one possible work item.
- add **workshop reports** (primary): The document is itself a report from an IAB workshop, which is the subject of the whole document under the ruling. Quote (Abstract): "This report summarizes its significant points of discussion and identifies topics that may warrant further consideration and work."
- note: flag: removes robots.txt, the tagger's primary tag

## RFC9998 (2026) Report from the IAB/W3C Workshop on Age-Based Restrictions on Content Access

privacy, internet architecture, authorization, terminology → internet architecture, authorization, workshop reports

The document is a workshop report whose own subject is the architecture of age-based access control (roles, enforcement locations, risks). Privacy and vocabulary are themes within the report, so under the workshop-report ruling they are mentions. The report itself belongs under workshop reports.

- remove **privacy** (mentions): Privacy is a recurring theme the workshop covered, but the report as a whole is not about privacy; under the workshop-report ruling it is a mention. Second opinion: **agrees**. The report is about age-based access restrictions. Privacy is a recurring theme with its own section (3.4) and appendix lists, but the workshop-report ruling makes themes in a workshop report mentions.
- remove **terminology** (mentions): The vocabulary section is one theme of the workshop; the report is not a glossary document. Second opinion: **agrees**. Section 3.3 lists working definitions of age assurance, verification, estimation, inference and gating. That is one theme among several in a workshop report, not a glossary or terminology document, so it is a mention.
- add **workshop reports** (primary): The document is itself an IAB/W3C workshop report, so the tag applies to it as a whole. Quote (Abstract): "this document is a report on the proceedings of the workshop."
- note: flag: removes privacy, the tagger's primary tag

## RFC10004 (2026) Certificate Management over CMS (CMC): Compliance Requirements

PKI, CMS → PKI, CMS, AES, PBKDF2, RSA

The document is CMC's compliance profile, so PKI and CMS stay about. Section 5.1 chooses the algorithms CMC entities must support (AES/AES-GCM, RSA, PBKDF2, with SHA-256 replacing SHA-1), and the algorithm-choice ruling makes those about. HTTP is only the mandatory transport defined in RFC 10003, and X.509 is not profiled.

- add **AES** (secondary): The document chooses AES content encryption, AES-GCM and AES key wrap for CMC, which the ruling on algorithm choice makes about AES. Quote (5.1. Cryptographic Algorithm Requirements): "All entities MUST support AES-GCM (Galois/Counter Mode) as the authenticated content encryption algorithm for AuthEnvelopedData"
- add **PBKDF2** (secondary): The document chooses PBKDF2 as the key derivation function for PasswordRecipientInfo and for the Pop Link Witness keyGenAlgorithm. Quote (5.1. Cryptographic Algorithm Requirements): "PBKDF2 [PBKDF2] MAY be implemented for keyGenAlgorithm."
- add **RSA** (secondary): The document chooses RSA-SHA256 for signatures and RSA for key transport, which makes it about RSA under the algorithm-choice ruling. Quote (5.1. Cryptographic Algorithm Requirements): "All entities MUST support RSA as a key transport algorithm for EnvelopedData and AuthEnvelopedData"

## RFC10006 (2026) Automatic SIP Trunking and Peering

SPEERMINT, YANG, WebFinger → SPEERMINT, YANG

The RFC defines a framework and a YANG module for automating SIP trunk peering. It fetches the capability document over HTTPS with OAuth and optionally discovers it with WebFinger. WebFinger is used as designed, with only a link relation from another RFC, so it is uses. SPEERMINT and YANG stay as about.

- remove **WebFinger** (uses): WebFinger is used as designed to discover the capability server URL, using a link relation defined elsewhere (RFC 9409). Nothing about WebFinger is extended or analysed. Second opinion: **agrees**. WebFinger is used as designed in Section 4.5 as one optional way to discover the capability server URL, with a link relation defined in RFC 9409. The document doesn't extend, profile or analyse WebFinger, so it only uses it.

