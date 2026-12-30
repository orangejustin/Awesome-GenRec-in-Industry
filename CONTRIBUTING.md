# Contributing

Thanks for helping. Accuracy comes before size here: every entry needs a source a reader can open, and every number must appear in that source. New work from the last few months is the most useful contribution.

## Add an entry

1. Pick the file in [`data/`](data):
   - `tech_reports.yaml`: a company report on a system the authors say is online. Entries dated before 2025 are listed under Foundations automatically.
   - `papers.yaml`: any other paper.
   - `articles.yaml`: a blog post, talk or engineering write-up (English or Chinese).
   - `datasets.yaml`: a public dataset or benchmark.
   - `code.yaml`: an open-source implementation.
2. Copy an existing entry and fill in the fields below.
3. Run `pip install pyyaml && python scripts/check_sources.py && python scripts/render_readme.py`.
4. Open a pull request with the edited YAML and both READMEs.

The timeline picture in the READMEs is redrawn separately, after a batch of new reports: `pip install pillow && python scripts/render_timeline.py`. It needs the [Inter](https://rsms.me/inter/) font.

You can also open an issue with the **Add an entry** template and a maintainer will add it.

## Fields

| Field | Used in | Rule |
|---|---|---|
| `date` | reports, papers, articles | `YYYY-MM`, first public version |
| `scenario` | reports | one of `rec`, `search`, `ads`; decides which README table the entry lands in |
| `stage` | reports, papers | one of `tokenization`, `retrieval`, `pre-ranking`, `ranking`, `re-ranking`, `one-model`, `training-serving`, `search`, `ads` |
| `online` | reports | where it runs and how much traffic, in the authors' words |
| `gain` | reports | online metrics exactly as reported; say so when the abstract gives none |
| `official` | code | `true` only for code released by the authors or their organization |
| `limit` | any | optional: the main caveat a reader should know |

## What we do not accept

- Numbers that are not in the linked source.
- Links to paywalled copies or re-uploads when an original exists.
- Marketing pages with no technical content.
