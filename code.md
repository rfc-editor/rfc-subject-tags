# RFC Subject Tags — Code and Outputs

How the tag system is built: the input corpus, the taxonomy file, the tagger that assigns tags, the reviews that change them, the derivation of the served view, and every file the pipeline produces. Aims, requirements and semantics are in README.md; acceptance checks and figures are in validation.md.

## Files at a glance

### Normative (edit this)

| File | Contains |
|---|---|
| `assignments.yaml` | Hand assignments: one entry per RFC a person has corrected or confirmed — tags to add or remove, a reason, who and when. Applied after the model's assignment; a document with an entry is reviewed. Optional, for correcting one document; a class of documents is a review. Empty: the entries that corrected the former rule engine did not carry over |
| `tagging_instructions.md` | What the model is told: what a tag means, how to choose, and what to return. The taxonomy is appended to it at run time. Changing it changes what the tagger assigns to RFCs it tags afterwards, and no existing assignment |
| `gap_tidy_instructions.md` | What the model is told in the tidy step of tagging (see Tidying suggested tags), in one section per question: whether a "Name (ACRONYM)" suggestion's name only repeats a tag the RFC carries (duplicate-check), and whether a suggestion naming a tag the RFC does not carry is that tag (unassigned). Changing it changes only verdicts made afterwards |
| `gap-tidy/` | The tidy step's record, one `<date>.json` per day it ran (see Tidying suggested tags): each run's header and every verdict, with each judged suggestion's name and why verbatim. The build drops the suggestions whose verdict in force is `duplicate` and moves those judged `same` to the RFC's `review` notes |
| `reviews/` | Recorded reviews (see Reviews): one directory per review holding the concern, the instructions (and, for a rule review, the rule), what the review proposed for each RFC and what a person decided. `review.yaml` in each is written by a person; the rest by `review.py` |
| `review_instructions.md` | What the reviewing model is told about every model review (a rule review uses no model): what a tag means, to answer only the review's question, and what to return. Each review's own feedback and instructions, then the taxonomy, are appended to it |
| `review_relations.md` | The same for a relations review: the five relations (about, uses, mentions, wrong-meaning, implied), the rules that keep at least one tag, and what to return |
| `review_verify.md` | What the second reviewer is told by `review.py verify`: judge each removal a relations review proposes, and agree only when confident |
| `taxonomy.yaml` | Every tag with its parent, kind, description, decomposition and implied topics. Each entry also carries a generated `stats` block (see below) that `regen.py` rewrites and curators do not edit |

### Code

| File | Purpose |
|---|---|
| `tagger.py` | Has a model read each RFC with the taxonomy and choose its tags with reasons; applies the hand assignments; writes `rfc-tags.json`. Needs the `claude` command-line program and the RFC texts (see Assignment). `--no-model` calls no model; `--check` writes nothing and fails if rebuilding `rfc-tags.json` from the committed files would change it, or if a review change it records is not what applying that review gives (see Reviews) |
| `review.py` | Runs a recorded review: a model re-reads each RFC in the review's scope against its instructions and proposes tags to remove or add, or, for a rule review, a fixed rule proposes tags to remove; a person then applies the result to `rfc-tags.json`, declines it, or later reverts it (see Reviews) |
| `engine.py` | Reads and validates `taxonomy.yaml` and `assignments.yaml`; derives paths and the two-axis view. Used by `tagger.py` and `regen.py` |
| `make_corpus_from_index.py` | Builds `rfcs.json` (one record per line) from the RFC Editor's `rfc-index.xml`, which it downloads fresh unless given `--no-fetch`; prints the index's date, size and RFC count. Run by a curator before tagging newly published RFCs |
| `make_corpus_from_local.py` | Builds `rfcs.json` from a directory of per-RFC metadata files instead |
| `regen.py` | Regenerates the generated files, assigns missing `uuid`s and regenerates `slug`s, writes those and the `stats` blocks into `taxonomy.yaml`, and refreshes the figures in validation.md and README.md and the generated blocks in this file. `--check` writes nothing and fails if any of them is not current |
| `tag_candidates.py` | Harvests names that RFC titles introduce beside their expansion and that no tag makes reachable — candidates for absorbed technologies (R10); judges nothing. Written for the former rule engine; now an optional local tool that CI does not run. The model's `gaps` in `rfc-tags.json` are the main source of candidate tags. `tagger.py` drops at build a gap whose name is the name of a tag the RFC carries, and a "Name (ACRONYM)" gap that its own tidy step judged to repeat a carried tag, and moves to the RFC's `review` notes a gap the tidy step judged to be an existing tag the RFC does not carry (see Tidying suggested tags; `gap-tidy/` keeps the verdicts and the gaps verbatim); every other gap is kept as a suggestion |
| `browser_template.html` | The review page (five views: Vocabulary, Co-occurrence, Lifespan, Overlap, All RFCs) with its data removed; `regen.py` embeds the current data to produce `rfc-tags.html`. Fonts are embedded so the page works offline |

### Generated (never edit by hand)

`rfc-tags.json` and `rfcs.json` are tracked. `rfc-tags.json` is the record of every assignment
and the reasoning for it; `rfcs.json` is the corpus metadata the record covers. Nothing automated
rewrites either: they change only by commits reviewed in pull requests. The rest are gitignored
and produced by a local run in the working directory. CI renders the page from the committed
files and publishes it, with the data files, to GitHub Pages on every push to `main`:

| Artifact | Published at |
|---|---|
| `rfc-tags.html` | <https://rfc-editor.github.io/rfc-subject-tags/> |
| `rfc-tags.json` | <https://rfc-editor.github.io/rfc-subject-tags/rfc-tags.json> |
| `rfc-tags.csv` | <https://rfc-editor.github.io/rfc-subject-tags/rfc-tags.csv> |
| `rfcs.json` | <https://rfc-editor.github.io/rfc-subject-tags/rfcs.json> |

Every input is committed, so the published page, the figures in README.md and validation.md, the
generated blocks in this file and the `stats` in `taxonomy.yaml` all describe the same state, and
change only when a commit changes an input. CI fetches nothing, assigns nothing and calls no
model: it runs `tagger.py --check` and `regen.py --check`, renders the page, and publishes it (on
a pull request it attaches the rendered site to the run instead; see CONTRIBUTING.md).

| File | Contents |
|---|---|
| `rfcs.json` | Corpus metadata, one record per RFC — the RFCs the record covers, built from the index by `make_corpus_from_index.py`. Tracked: a curator refreshes it when tagging newly published RFCs and commits it with their tags |
| `rfc-tags.json` | Per RFC, keyed `RFCn` in number order: `title`, `year`; `summary` (the model's one sentence on what the document is); `tags` (ids); `reasons` (per tag: `role` `primary` or `secondary`, `why`, a `quote` from the document and its `section`; for a hand assignment `role` is `hand` with `why`, `by` and `date`, and a tag both chose carries the model's fields plus a `hand` object); `rejected` (tags the model considered and decided against, each with `why`); `gaps` (subjects the model found no tag for; the build drops a gap whose name is the name of a tag the RFC carries, and a "Name (ACRONYM)" gap that the tagger's LLM tidy step judged a duplicate of a carried tag, and moves to `review` a gap the tidy step judged to be an existing tag the RFC does not carry (see Tidying suggested tags; the verdicts and the gaps are kept in `gap-tidy/`); every other gap is kept as a suggestion); `uses`, present only when an applied relations review recorded what the document uses (each a technology tag `id` the document uses as designed without being about it, the reviewer's `why`, a `quote` for one the reviewer found beyond the tags the tagger considered, and the `review` that recorded it; see Relations reviews; not IANA, which nearly every RFC uses); `review` (what a person should check, as sentences; empty if nothing); `reviewed` (true when `assignments.yaml` has an entry); full `paths` (R4) as arrays of ids; `technology` / `topic` coordinates for the served view; and `tagged` (the `model`, `date` and `prompt` hash of the run, its `notes`, the `tags` the model chose before hand assignments, and its reasoning for any that were `removed`; and `reviews`, present when a recorded review changed the result: per review its `id`, `date`, `by`, `why`, the tags `added`, and the tags `removed` with the tagger's reasoning and the review's `review_why`; for a relations review applied in parts, one entry per part, with its `relations`), or null if the model has not tagged the RFC. A tag a review added has `review` (the review's id) in its `reasons` entry |
| `rfc-tags.csv` | The same table for spreadsheet use; list fields are `;`-separated, paths `|`-separated with ids joined by ` / ` |
| `tag-candidates.json` | Output of `tag_candidates.py`, local only: candidate names by tag, most-seen first, with example RFCs |
| `rfc-tags.html` | Self-contained review page. **Vocabulary**: the tree with corpus count and notifications-per-year (since 2021) per tag, search, technology/topic filter, multi-select with AND/OR and the matching RFCs. **Co-occurrence**: tag pairs sharing RFCs. **Lifespan**: each tag's first-to-last year, live or dormant. **Overlap**: Jaccard and one-way overlap flags for redundant or nested pairs. **All RFCs**: look-up with tags and served technology/topic coordinates |

### Running it

From the committed files, with no network and no model:

```
pip install -r requirements.txt     # PyYAML, the only dependency
python3 tagger.py --no-model        # brings rfc-tags.json up to date with taxonomy.yaml and assignments.yaml
python3 regen.py                    # rfc-tags.csv, rfc-tags.html, stats and document figures
python3 tagger.py --check           # what CI runs: rfc-tags.json is what the committed files produce, and its review changes are what reviews/ records
python3 regen.py --check            # what CI runs: the committed figures and stats are current
```

Run the first two after any edit to `taxonomy.yaml`, `assignments.yaml` or the code, and commit
what they change with it.

Tagging newly published RFCs, which needs model access and the RFC texts (see Assignment):

```
python3 make_corpus_from_index.py   # downloads a fresh rfc-index.xml and rewrites rfcs.json
python3 tagger.py                   # tags the RFCs that rfc-tags.json has no result for, then tidies their suggestions that name existing tags
python3 regen.py
```

Commit `rfcs.json`, `rfc-tags.json`, the new or extended `gap-tidy/<date>.json` and the
regenerated figures together. Changing the tags of RFCs already tagged is a review
(see Reviews).

Every step reads and writes in the working directory. Then run the checks in validation.md.

## Corpus

### Record format

One record per published RFC:

| Field | Notes |
|---|---|
| `id` | `RFC9000` |
| `title` | |
| `year`, `month` | |
| `day` | Present only when the source records a day of month — see below |
| `keywords` | Author keywords |
| `abstract` | |
| `wg` | Producing working group, lower-cased; absent for non-WG streams |
| `stream`, `status` | Informational only |

### Sources

- The rfc-editor.org index (`rfc-index.xml`), parsed to `rfcs.json` by `make_corpus_from_index.py`. The committed `rfcs.json` comes from here. <!-- generated:coverage -->Coverage: 9,871 RFCs; 7,278 with a working group; 7,460 with keywords; 9,164 with abstracts.<!-- /generated -->
- A local directory of per-RFC `.json` files, via `make_corpus_from_local.py`, for local experiments; do not commit its output in place of the index's. It expects one file per RFC, named `rfcNNNN.json`; the script defaults to `~/Data/RFCs` and takes the directory as its first argument. Field names vary between sources, so the script's `FIELD_MAP` is configurable — for example, the producing group may be under `source` rather than `wg`.

### The `day` assumption

In the rfc-editor index only the April 1st series carries a day of month: 71 documents, 63 dated exactly 1 April and the rest adjacent-day entries of the same series. Nothing in the pipeline depends on it now: whether a document is humorous is the model's judgement from the text (the former rule engine used the presence of `day` as its humor test).

## The taxonomy file

`taxonomy.yaml` has two top-level keys: `version` and `tags`, a list in tree order. Version 2.0.0 removed what only the former rule engine read: the `engine` parameter block and the per-tag `match`, `match_title_only`, `groups`, `streams`, `yields_to`, `documents` and `max_year` fields. Everything known about a tag is in its one entry.

### Tag entry

```yaml
- id: DKIM                       # written as the documents write it; unique case-insensitively
  uuid: 5b3c8f2e-...             # generated once by regen.py; never changes, even when the id is renamed
  slug: dkim                     # generated by regen.py from the id (Django slugify); URL-safe form
  parent: email-authentication   # omitted for roots
  kind: technology               # or topic; roots must be topic
  desc: DKIM (DomainKeys Identified Mail)   # the model reads this: it defines the tag's scope
```

Optional fields:

| Field | Meaning |
|---|---|
| `uuid` | **Generated, permanent.** A version-4 UUID assigned by `regen.py` to any tag that lacks one, and then never changed. It is the tag's identity across renames: rename the `id`, keep the `uuid`. Unique. |
| `slug` | **Generated, derived.** Django's `slugify` applied to the id (`HTTP/2` → `http2`, `.onion` → `onion`, `congestion control` → `congestion-control`), with each `+` first written as `p` (`WHOIS++` → `whoispp`, `TACACS+` → `tacacsp`, as C++ is written cpp), and any remaining repeat deduplicated in file order with `-2`, `-3`. Regenerated on every run, so it follows a rename. The loader rejects a slug that differs from what it would generate. |
| `implies` | Topics this technology entails by purpose (R20), added in the served view |
| `decomposes_to` | For the six composite topics: the topics they split into in the served view |
| `stats` | **Generated.** `direct`, `total`, `first_year`, `last_year`, and for served topics `served`. Rewritten by `regen.py`; the browser's lifetime view reads `first_year`/`last_year` |

Description convention: the correct-case name, the expansion in parentheses for acronyms, then the scope, with no repetition of the name or expansion. See README.md.

### Validation on load

`engine.Taxonomy` refuses a file that has:

- an id outside the allowed form — letters, digits, single spaces and `. _ / + -`, none leading or trailing, ASCII only — or containing the path separator ` / `;
- two ids that would be confused with each other: the same after case-folding, Unicode normalisation and whitespace collapsing;
- a parent, `implies` or `decomposes_to` reference to a tag that does not exist (references are exact);
- a tag without a `uuid`, a `uuid` that is not version 4, or two tags sharing one; a `slug` that is not what `slugify` derives from the id (`regen.py` loads with `require_ids=False` to assign them, then re-loads strictly);
- a root that is not a topic, or a kind other than `technology`/`topic`;
- a path deeper than four levels;
- a catch-all name (`misc`, `other`, `general`).

### Identity of an id

Stored references and data files use ids exactly as written: `parent: IPv6` names the tag `IPv6` and nothing else. Uniqueness is stricter than that on purpose — two ids that differ only in case or spacing would be indistinguishable to a reader, so the loader refuses them — and that stricter test is also how user input is matched: `Taxonomy.lookup(text)` resolves `ipv6`, `Congestion  Control` or `http/2` to the stored id, or `None`. It is the one place case-insensitive matching happens; consumers matching user input should call it rather than compare strings themselves. The page's search applies the same folding.

The character rule exists because ids appear inside other formats: ` / ` joins the ids of a path in `rfc-tags.csv` and the page, `;` and ` | ` delimit lists in the CSV, and the page places ids in HTML text and attributes (which it escapes regardless).

### Editing the file

| To | Do |
|---|---|
| Add a technology | Add an entry with `parent`, `kind: technology` and `desc`. Its subject topic follows from its root automatically. No existing RFC gains the tag by itself: run a review over the documents it should apply to (see Reviews). |
| Add a topic | Add an entry with `kind: topic` and `desc`; add it to `implies` on technologies whose purpose it is. |
| Move a tag between axes | Change `kind` — one word. (Breaking once subscriptions exist; see README.md.) |
| Split a tag | Add children with `parent` set to it; keep the parent. |
| Rename a tag | Change `id` and every reference to it (`parent`, `implies`, `decomposes_to`); **keep the `uuid` line**. `rfc-tags.json` holds ids too: rename them there, or the documents are flagged as carrying a tag no longer in the taxonomy. Run `regen.py`: the slug follows the new id, the uuid does not change. A serving layer that keys on `uuid` needs no redirect; one that keys on `slug` should redirect the old slug. |

## Assignment

`tagger.py` assigns tags to newly published RFCs. A curator runs it locally and commits the result through a pull request; CI never runs it with a model. For each RFC it sends a model the instructions in `tagging_instructions.md`, the taxonomy (each tag's id, kind and description, as an indented tree) and the full text of the RFC, and gets back the tags the document is about, with the reasoning for each.

### What it needs

- **The model.** `tagger.py` runs the `claude` command-line program (Claude Code) once per RFC. Each person running the tagger installs it and signs in with their own account, or sets `ANTHROPIC_API_KEY`; the repository holds no credentials and CI calls no model. The model is `claude-sonnet-5-5` at medium effort, the combination the instructions were tested with; `--model` overrides it.
- **The RFC texts.** `rfcNNNN.txt` files in a local copy of the corpus, by default `~/Data/RFCs` (`--corpus` or `$RFC_CORPUS`). Keep the copy current with `rsync -av rsync.rfc-editor.org::rfcs ~/Data/RFCs`; do not fetch RFCs one by one over HTTP. An RFC with no text file is left untagged and listed at the end of the run.

### What a run does

1. **Chooses the RFCs.** By default, every RFC in `rfcs.json` for which `rfc-tags.json` holds no model result: after an index refresh, the newly published ones. `--limit N` stops after N. `--retag RFC9000 RFC9001` tags the named RFCs again and `--all` the whole corpus; both are for recovering from something very wrong, not for routine changes, which are reviews.
2. **Asks the model**, one RFC per fresh context, `--jobs` at a time (default 6). Text beyond 300,000 characters is cut off.
3. **Checks the answer.** A tag id the taxonomy does not have is dropped. Each quote is looked for in the text, ignoring page headers (in either the `December 2007` or the older `1/6/84` date form) and footers, line breaks, spacing, punctuation, citation markers (`[1]`, `[RFC4741]`, `[MPLS-ARCH, MPLS-BGP]`) and list bullets. A quote not found exactly still passes if at least 90% of it lines up with the text where it fits best (`QUOTE_MATCH`), which allows for a word the model shortened or left out; a quote that is empty, invented, reworded or pieced together from separate places falls short and is noted as a possible quote error. Both leave a note in `review`. `--no-model --recheck` repeats the quote check for every stored result, for use after the check itself changes.
4. **Applies hand assignments.** The RFC's entry in `assignments.yaml`, if any: `remove` tags are taken out, `add` tags put in.
5. **Tidies suggested tags** that name an existing tag (see Tidying suggested tags below), after a run that called the model.
6. **Derives** `paths`, `technology` and `topic` (below) and writes `rfc-tags.json`.

Steps 4 and 6 run for every RFC on every run, from what `rfc-tags.json` already holds; `--no-model` runs only those. A model result is therefore kept until someone asks for that RFC to be tagged again. Changing `tagging_instructions.md`, or a tag's description, does not by itself change any assignment: each entry records the hash of the prompt it was produced with (`tagged.prompt`). To bring existing documents in line with such a change, run a review over them, not a re-tag.

Results are saved in `.tagger-cache/` as they arrive, so an interrupted run resumes where it stopped. The run stops by itself after five consecutive failures (signed out, usage limit reached).

A run over the whole corpus sends every RFC's text to the model: budget for it. The first full run (9,836 RFCs, November 2026) reported $893, about $0.09 per RFC, and on a subscription took five 5-hour usage windows. Its results are the record; the exercise is not to be repeated routinely.

### Tidying suggested tags

The model often lists as a gap a tag that exists, because it doubted the tag existed. Tidying these is part of tagging; it is not a review, and is not listed in the Change log. The build drops a gap whose whole name is the name of a tag the RFC carries. Any other gap whose name names an existing tag (`named_tags`: the whole name, or X or Y of a name "X (Y)") is a candidate, in one of two classes:

- **duplicate-check**: a gap of the form "X (Y)" where X or Y is the name of a tag the RFC carries (`paren_tags`), for example "Internet Relay Chat (IRC)" on an RFC tagged `IRC`. Its name may only repeat the tag, or it may propose something more ("Fibre Channel (native fabric, FC-SW, FC-FS)" on an RFC tagged `fibre channel`). The question is about the name only: a suggestion is useful only as a proposed tag, so a subject or placement point raised only in its why does not keep it. Verdict `duplicate` (the name is the tag under another spelling: expansion, acronym, version, the working group's name for it) or `keep` (the name proposes a subject beyond the tag); when in doubt, keep. The build drops a gap whose verdict is `duplicate` while the RFC still carries the tag it names.
- **unassigned**: a gap naming an existing tag that the RFC does not carry, for example "IODEF (Incident Object Description Exchange Format)" on an RFC not tagged `IODEF`. The model may have missed the tag, or the name may share only an acronym with it (an old RFC's TIP or PCP). Verdict `same` (clearly the tag's subject, in the same meaning, and the RFC is about it), `different` (clearly a different subject sharing the name) or `unclear`; when in doubt, unclear. The build moves a gap judged `same` out of `gaps` into the RFC's `review` notes, as `<tag>: existing tag suggested but not assigned, as “<name>”. Why: <the model's why> Tidy step: <the judge's reason>`, while the RFC still lacks the tag; whether to add the tag is a curator's decision, made by a review. A `different` or `unclear` gap stays in `gaps`.

Every candidate needs a verdict of its class in `gap-tidy/`. After a run that called the model, `tagger.py` asks the model for a verdict on each candidate that has none, one case per fresh context, through the `claude` program as for tagging. The judge is given `gap_tidy_instructions.md`, which has one section per class, and the case: the question (its class); the RFC's title, abstract (from `rfcs.json`) and tags with their paths; the gap's name and why; and each matched tag's id, kind, path, description and children, with the RFC's reasoning for it (duplicate-check) or the tagger's reasoning for rejecting it, if it did (unassigned). It answers with a verdict and a one-sentence reason. The model is `claude-opus-5-5` at medium effort; `--judge-model` overrides it.

Verdicts take effect at once: they can drop suggestions or move them to the review notes, never change a tag. They are written as they arrive to `gap-tidy/<date>.json`: `runs`, a header per run that day (`run` number, `produced_by`, `model`, `effort`, `instructions`, `prompt_hash`, `cost`, `cases`, the count of each verdict of the classes judged, and the `rfcs` judged), and `verdicts`, per case the `rfc`, the gap's `gap_index`, the `gap` (name and why verbatim), the `matched_tags`, the `class`, the `verdict`, the `reason` and the `run` that made it. A dropped or moved gap is no longer in `gaps`, so this is its only verbatim copy, and the review note of a moved gap is rebuilt from it on every build. A later run on the same day is added to that day's file. The verdict in force for an RFC, gap name and class is the most recent, by file date and then run; earlier verdicts are not rewritten. The first verdicts (`2026-12-04.json` run 1, 131 duplicate-check cases) were made before the step was automatic, by Claude Opus sub-agents run from Claude Code in two passes, five judges then one consistency judge; `first_pass` keeps the first judge's verdict. Run 2 judged the first unassigned cases; run 3 judged again, under the name-only question, the 32 that run 1 had kept. `tagger.py --judge-gaps` judges only, without tagging, for recovery after a failed or interrupted run; with `--rejudge <verdict>` it also judges again the candidates whose verdict in force is that one, after a change to the instructions. `tagger.py --check` fails, listing them, while any candidate has no recorded verdict.

The Suggestions tab of the page lists what remains in `gaps`. A gap whose unassigned verdict is `unclear` is marked as possibly being the existing tag, with the judge's reason; the moved gaps appear on the Review tab under Existing tag suggested.

### What the tagger does not decide

The model's list is kept as given, in its order, apart from the checks above. In particular a tag may sit beside its own ancestor when the model judged the document to be about both. Nothing enforces R16: a document tagged `humor` beside other tags gets a review reason, not a correction; the correction is a rule review (see Reviews).

Every RFC's `review` list says what a person should check: the model has not tagged it; a possible quote error (the quote was not found in the text); the model left a tag's reasoning or quote as a placeholder ("placeholder", "x" or empty), or wrote reasoning that argues against the tag ("this id is invalid and must be dropped", often wrongly claiming the tag is not in the taxonomy), which happens because the model names a tag before writing its evidence and cannot take it back; the text was cut; the model chose a tag that does not exist, or one since removed from the taxonomy; the result has no tags, no topic (R8) or `humor` beside other tags (R16); the model suggested as a new tag an existing tag it did not assign (see Tidying suggested tags); or it shares no tag, counting ancestors, with the RFC that obsoletes it or that it obsoletes. An empty list does not mean the assignment is right.

`closure(tags)` expands tags to their root-anchored paths, which appear as `paths` in `rfc-tags.json` (R4).

## Reviews

Recorded reviews are how tags change. A change to the model's tags for a class of documents, whether prompted by feedback, a new tag or a changed description, is made through a review, not by editing `rfc-tags.json`, re-tagging, or adding hand assignments. A person starts a review, runs it once (again only if its instructions prove wrong), and decides what to do with the result; no build runs one. The review keeps the feedback, the instructions it ran with, every RFC it looked at, what it proposed for each and why, and what a person decided, so anyone can see why a document's tags changed and the review can be run again with amended instructions.

1. **Open it.** `python3 review.py new <slug> --by <name>` writes `reviews/<date>-<slug>/review.yaml`. Fill in `title` (the concern), `feedback` (what was reported, by whom or where, about which RFC), `instructions` (what the reviewer is to check and do in each case, which tags it may remove or add, and that it changes nothing else), and `scope`: RFCs carrying any of `tags` directly, the RFCs listed in `rfcs`, and the RFCs earlier `reviews` covered. `python3 review.py scope <review>` lists them. Write instructions for the class of documents the feedback is an example of, not for the one document reported.
2. **Run it.** `python3 review.py run <review>` asks the model about each RFC in scope (a rule review applies its rule instead; see Rule reviews below), one fresh context per RFC (a sub-agent: the `claude` program, as for the tagger), given `review_instructions.md`, the review's feedback and instructions, the taxonomy, the RFC's current tags with their reasoning, and its full text. It returns `keep` or `change`, its reasoning, and tags to remove and to add, each added tag with a quote checked against the text as the tagger's are. A tag the RFC does not carry cannot be removed and one not in the taxonomy cannot be added; either leaves a note, as does a tag proposed twice (taken once), one proposed for both removal and addition (no change), and one an earlier review removed (not added again). A removal has no quote to check, so one that takes off a tag the tagger chose as primary is flagged with a note for the person deciding, and the report lists the flagged RFCs above the proposed changes. A flag blocks nothing. A rule review is not flagged, since its removals follow from the rule. The results go to `results.json` and, for reading, `report.md`. The model and effort default to the tagger's; `review.yaml` may set `model` and `effort`. `--only RFCn ...` runs part of the scope, for a trial; `--limit N` asks about at most N RFCs, for a batch. Each answer is saved in `.tagger-cache/review-<id>/` as it arrives, so a run that stops (a usage limit, five failures in a row, or `--limit`) loses nothing: a later run under the same prompt asks only about the RFCs not yet answered, and `results.json` is rebuilt from every answer so far.
3. **Amend and run again** if the report shows the instructions were wrong or unclear: edit `instructions` and run again. The earlier results are kept as `results-<hash>.json`, and every RFC is asked again.
4. **Decide.** The person running the review reads `report.md` and either applies it, `python3 review.py apply <review> --by <name>` (all proposed changes; `--only` or `--except RFCn ...` to take some, `--note` to say why), or declines it, `python3 review.py decline <review> --by <name> --note <why>`. The decision goes to `decision.yaml` and into `report.md`. Run `regen.py` afterwards for the stats and figures.
5. **Commit** the review directory, the changed `rfc-tags.json` and the regenerated files together, on a branch, through a pull request like any other change. The report is the PR's evidence: every RFC whose tags change, before and after, and why.

Applying a review changes the model's results as stored in `rfc-tags.json`, and nothing else: `assignments.yaml` is not touched and the RFCs are not marked reviewed. A tag the review removed leaves the entry's `tags`; the tagger's reasoning for it, with the review's, is kept in `tagged.reviews`. A tag it added carries the review's id in its `reasons` entry (`review`). An RFC whose tags have changed since the review ran is skipped and named. `python3 review.py revert <review> --by <name> --note <why>` undoes an applied review in every RFC that still carries its changes; revert, amend and run again to replace an applied review's results. Reviews are undone in the reverse of the order they were applied: revert refuses, changing nothing and naming the RFCs and the later reviews, while a review applied after it (after its first part, for a relations review) has changed any of the same RFCs. `tagger.py` fails if an entry lists the same tag twice.

`tagger.py --check`, which CI runs, holds the review record to `reviews/` (`review.audit`). Every review an entry names (in `tagged.reviews`, on a tag a review added, in `uses`) must be a directory in `reviews/` whose `decision.yaml` has the RFC applied, for those relations, and not reverted; every RFC `decision.yaml` has applied must carry the change; and the change must be what applying the review gives now. For that it undoes the recorded changes to recover the model's own tags, then replays each applied part with the code `apply` uses (`effective`, `before_of`, `amend`): from `results.json`, with `verify.json` and `supersedes` for a relations review, on the tags the review saw, in the order the entry records. A tag added, a reason or quote edited, a removal undone, `uses` edited, a review id with no directory, a `decision.yaml` edited by hand, a `results.json`, `verify.json` or `review.yaml` changed after applying, or a review directory deleted all fail it, naming the review and the first RFCs. It cannot check the model's own result (its tags for an RFC no review has touched, reasons, quotes, `rejected`, `gaps`, `notes`): nothing outside `rfc-tags.json` records it, so a hand edit there shows only in the pull request's diff, where any change to an existing RFC's model result that is not a `--retag` is to be refused. Which reviews superseded a relations review when a part of it was applied is taken from that part's `superseded_by` in `decision.yaml`, which `apply` records. A part applied before that was recorded is replayed with the superseding reviews that had been `opened` by the day it was applied and had not been declined or reverted before that day.

Re-tagging an RFC with `tagger.py` replaces its whole result, including changes reviews made to it; the tagger names such RFCs when it starts. If the review's concern still applies, fix the class in `tagging_instructions.md` or the tag's description as well, or run the review again over the re-tagged RFCs (`scope: reviews: [<id>]`).

### Relations reviews

A relations review (`method: relations`; `review.py new <slug> --by <name> --relations` writes the template) asks a wider question than a model review: not whether one concern applies, but how the document relates to every tag the tagger considered. The reviewer is given `review_relations.md` instead of `review_instructions.md`, and the message also lists the tags the tagger rejected with its reasons. For each tag the RFC carries and each tag the tagger rejected it gives exactly one relation, with a one-sentence reason:

| Relation | Meaning | Carried tag | Rejected tag |
|---|---|---|---|
| `about` | the document is about the subject | kept | added, with a quote checked against the text |
| `uses` | the document uses the technology as designed, without being about it | removed | stays rejected |
| `mentions` | named or cited in passing | removed | stays rejected |
| `wrong-meaning` | the word matches but the tag means something else | removed | stays rejected |
| `implied` | an ancestor of a carried tag, adding nothing beyond it | kept | stays rejected |

What decides between `about` and `uses` for the review in hand is in its `instructions`. The reviewer also lists, as `uses_also`, up to eight further technology tags the document substantially uses, each with a quote checked against the text. The `uses` judgements and `uses_also` together record what each document uses, for a later class of "uses" tags.

`check` turns the judgements into the same `remove` / `add` / `before` / `after` a model review produces, and keeps the judgements and further uses beside them in `results.json`. It notes, and the report flags: a carried or rejected tag left unjudged (which changes nothing); an added tag whose quote is not found; the removal of the tagger's primary tag; and an RFC every one of whose tags would be removed with nothing added, where it keeps the strongest (the primary, then `uses` before `mentions` before `wrong-meaning`) so that a review does not leave the RFC with no tags; a person decides. A tag an earlier review removed is not added again. The scope may be `all: true`, every RFC the model has tagged, with `exclude_tags` to leave out RFCs carrying any of the tags listed.

`python3 review.py verify <review>` gets a second opinion on every removal the review proposes: one fresh context for each RFC that loses a tag, given `review_verify.md`, the review's feedback and instructions, the taxonomy, the RFC's tags, the removals with the first reviewer's relation and reason, and the full text. It asks whether a reader of that subject's page would want the RFC there, checks for roles reversed in "X over Y" documents and for documents that do more with X than use it, and agrees only when confident, so a doubtful removal is kept. Its answers go to `verify.json`, saved as they arrive and resumed as for `run` (`--limit`, `--only`); an answer is reused only while the RFC's proposed removals are unchanged. The report gives the share agreed and changes.md marks each removal with the second opinion.

For a relations review `report.md` is a summary: how many RFCs gain or lose a tag, the share of each relation on carried and on rejected tags, the tags most often removed, added and recorded as used, and the flagged RFCs. Every proposed change is in `changes.md`. The report also gives what applying it would change.

A relations review is applied by relation, so that its kinds of change can be decided and reviewed separately: `python3 review.py apply <review> --by <name> --relations <relation> ...`, from `about` (adds the rejected tags judged about), `uses`, `mentions` and `wrong-meaning` (remove the carried tags so judged). It applies only removals the second opinion agreed with, and refuses to apply removals until every RFC with removals has one. Applying `uses` also records, in the RFC's `uses` field in `rfc-tags.json`, every tag the review found the document uses: the carried tags removed as uses, the rejected tags judged uses, and the further uses (not IANA). It is recorded for every RFC the review covers, whether or not its tags change. A review may be applied in parts, one set of relations at a time, and a relation cannot be applied twice; each part checks that an RFC's tags are as the review and its earlier parts left them, and skips and names an RFC whose tags have changed. `--only` and `--except` work as for other reviews. `revert` undoes every part, and the uses recorded, at once.

A later relations review may replace an earlier one for some RFCs: `supersedes: [<earlier review>]` in its `review.yaml` means that applying the earlier review leaves out every RFC in the later one's scope, which the later review applies instead. This holds while the later review is open or applied, so that the earlier one can be applied first; once the later review is declined or reverted it replaces nothing, and applying the earlier review covers those RFCs again. Use it to ask again about the RFCs an amended rule touches without running the whole earlier review again. The Change log tab shows, for a relations review, what applying it changes rather than every proposal.

### Rule reviews

A rule review is a recorded review that applies a fixed rule instead of asking a model. Use one for a mechanical change that follows from a requirement or a decided rule and needs no reading of the documents: the first is R16, every RFC tagged `humor` carries `humor` and nothing else. The change is recorded as a model review's is, so it can itself be reviewed, run again with an amended rule, and undone.

`python3 review.py new <slug> --by <name> --rule` writes the template. `review.yaml` has the same fields as a model review's, plus `method: rule` and a `rule` block:

```yaml
method: rule            # absent or `model`: a model review
instructions: |
  The rule in words and why, citing the requirement (e.g. R16).
rule:
  keep_only: [humor]    # remove every tag except these
  # remove: [tag, ...]  # remove these tags
scope:
  tags: [humor]
```

`instructions` is still required: it is the human statement of the rule, recorded and shown in the report, and sent to no model. The rule needs `keep_only`, `remove` or both; every tag it names must exist in the taxonomy, and any other key is an error. `model` and `effort` are an error with `method: rule`. For each RFC in scope the review removes the tags not in `keep_only` and the tags in `remove` that the RFC carries, and gives the rule as the reason (for example "Rule keep_only [humor]: removes ARPANET, internet architecture."). A rule cannot add a tag: an added tag needs evidence from the document, which only a model review or a person provides.

`run` needs no model, no corpus text and no `claude` program, and costs nothing; `results.json` records `method: rule`, the rule and `model: null`, and `report.md` says the review ran by rule and shows it. Everything else is as for a model review: the same files, the same decision, `apply`, `decline` and `revert`, and the same checks (an RFC whose tags changed since the run is skipped and named). Amending the rule works like amending instructions: the recorded hash covers the feedback, the instructions and the rule, so `apply` refuses until the review is run again, and the earlier results are kept as `results-<hash>.json`.

## Recording a hand assignment

A correction to one document can be recorded in `assignments.yaml`. The mechanism is optional and the file is empty: the entries that corrected the former rule engine did not carry over.

```yaml
overrides:
  RFC3930:
    add: [internet architecture]
    reason: Title-specific essay on protocol design
    by: jd
    date: 2026-09-30
```

An entry may confirm the model's result with no `add` or `remove` at all; what matters is that the document has been looked at. The loader rejects an entry naming a tag that does not exist or lacking a reason. Run `tagger.py --no-model` to apply the change. When wrong assignments form a *class* of documents, the fix is a review (above), not a set of hand assignments.

The page's Review tab lists the documents with review reasons, filterable by reason, and the RFC card marks each tag as the model's primary or secondary subject or a hand assignment; the page reports, it does not edit `assignments.yaml`.

## Served view

`engine.Taxonomy.two_axis(tags)` turns leaf tags into technology × topic coordinates:

1. Take the closure of the leaf tags.
2. Send each tag to the axis its `kind` names. Roots are topics and closure always includes the root, so every document's subjects are the roots of its paths.
3. Replace composite topics by their `decomposes_to` targets.
4. Add each tag's `implies` topics (R20). Technologies imply the topic that is their purpose; a topic may imply another — the `cryptography` root implies `security`.

Nothing is decided by hand at this stage; editing `taxonomy.yaml` and running `tagger.py --no-model` re-derives the whole corpus.

### The composites

<!-- generated:composites -->
| Composite tag | Becomes |
|---|---|
| `DNS privacy` | `privacy` |
| `web security` | `security` |
| `email authentication` | `security` + `authentication` |
| `routing security` | `security` |
| `multicast security` | `multicast` + `security` |
| `operational security` | `security` + `network management` |
<!-- /generated -->

### Implication, by topic

<!-- generated:implies -->
| Topic | Implied by |
|---|---|
| `security` | DNSSEC, DANE, cookies, HSTS, token binding, STIR, SRTP, SFrame, RPKI, BGPsec, tcpcrypt, SEND, SAVI, TEEP, supply chain integrity, cryptography, OSCORE, EDHOC, firmware update, MUD |
| `authentication` | HTTP authentication, STIR, Kerberos, GSS-API, SASL, EAP, PANA, AAA, RADIUS, Diameter, TACACS+, SCIM, federated authentication, Ident, OTP, PAKE |
| `IoT` | TEEP, CoAP, OSCORE, SenML, SDF, 6LoWPAN, RPL, 6TiSCH, LPWAN, SCHC, EDHOC, firmware update, MUD |
| `multicast` | PIM, IGMP, MLD, MSDP, MOSPF, SSM, AMT, BIER, FLUTE, NORM, MVPN |
| `network management` | BMP, SNMP, MIB, AgentX, NETCONF, RESTCONF, YANG, syslog, I2RS, OVSDB |
| `IPv6 transition` | DNS64, NAT64, 6to4, Teredo, DS-Lite, MAP, 6rd, 464XLAT, happy eyeballs |
| `tunneling` | MASQUE, pseudowire, VXLAN, Geneve, GRE, IP-in-IP, L2TP |
| `congestion control` | ECN, AQM, CoDel, PIE, LEDBAT, PCN, ConEx |
| `performance measurement` | RMON, OWAMP, TWAMP, STAMP, LMAP, IPFIX, packet capture |
| `privacy` | DoH, DoT, oblivious DNS, MASQUE, oblivious HTTP, privacy pass |
| `internationalization` | IDN, EAI, UTF-8, Unicode, language tags, PRECIS |
| `QoS` | DetNet, RSVP, Diffserv, Intserv, NSIS, COPS |
| `IP mobility` | MANET, Mobile IPv4, Mobile IPv6, PMIPv6, NEMO, HIP |
| `compression` | ROHC, DEFLATE, gzip, Brotli, zstd, IPComp |
| `authorization` | OAuth, GNAP, XACML, ACE |
| `transport mapping` | DoH, DoT, HTTP/3 |
| `NAT traversal` | ICE, STUN, TURN |
| `time synchronization` | NTP, PTP, time zones |
| `storage` | NFS, iSCSI, RDMA |
| `service discovery` | DNS-SD, SLP |
| `reliable multicast` | FLUTE, NORM |
| `traffic engineering` | RSVP-TE, PCE |
| `routing architecture` | LISP, ILNP |
| `multihoming` | Shim6, HIP |
| `calendaring` | iCalendar, CalDAV |
| `OAM` | BFD |
| `header compression` | ROHC |
| `addressing` | SLAAC |
| `routing` | RPL |
<!-- /generated -->

The `implies` field is consulted over the ancestor closure, so `DKIM` inherits `security` through `email authentication`. Two things the tables do not show because closure supplies them: every tag under the `security` root reaches `security` without an `implies` entry, and a composite's technology context (`DNS` for `DNS privacy`) arrives as its ancestor.

## Regeneration

`regen.py` assigns a `uuid` to any tag without one, regenerates every `slug`, computes each tag's `stats` block, and writes all three back into `taxonomy.yaml`; renders `rfc-tags.csv`; builds `rfc-tags.html` by embedding into `browser_template.html` the tags (with `stats`, notification rate and lifetime), every RFC's row (leaf tags and served coordinates), and tag co-occurrence pairs; and refreshes the figures in validation.md and README.md and the generated blocks in this file. Run it after `tagger.py` or `review.py apply`, and after any change to the YAML.

Everything is read and written in the working directory. Four tracked files are rewritten **in place** — `taxonomy.yaml` (its `stats` blocks), `README.md` and `validation.md` (their figures) and this file (its generated blocks) — so run it on a clean working tree and commit the resulting diff with the change that caused it. Every input is committed, so the figures move only when a commit changes an input. `regen.py --check` writes nothing and fails if any figure, block or `stats` would change; CI runs it.
