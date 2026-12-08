<div align="center">

# Awesome GenRec in Industry

**English** | [简体中文](README.zh-CN.md)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Website](https://img.shields.io/badge/website-live-4f46e5.svg)](https://orangejustin.github.io/Awesome-GenRec-in-Industry/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

> Generative recommendation, search and ads as they actually ship: tech reports, papers, engineering articles, datasets and code, sorted by pipeline stage and checked against the source.

Most generative recommendation (GR) lists collect papers. This one starts from deployed systems. Every tech report entry says where it runs, what share of traffic it serves and what online gain the authors report, quoted from the report itself.

- **Browse it as a website:** [orangejustin.github.io/Awesome-GenRec-in-Industry](https://orangejustin.github.io/Awesome-GenRec-in-Industry/), with search, filters, a pipeline map and a timeline.
- **New to GR?** Read the [Start here](#start-here) table.
- **Building one?** Go to the [Directory](#directory) by pipeline stage.
- **Need data or code?** See [Datasets](#datasets) and [Open-source code](#open-source-code).

## Contents

- [Start here](#start-here)
- [The pipeline](#the-pipeline)
- [Industrial tech reports](#industrial-tech-reports)
- [Directory](#directory)
- [Engineering articles](#engineering-articles)
- [Datasets](#datasets)
- [Open-source code](#open-source-code)
- [Related lists](#related-lists)
- [How this list is curated](#how-this-list-is-curated)
- [Contributing](#contributing)

## Start here

| If you want to | Read |
|---|---|
| See generative retrieval in its first clear form | [TIGER](https://arxiv.org/abs/2305.05065) (Google, NeurIPS 2023) |
| See generative ranking at scale | [HSTU](https://arxiv.org/abs/2402.17152) (Meta, ICML 2024) |
| See one model replace the cascade | [OneRec Technical Report](https://arxiv.org/abs/2506.13695) (Kuaishou, 2025) |
| Run something today | [meta-recsys/generative-recommenders](https://github.com/meta-recsys/generative-recommenders), [MiniOneRec](https://github.com/AkaliKong/MiniOneRec) |

## The pipeline

Entries are tagged by the stage of the search, ads and recommendation pipeline they change.

| Stage | Question it answers |
|---|---|
| `tokenization` | How do items become tokens (Semantic IDs, RQ-VAE, text)? |
| `retrieval` | Can a model generate candidates instead of looking them up? |
| `pre-ranking` / `ranking` | Do generative or sequence models beat DLRMs on CTR and CVR? |
| `re-ranking` | Can the final list be generated as a whole? |
| `one-model` | Can one model replace the whole cascade? |
| `training-serving` | How is it trained and served within latency and cost limits? |
| `search` / `ads` | What changes when the product is search or ads, not feeds? |

## Industrial tech reports

Systems with online deployment reported by the authors. Gains are as stated in each report's abstract and are not comparable across companies.

<!-- BEGIN:tech_reports -->
| Date | System | Org | Stage | Online evidence | Reported gain | Code |
|---|---|---|---|---|---|---|
| 2025-12 | [RecGPT-V2](https://arxiv.org/abs/2512.14503) | Taobao | retrieval | Online A/B tests on Taobao | +2.98% CTR, +3.71% IPV, +2.19% TV, +11.46% NER | – |
| 2025-10 | [OneTrans](https://arxiv.org/abs/2510.26104) | ByteDance | ranking | Online A/B tests | +5.68% per-user GMV | – |
| 2025-10 | [OneRec-Think](https://arxiv.org/abs/2510.11639) | Kuaishou | one-model | Deployed on Kuaishou | App Stay Time +0.159% | [code](https://github.com/wangshy31/OneRec-Think) |
| 2025-08 | [OneRec-V2](https://arxiv.org/abs/2508.20900) | Kuaishou | one-model | Online A/B tests on Kuaishou | App Stay Time +0.467% / +0.741% | – |
| 2025-07 | [RecGPT](https://arxiv.org/abs/2507.22879) | Taobao | retrieval | Fully deployed on the Taobao App | No figure in abstract; more diversity for users, more exposure and conversions for merchants | – |
| 2025-07 | [RankMixer](https://arxiv.org/abs/2507.15551) | ByteDance | ranking | 1B dense-parameter model serving full traffic (recommendation and ads) | Active days +0.3%, in-app usage duration +1.08%; MFU 4.5% to 45% | – |
| 2025-06 | [OneRec](https://arxiv.org/abs/2506.13695) | Kuaishou | one-model | 25% of total QPS (Kuaishou, Kuaishou Lite) | App Stay Time +0.54% / +1.24%; OPEX 10.6% of the cascade | – |
| 2025-05 | [MTGR](https://arxiv.org/abs/2505.18654) | Meituan | ranking | Serving main traffic (food delivery) | Largest offline and online gain in nearly two years (no figure in abstract); 65x FLOPs per sample vs. DLRM | – |
| 2024-02 | [HSTU](https://arxiv.org/abs/2402.17152) | Meta | ranking | Deployed on multiple surfaces of a platform with billions of users | Online A/B +12.4% (1.5T-parameter model); up to +65.8% NDCG offline | [code](https://github.com/meta-recsys/generative-recommenders) |
<!-- END:tech_reports -->

## Directory

Papers that are not tech reports, by stage. See the full list in [`data/papers.yaml`](data/papers.yaml).

<!-- BEGIN:papers -->
| Date | Paper | Org | Venue | Stage | Note |
|---|---|---|---|---|---|
| 2024-09 | [HLLM: Enhancing Sequential Recommendations via Hierarchical Large Language Models for Item and User Modeling](https://arxiv.org/abs/2409.12740) | ByteDance | arXiv | retrieval | One LLM encodes item text, a second models the user sequence; online A/B gains reported without figures. |
| 2024-05 | [Learnable Item Tokenization for Generative Recommendation (LETTER)](https://arxiv.org/abs/2405.07314) | Academic | CIKM 2024 | tokenization | Learnable tokenizer that adds collaborative signals and code diversity to Semantic IDs. |
| 2023-05 | [Recommender Systems with Generative Retrieval (TIGER)](https://arxiv.org/abs/2305.05065) | Google | NeurIPS 2023 | tokenization | RQ-VAE Semantic IDs plus a seq2seq model that decodes the next item's ID. |
<!-- END:papers -->

## Engineering articles

Blog posts, talks and write-ups from teams that run GR in production, in English and Chinese.

<!-- BEGIN:articles -->
_No entries yet. [Add one](CONTRIBUTING.md)._
<!-- END:articles -->

## Datasets

<!-- BEGIN:datasets -->
| Dataset | Domain | Good for |
|---|---|---|
| [KuaiRand](https://github.com/chongminggao/KuaiRand) | Short video (Kuaishou) | Unbiased sequential recommendation; videos exposed at random |
| [KuaiRec](https://github.com/chongminggao/KuaiRec) | Short video (Kuaishou) | Fully observed user-item matrix for offline evaluation |
| [Tenrec](https://github.com/yuangh-x/2022-NIPS-Tenrec) | Multi-scenario feeds (Tencent) | Benchmarking across several recommendation tasks (NeurIPS 2022) |
| [MicroLens](https://github.com/westlake-repl/MicroLens) | Short video | Raw text, audio, image and video for multimodal Semantic IDs |
| [PixelRec](https://github.com/westlake-repl/PixelRec) | Content feeds | Large-scale multimodal recommendation with raw images |
| [Amazon Reviews 2023](https://github.com/hyp1231/AmazonReviews2023) | E-commerce | Processing scripts and BLaIR checkpoints for the most common GR benchmark data |
<!-- END:datasets -->

## Open-source code

✅ marks code released by the authors or their organization. Stars are refreshed weekly.

<!-- BEGIN:code -->
| Repo | Implements | Official | Stars |
|---|---|---|---|
| [meta-recsys/generative-recommenders](https://github.com/meta-recsys/generative-recommenders) | HSTU (Meta) | ✅ | 2041 |
| [AkaliKong/MiniOneRec](https://github.com/AkaliKong/MiniOneRec) | Minimal OneRec reproduction |  | 2006 |
| [Kuaishou-OneRec/OpenOneRec](https://github.com/Kuaishou-OneRec/OpenOneRec) | Open GR foundation model and benchmark (Kuaishou) | ✅ | 993 |
| [EdoardoBotta/RQ-VAE-Recommender](https://github.com/EdoardoBotta/RQ-VAE-Recommender) | TIGER (RQ-VAE Semantic IDs, generative retrieval) |  | 862 |
| [snap-research/GRID](https://github.com/snap-research/GRID) | GR framework with Semantic IDs (Snap) | ✅ | 775 |
| [bytedance/HLLM](https://github.com/bytedance/HLLM) | Hierarchical LLMs for item and user modeling (ByteDance) | ✅ | 621 |
| [wangshy31/OneRec-Think](https://github.com/wangshy31/OneRec-Think) | OneRec-Think | ✅ | 289 |
| [selous123/al_sid](https://github.com/selous123/al_sid) | FORGE: Semantic IDs for industrial generative retrieval (KDD 2026) | ✅ | 246 |
| [vllm-project/vllm-gr](https://github.com/vllm-project/vllm-gr) | Efficient inference for GR models | ✅ | 243 |
| [HonghuiBao2000/LETTER](https://github.com/HonghuiBao2000/LETTER) | Learnable item tokenization (CIKM 2024) | ✅ | 198 |
| [AMAP-ML/DreamX-Rec](https://github.com/AMAP-ML/DreamX-Rec) | DreamX-Rec series of GR models (Amap) | ✅ | 179 |
| [WestbrookLong/OneTrans_Pytorch](https://github.com/WestbrookLong/OneTrans_Pytorch) | OneTrans in PyTorch |  | 125 |
<!-- END:code -->

## Related lists

These lists cover neighbouring ground and are worth following. Stars as of December 2026.

- [Doragd/Algorithm-Practice-in-Industry](https://github.com/Doragd/Algorithm-Practice-in-Industry): industrial search, ads and recommendation articles, mostly in Chinese.
- [uestc-huangyw/Awesome-Generative-Recommendation](https://github.com/uestc-huangyw/Awesome-Generative-Recommendation): industry-focused GR papers.
- [WLiK/LLM4Rec-Awesome-Papers](https://github.com/WLiK/LLM4Rec-Awesome-Papers): LLMs for recommendation.
- [CHIANGEL/Awesome-LLM-for-RecSys](https://github.com/CHIANGEL/Awesome-LLM-for-RecSys): LLMs for recommender systems.
- [gabriben/awesome-generative-information-retrieval](https://github.com/gabriben/awesome-generative-information-retrieval): generative IR and search.
- [tangxyw/RecSysPapers](https://github.com/tangxyw/RecSysPapers): recommendation paper archive.
- [datawhalechina/fun-rec](https://github.com/datawhalechina/fun-rec): recommender systems tutorial in Chinese.

## How this list is curated

- **Source first.** Every number comes from the linked report or paper. If the abstract gives no figure, the entry says so.
- **Deployment is a claim.** "Online" means the authors say the system serves live traffic. This list does not verify it independently.
- **One source of truth.** Everything lives in [`data/`](data). The tables above are generated by [`scripts/render_readme.py`](scripts/render_readme.py) and the website by [`scripts/build_site.py`](scripts/build_site.py), and CI fails if the README drifts.
- **Links are checked weekly.** Dead links and star counts are refreshed by [`scripts/check_sources.py`](scripts/check_sources.py).

## Contributing

Add an entry to the right file in [`data/`](data), run `python scripts/render_readme.py`, and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for the fields.

## License

[MIT](LICENSE)
