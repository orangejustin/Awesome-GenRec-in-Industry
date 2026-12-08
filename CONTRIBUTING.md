# Contributing

Thanks for helping. This list values accuracy over size, so every entry needs a source a reader can open.

## Add an entry

1. Pick the file in [`data/`](data):
   - `tech_reports.yaml`: a company report on a system the authors say is online.
   - `papers.yaml`: any other paper.
   - `articles.yaml`: a blog post, talk or engineering write-up (English or Chinese).
   - `datasets.yaml`: a public dataset or benchmark.
   - `code.yaml`: an open-source implementation.
2. Copy an existing entry and fill in the fields below.
3. Run `pip install pyyaml && python scripts/check_sources.py && python scripts/render_readme.py`.
4. Open a pull request with the edited YAML and both READMEs.

You can also open an issue with the **Add an entry** template and a maintainer will add it.

## Fields

| Field | Used in | Rule |
|---|---|---|
| `date` | reports, papers, articles | `YYYY-MM`, first public version |
| `stage` | reports, papers | one of `tokenization`, `retrieval`, `pre-ranking`, `ranking`, `re-ranking`, `one-model`, `training-serving`, `search`, `ads` |
| `online` | reports | where it runs and how much traffic, in the authors' words |
| `gain` | reports | online metrics exactly as reported; say so when the abstract gives none |
| `official` | code | `true` only for code released by the authors or their organization |
| `limit` | any | optional: the main caveat a reader should know |

## What we do not accept

- Numbers that are not in the linked source.
- Links to paywalled copies or re-uploads when an original exists.
- Marketing pages with no technical content.
