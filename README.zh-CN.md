<div align="center">

# Awesome GenRec in Industry

[English](README.md) | **简体中文**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Website](https://img.shields.io/badge/website-live-4f46e5.svg)](https://orangejustin.github.io/Awesome-GenRec-in-Industry/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

> 工业界生成式搜广推的落地实践：技术报告、论文、工程文章、数据集和代码，按链路环节整理，数字都回到原文核对。

现有的生成式推荐（GR）列表大多以论文为主。这个列表从已上线的系统出发：每篇技术报告都写明在哪个场景上线、承接多少流量、作者报告的线上收益，并直接引自原文。

- **网站版：** [orangejustin.github.io/Awesome-GenRec-in-Industry](https://orangejustin.github.io/Awesome-GenRec-in-Industry/)，支持搜索、筛选、链路图和时间线。
- **刚接触 GR：** 先看[入门](#入门)。
- **正在做：** 按链路环节看[目录](#目录)。
- **找数据和代码：** 看[数据集](#数据集)和[开源代码](#开源代码)。

## 目录导航

- [入门](#入门)
- [链路环节](#链路环节)
- [工业技术报告](#工业技术报告)
- [目录](#目录)
- [工程文章](#工程文章)
- [数据集](#数据集)
- [开源代码](#开源代码)
- [相关列表](#相关列表)
- [收录原则](#收录原则)
- [参与贡献](#参与贡献)

## 入门

| 想了解 | 推荐阅读 |
|---|---|
| 生成式召回最早的清晰形态 | [TIGER](https://arxiv.org/abs/2305.05065)（Google，NeurIPS 2023） |
| 大规模生成式排序 | [HSTU](https://arxiv.org/abs/2402.17152)（Meta，ICML 2024） |
| 用一个模型替代级联链路 | [OneRec Technical Report](https://arxiv.org/abs/2506.13695)（快手，2025） |
| 马上跑起来 | [meta-recsys/generative-recommenders](https://github.com/meta-recsys/generative-recommenders)、[MiniOneRec](https://github.com/AkaliKong/MiniOneRec) |

## 链路环节

每个条目按它改动的搜广推链路环节打标签。

| 环节 | 关注的问题 |
|---|---|
| `tokenization` | 物品如何变成 token（Semantic ID、RQ-VAE、文本）？ |
| `retrieval` | 能否直接生成候选，而不是检索？ |
| `pre-ranking` / `ranking` | 生成式或序列模型在 CTR、CVR 上能否超过 DLRM？ |
| `re-ranking` | 最终列表能否整体生成？ |
| `one-model` | 一个模型能否替代整条级联？ |
| `training-serving` | 如何在时延和成本约束下训练与上线？ |
| `search` / `ads` | 场景换成搜索或广告时有哪些不同？ |

## 工业技术报告

作者明确报告已上线的系统。收益取自各报告摘要，不同公司之间不可直接比较。

<!-- BEGIN:tech_reports -->
| 时间 | 系统 | 公司 | 环节 | 线上情况 | 报告收益 | 代码 |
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

## 目录

技术报告以外的论文，按环节整理，完整列表见 [`data/papers.yaml`](data/papers.yaml)。

<!-- BEGIN:papers -->
| 时间 | 论文 | 机构 | 发表 | 环节 | 说明 |
|---|---|---|---|---|---|
| 2024-09 | [HLLM: Enhancing Sequential Recommendations via Hierarchical Large Language Models for Item and User Modeling](https://arxiv.org/abs/2409.12740) | ByteDance | arXiv | retrieval | One LLM encodes item text, a second models the user sequence; online A/B gains reported without figures. |
| 2024-05 | [Learnable Item Tokenization for Generative Recommendation (LETTER)](https://arxiv.org/abs/2405.07314) | Academic | CIKM 2024 | tokenization | Learnable tokenizer that adds collaborative signals and code diversity to Semantic IDs. |
| 2023-05 | [Recommender Systems with Generative Retrieval (TIGER)](https://arxiv.org/abs/2305.05065) | Google | NeurIPS 2023 | tokenization | RQ-VAE Semantic IDs plus a seq2seq model that decodes the next item's ID. |
<!-- END:papers -->

## 工程文章

来自在生产环境中落地 GR 的团队的博客、分享和复盘，中英文都收。

<!-- BEGIN:articles -->
_暂无条目，[欢迎补充](CONTRIBUTING.md)。_
<!-- END:articles -->

## 数据集

<!-- BEGIN:datasets -->
| 数据集 | 领域 | 适合做什么 |
|---|---|---|
| [KuaiRand](https://github.com/chongminggao/KuaiRand) | Short video (Kuaishou) | Unbiased sequential recommendation; videos exposed at random |
| [KuaiRec](https://github.com/chongminggao/KuaiRec) | Short video (Kuaishou) | Fully observed user-item matrix for offline evaluation |
| [Tenrec](https://github.com/yuangh-x/2022-NIPS-Tenrec) | Multi-scenario feeds (Tencent) | Benchmarking across several recommendation tasks (NeurIPS 2022) |
| [MicroLens](https://github.com/westlake-repl/MicroLens) | Short video | Raw text, audio, image and video for multimodal Semantic IDs |
| [PixelRec](https://github.com/westlake-repl/PixelRec) | Content feeds | Large-scale multimodal recommendation with raw images |
| [Amazon Reviews 2023](https://github.com/hyp1231/AmazonReviews2023) | E-commerce | Processing scripts and BLaIR checkpoints for the most common GR benchmark data |
<!-- END:datasets -->

## 开源代码

✅ 表示作者或其所在机构官方发布。Stars 每周自动更新。

<!-- BEGIN:code -->
| 仓库 | 实现内容 | 官方 | Stars |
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

## 相关列表

以下列表覆盖相邻领域，值得关注。Stars 数截至 2026 年 12 月。

- [Doragd/Algorithm-Practice-in-Industry](https://github.com/Doragd/Algorithm-Practice-in-Industry)：工业界搜广推文章合集，以中文为主。
- [uestc-huangyw/Awesome-Generative-Recommendation](https://github.com/uestc-huangyw/Awesome-Generative-Recommendation)：偏工业的 GR 论文列表。
- [WLiK/LLM4Rec-Awesome-Papers](https://github.com/WLiK/LLM4Rec-Awesome-Papers)：大模型用于推荐。
- [CHIANGEL/Awesome-LLM-for-RecSys](https://github.com/CHIANGEL/Awesome-LLM-for-RecSys)：大模型用于推荐系统。
- [gabriben/awesome-generative-information-retrieval](https://github.com/gabriben/awesome-generative-information-retrieval)：生成式信息检索与搜索。
- [tangxyw/RecSysPapers](https://github.com/tangxyw/RecSysPapers)：推荐系统论文归档。
- [datawhalechina/fun-rec](https://github.com/datawhalechina/fun-rec)：中文推荐系统教程。

## 收录原则

- **以原文为准。** 所有数字都来自所附报告或论文；摘要里没有给出数字的，条目会注明。
- **上线以作者说法为准。** “线上”指作者称系统承接真实流量，本列表不做独立核实。
- **按类型分文件维护。** 所有条目都在 [`data/`](data) 下，上面的表格由 [`scripts/render_readme.py`](scripts/render_readme.py) 生成，网站由 [`scripts/build_site.py`](scripts/build_site.py) 生成，表格与数据不一致时 CI 会报错。
- **每周检查链接。** 失效链接和 Stars 数由 [`scripts/check_sources.py`](scripts/check_sources.py) 定期更新。

## 参与贡献

在 [`data/`](data) 下对应的文件中添加条目，运行 `python scripts/render_readme.py`，然后提交 PR。字段说明见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

[MIT](LICENSE)
