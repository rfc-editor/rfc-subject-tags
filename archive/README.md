# Archive

Superseded working material, kept for provenance. Nothing here is part of the build, and
nothing in the repository reads these files.

Files are stored **verbatim**, exactly as they were when captured. Their contents are not
corrected or brought up to date, so they may describe an older design, use names that have
since changed, or refer to documents that are not in this repository.

## robert-taxonomy-2026-09-01.yaml

An earlier design of the tag vocabulary, captured 1 September 2026. It is in two parts —
`categories`, a browse-only first-level classification never assigned to an RFC, and `tags`,
at most two levels deep, each carrying `aliases`, classifier `match` regexes and working
group `groups`. The current system in `taxonomy.yaml` differs: it has no browse-only layer,
every level is assignable, and it reaches four levels.

It is cited as the `source` of every row in `alias-candidates.csv`, which is where the alias
candidates held for review came from.

## rule-engine-to-model-tag-changes.txt

Every RFC whose tags differ between the rule engine and the model tagger, as the evidence for
replacing one with the other: 6,038 of 9,871 RFCs, one line each, with the tags removed, added
and unchanged. Both sides were built from the same `rfcs.json` (9,871 RFCs, through RFC 10097,
index refreshed 30 November 2026): the rule engine's from `engine.py` on main at 4912209, the
model's from the committed `rfc-tags.json` at f349687. First captured 18 December 2026 (6,193
RFCs, `rfc-tags.json` at 26a496f) and captured again on 21 December 2026 as reviews were applied
to the branch, so that it shows the tags proposed for main: after the two relations reviews
(6,050 RFCs, at e5e2b94), and after the review `reviews/2026-12-21-security-of-one-protocol`
(6,038 RFCs). Later reviews and newly tagged RFCs are not reflected in it.
