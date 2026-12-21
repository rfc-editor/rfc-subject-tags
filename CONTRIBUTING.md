# Contributing

Three documents describe the system itself, and this one describes working on it:

- **[README.md](README.md)** — what the tags are for, the requirements R1–R21, and how search and
  subscription behave. Read this before proposing a vocabulary change.
- **[code.md](code.md)** — the corpus, the `taxonomy.yaml` schema, and how tags are assigned and changed.
- **[validation.md](validation.md)** — the checks the committed files must pass, and the current figures.

## Suggesting a tag without running anything

Open a [new subject tag issue](../../issues/new?template=new-subject-tag.yml). You do not need a
checkout. Say what the tag would cover and which RFCs should carry it; R9–R13 in README.md are the
tests a proposal is judged against.

## Setting up

There are two ways to get a working environment. Pick one — the commands in the next
section are identical either way.

### With the devcontainer

The repository ships a `.devcontainer/` definition, built from the `dev` target of the
`Dockerfile` at the root. Open your clone in an editor with Dev Containers support — in VS Code,
*Reopen in Container*; or use GitHub Codespaces — and you get a full working environment: Python
and PyYAML installed, git, a login shell, `sudo`, and the clone mounted as the working
directory. Files you create there are owned by you, not root.

The `Dockerfile`'s other target, `runtime`, is a minimal Python-plus-PyYAML image for scripted
runs with no human at the keyboard; the header of the file shows how to use it.

**Nothing else is needed: skip the virtual environment below.** If `requirements.txt` ever
changes, rebuild the container so the new dependency is installed.

### Without the devcontainer

You need Python 3 and the one third-party dependency. A virtual environment keeps it off your
system Python:

```
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

`.venv/` is gitignored.

## Running it locally

```
python3 tagger.py --no-model    # validates the taxonomy, brings rfc-tags.json up to date; calls no model
python3 regen.py                # writes rfc-tags.csv and rfc-tags.html, refreshes stats and figures
```

Nothing is fetched and no model is called: every input is committed. `taxonomy.yaml` and
`assignments.yaml` are edited by hand; `rfcs.json` is the corpus metadata the record covers;
`rfc-tags.json` is the record, every assignment and its reasoning. `rfc-tags.csv` and
`rfc-tags.html` are gitignored; open `rfc-tags.html` to see the page. CI renders the same page
from `main` and publishes it at <https://rfc-editor.github.io/rfc-subject-tags/>.

Two things change tags. Both need your own model access and a local copy of the RFC texts
(code.md, Assignment), except a rule review, which applies a fixed rule and needs neither:

- **Recorded reviews** change the tags of RFCs already tagged: a review is opened by a person, run
  once, and applied or declined by that person (code.md, Reviews). This is the normal way tags
  change.
- **`tagger.py`** tags newly published RFCs, after `make_corpus_from_index.py` refreshes
  `rfcs.json` from a freshly downloaded index. Its `--retag` and `--all` options are for recovery, not routine use.

Neither runs in CI. Either way the result reaches the repository as a pull request.

## Changing the taxonomy

`taxonomy.yaml` holds the vocabulary. The table under *Editing the file* in code.md says what to
change for each kind of edit. A tag's `desc` is what the model reads to decide whether the tag
applies, so write it to say what the tag covers. Editing a tag changes no RFC's tags by itself:
a new or changed tag reaches existing RFCs through a review over the documents it concerns, not
through `tagger.py --retag`.

**`regen.py` rewrites four tracked files in place:** the `stats` blocks in `taxonomy.yaml`, the
figures in `README.md` and `validation.md`, and the generated blocks in `code.md`. So:

1. start from a clean working tree;
2. make your change to `taxonomy.yaml`;
3. run `tagger.py --no-model` and `regen.py`;
4. review the *whole* diff, including `rfc-tags.json` and the rewritten files, and commit it
   together.

Every input is committed, so everything in that diff follows from your change.

## Before you open a pull request

```
python3 tagger.py --check    # rebuilding rfc-tags.json from the committed files does not change it, and its review changes match reviews/
python3 regen.py --check     # the committed figures and stats are current
```

CI runs these two on every pull request and fails if either does. `tagger.py --no-model` also
reports the untagged, unused and zero-topic counts; explain any RFC newly untagged, and any
unused or zero-topic count that is not 0.

Then work through the checks in validation.md. The diff of `rfc-tags.json` is the record of what
a change does to assignments: every RFC whose entry moves should be explainable. For a review,
its `report.md` is that explanation.

## Reviewing a pull request

The workflow checks and renders every pull request but does not deploy it: GitHub Pages serves
one live site per repository, so only `main` publishes. Instead it attaches the rendered site to
the run.

To look at the page a merge would publish: open the pull request's **Checks** tab, select the
**Build and publish** run, and download the **site-preview** artifact from the Artifacts section
at the bottom of the summary. Unzip it and open `index.html` in a browser — it is self-contained
and needs no server. The artifact is kept for the repository's artifact retention period, so
re-run the workflow if it has expired.

For a pull request that applies a review, read the review's `report.md`: every RFC whose tags
change, before and after, and why. The **Overlap** view is usually the fastest way to see whether
a tag is being assigned too freely.

## Licensing

Contributions are made under the BSD 3-Clause licence in [LICENSE](LICENSE). Note that
`browser_template.html` embeds three fonts under the SIL Open Font License 1.1; if you touch the
`@font-face` block, the notice above it must stay with the file, because `rfc-tags.html` is
distributed as a single self-contained page and that comment is its only carrier.
