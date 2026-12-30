<div align="center">

<a href="https://orangejustin.github.io/Awesome-GenRec-in-Industry/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img src="assets/logo.svg" width="112" alt="Logo: a ranked list being written out line by line, in soft pastel colors on a white tile">
</picture>
</a>

# Awesome GenRec in Industry

### Generative recommendation, as it ships.

**Recommendation, search and ads systems running on live traffic at Kuaishou, ByteDance, Meta, Tencent, Taobao, Google and others.**<br>
See who shipped which model, where it sits in the pipeline, and what it changed online.<br>
Gains are quoted from each source and are not comparable across companies.

<!-- BEGIN:badges -->
[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Website](https://img.shields.io/badge/website-live-cfe8f3?style=flat&labelColor=5a5a5a)](https://orangejustin.github.io/Awesome-GenRec-in-Industry/) [![CI](https://github.com/orangejustin/Awesome-GenRec-in-Industry/actions/workflows/ci.yml/badge.svg)](https://github.com/orangejustin/Awesome-GenRec-in-Industry/actions/workflows/ci.yml) [![License](https://img.shields.io/badge/license-MIT-d5ead8?style=flat&labelColor=5a5a5a)](LICENSE)<br>
<sub>150 deployed systems · 22 companies · 21 papers · 26 articles · 15 datasets · 28 code repos · newest entry 2026-12 · <a href="#how-entries-are-chosen">how entries are chosen</a></sub>
<!-- END:badges -->

**[Website](https://orangejustin.github.io/Awesome-GenRec-in-Industry/)** &nbsp;·&nbsp; **[Where to start](#where-to-start)** &nbsp;·&nbsp; **[Deployed systems](#deployed-systems)** &nbsp;·&nbsp; **[Contents](#contents)** &nbsp;·&nbsp; **[Contributing](CONTRIBUTING.md)** &nbsp;·&nbsp; **English** · [简体中文](README.zh-CN.md)

<br>

<a href="https://orangejustin.github.io/Awesome-GenRec-in-Industry/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/timeline-dark.png">
  <img src="assets/timeline-light.png" width="880" alt="Timeline from the website: each dot is a deployed system, placed by company and by the month its report came out, 2024 to 2026">
</picture>
</a>

</div>

Most generative recommendation (GR) lists track papers. This one tracks deployments, with a focus on 2025 to 2026. Earlier work that the field still builds on is in [Foundations](#foundations).

- **Know what runs in production**: each deployed system with its company, pipeline stage, traffic and any online gain its authors report.
- **Know what to read first**: [Where to start](#where-to-start) gives one or two reports per question.
- **Get code and data to try**: open-source implementations and public datasets have their own tables, and a report links its code when there is one.
- **Search and filter on the [website](https://orangejustin.github.io/Awesome-GenRec-in-Industry/)**: by company, scenario and stage, with a pipeline map and a timeline of launches.

If you are after papers rather than deployments, the [related lists](#related-lists) are more complete.

## Where to start

| To understand | Read |
|---|---|
| Generative ranking at scale | [HSTU](https://arxiv.org/abs/2402.17152) (Meta, 2024), then [ULTRA-HSTU](https://arxiv.org/abs/2602.16986) (Meta, 2026) |
| One model in place of the cascade | [OneRec](https://arxiv.org/abs/2506.13695) and [OneRec-V2](https://arxiv.org/abs/2508.20900) (Kuaishou, 2025) |
| Generative retrieval in e-commerce search | [OneSearch](https://arxiv.org/abs/2509.03236) (Kuaishou, 2025) and [TSGR](https://arxiv.org/abs/2607.18796) (Taobao, 2026) |
| Generative models in advertising | [GR4AD](https://arxiv.org/abs/2602.22732) (Kuaishou, 2026) and [GPR](https://arxiv.org/abs/2511.10138) (Tencent, 2025) |
| Runnable code | [generative-recommenders](https://github.com/meta-recsys/generative-recommenders), [MiniOneRec](https://github.com/AkaliKong/MiniOneRec), [OpenOneRec](https://github.com/Kuaishou-OneRec/OpenOneRec) |

## Contents

- [Where to start](#where-to-start)
- [Deployed systems](#deployed-systems): [recommendation](#recommendation) · [search](#search) · [advertising](#advertising)
- [Papers](#papers)
- [Engineering articles](#engineering-articles)
- [Datasets](#datasets)
- [Open-source code](#open-source-code)
- [Foundations](#foundations)
- [Pipeline stages](#pipeline-stages)
- [How entries are chosen](#how-entries-are-chosen)
- [Related lists](#related-lists)
- [Contributing](#contributing)

## Deployed systems

Systems whose authors report an online A/B test or production traffic, newest first. Gains are quoted from each paper. Read each gain against that paper's own baseline; figures in different rows are not comparable.

### Recommendation

<!-- BEGIN:reports_rec -->
| Date | System | Company | Stage | Deployment | Reported online gain |
|---|---|---|---|---|---|
| 2026-12 | [GCR](https://arxiv.org/abs/2612.25623) | Meta | re-ranking | A/B test as a re-ranker on a large short-video platform (not named); traffic share and full launch not stated | Watch time +0.60%, views +0.23%, reshares +2.84%, follows +4.85% (figures lightly perturbed by the authors) |
| 2026-12 | [CEMA](https://arxiv.org/abs/2612.18101) | Alibaba | retrieval | Amap homepage feeds, full traffic for three months; 5-day A/B test with 9% of traffic per arm. A multimodal LLM embedding that adds one retrieval channel; it does not generate items | Card CTR +2.94% (PV) and +2.25% (UV), card clicks per user +2.51%, feed DAU +2.39% |
| 2026-12 | [OPERA](https://arxiv.org/abs/2612.12810) | Taobao | ranking | Taobao video feed; one pass ranks and allocates heterogeneous content. The core model is discriminative, with a generative re-ranker as one of the proposers; traffic share not disclosed | Consumption PV +5.70%, effective consumption PV +13.36%, IPV +12.01% |
| 2026-12 | [SCENE](https://arxiv.org/abs/2612.10396) | Meta | retrieval | I2I retrieval on Meta's short-video platform; MLLM embedding service for cold-start videos, reasoning used in training only | Watch time +31.5% on I2I retrieval traffic, +3.6% overall |
| 2026-12 | [ColdCast](https://arxiv.org/abs/2612.46318) | ByteDance | retrieval | Deployed for new e-commerce videos (platform not named); 20-day A/B test with 10% of traffic per arm. Generates Semantic IDs for the audience, not for items; the tested channel also includes two ANN routes | Initial distribution of new videos: paid orders per user +3.77%, GMV per user +6.25%; all recommended commerce videos: -0.33% and -0.57%. No confidence intervals |
| 2026-11 | [MT-STAR](https://arxiv.org/abs/2611.36946) | Meituan | retrieval | Fully deployed across Meituan's hotel business for generative POI retrieval; A/B traffic share not stated | OC +1.74%, UV_CTCVR +0.26% |
| 2026-11 | [LazUnirec](https://arxiv.org/abs/2611.32590) | Alibaba | one-model | Alibaba International; one-week A/B test on 10% of traffic. One discriminative backbone serves retrieval and ranking | Trigger-free feed: IPV +5.25%, orders +5.75%, GMV +4.01%; trigger-based feed: IPV +4.01%, orders +4.64%, GMV +3.06% |
| 2026-11 | [MARS](https://arxiv.org/abs/2611.24006) | Taobao | one-model | Three months across Taobao marketing scenarios with over 10M DAU, 5% buckets; a fine-tuned small LLM generates per-user pipeline configurations near-line | V2P +2.24% to +5.22% and GMV +4.83% to +7.34% on purchase scenarios |
| 2026-11 | [TriGen](https://arxiv.org/abs/2611.16395) | Alibaba | retrieval | Alibaba International product-detail-page feed in six Southeast Asian markets, fully deployed since July 2026 | Revenue +3.27%, GMV +0.90% (traffic-weighted across markets; GMV fell in two of the six) |
| 2026-11 | [SepLRM](https://arxiv.org/abs/2611.10356) | ByteDance | ranking | Shared encoder with per-vertical decoders (discriminative); A/B tests on GIP Advertising (20% of traffic, 9 days) and Douyin E-commerce (30%, 14 days) | GIP ads: ADSS +1.961%, ADVV +2.107%; Douyin E-commerce GMV per user: short video +4.8077%, live +0.3524% |
| 2026-11 | [SID-LLM](https://arxiv.org/abs/2611.08804) | Shopify | retrieval | Home feed A/B test for recommendation; in search, a retriever and ranker features are in production (no search figures reported) | Home feed: attributed orders +7.95%, converting users +8.60%, conversion rate +9.85% |
| 2026-11 | [OneTrans-GSR](https://arxiv.org/abs/2611.04720) | ByteDance | re-ranking | Deployed at full traffic in ByteDance's global e-commerce recommendation | GMV per user +2.63%, advertiser value +2.06%, repurchase rate +2.03%; serving latency -13% |
| 2026-11 | [UAGR](https://arxiv.org/abs/2611.02981) | Kuaishou | retrieval | Fully deployed in Kuaishou short-video recommendation since September 2026 | App usage time +0.074%, video watch time +0.206%, video views +0.164% |
| 2026-11 | [RedMall](https://arxiv.org/abs/2611.08519) | Xiaohongshu | one-model | Online A/B tests in e-commerce recommendation and ads scenarios | ADVV +2.24%, CTR +0.59%, GMV +1.08%, daily active buyers +0.95% |
| 2026-10 | [Refiner](https://arxiv.org/abs/2610.36890) | Meituan | ranking | Runs on top of the production MTGR ranker at Meituan; 7-day A/B test on 1% of traffic, full rollout not stated | PV-CTR +0.75%, UV-CTR +0.12%, orders +0.19%, GMV +0.46% |
| 2026-10 | [SPAR](https://arxiv.org/abs/2610.27898) | Alibaba | retrieval | Youku homepage recommendation; 7-day A/B test with about 10% of traffic per bucket, full rollout not stated | Play conversion rate +3.38%, time spent per user +3.95%, total time spent +3.98% |
| 2026-10 | [TransX](https://arxiv.org/abs/2610.20913) | LinkedIn | ranking | LinkedIn, about 20K requests per second; three separate A/B tests with about 20% of eligible traffic per arm. The online versions are discriminative; the Semantic-ID and generative slate variants are offline only | Click ranking: CTR +6.02%, conversion +4.45%; retrieval: CTR +2.96%; notification slate ranking: conversion +1.33% |
| 2026-10 | [UGR](https://arxiv.org/abs/2610.39426) | Alibaba | re-ranking | Taobao "Guess You Like" feed; A/B test on at least 5% of traffic for over 14 days, full rollout not stated | GMV +2.10%, transaction volume +3.29%, core IPV +1.76%, click UV +1.32% |
| 2026-10 | [PinGER](https://arxiv.org/abs/2610.33435) | Pinterest | retrieval | A/B tests against PinRec on Related Pins and notifications | Related Pins: site-wide saves +0.61%, grid clicks +0.94%, saves of Pins under 28 days old +3.60%; notifications: email clicks +0.90% |
| 2026-09 | [UNIQUE](https://arxiv.org/abs/2609.23718) | Baidu | retrieval | Baidu app homepage feed, discovery page and short video; serves all requests in the retrieval stage, where it supplies 22.5% of candidates. One-week full online A/B test | Watch duration +0.96%, distribution volume +1.08%, user retention +0.70% |
| 2026-09 | [GRP v0.1](https://arxiv.org/abs/2609.36688) | Snap | one-model | Short-video surface; moved from an extra retrieval source to replacing sources and bypassing the early and late rankers | Retrieval only: view time +0.46%, shares +0.77%; with ranker bypass: view time +0.82%, shares +2.56% |
| 2026-09 | [OneTrans-V2](https://arxiv.org/abs/2609.28589) | ByteDance | one-model | Deployed across retrieval, pre-ranking and ranking in a large industrial recommender | GMV +9.74%; 3.2x the throughput of the cascade it replaces on the same hardware |
| 2026-09 | [TGR](https://arxiv.org/abs/2609.00986) | Tencent | one-model | Several Tencent production surfaces (ranking, generative retrieval and reasoning modules) | CCFormer: CTR +3.57%, ad revenue +1.71%; HiGR: watch time up to +1.22%; TGR-Reason: effective consumption +1.75% |
| 2026-08 | [MetaStrategy](https://arxiv.org/abs/2608.09440) | Taobao | re-ranking | Taobao homepage Guess You Like; 7-day A/B test with 1% of traffic per bucket. A nearline LLM writes ranking strategies that the existing ranker runs; it does not generate items | IPV +3.12%, click PV +2.11%, transaction amount +2.83%; transaction count -0.24% (not significant) |
| 2026-08 | [DEGR](https://arxiv.org/abs/2608.04809) | JD | re-ranking | JD homepage recommendation, serving the main user traffic; 7-day A/B test, traffic share not disclosed | UCTR +1.22%, PV +0.20% |
| 2026-08 | [OGR](https://arxiv.org/abs/2608.17613) | Kuaishou | one-model | Online A/B test on Kuaishou | Effective views +1.120% |
| 2026-08 | [GenRec (Netflix)](https://arxiv.org/abs/2608.10257) | Netflix | ranking | Large-scale A/B test against the production ranker | No figure in abstract; reports significant offline and online gains |
| 2026-08 | [PushDualGen](https://arxiv.org/abs/2608.07989) | Kuaishou | retrieval | Deployed in Kuaishou push recommendation | Effective play rate +8.50%; dissatisfaction rate -37.70% |
| 2026-08 | [DoorDash Semantic Product IDs](https://arxiv.org/abs/2608.20640) | DoorDash | ranking | DoorDash discovery carousels, 21-day three-arm test; also a separate test on search query suggestions; full rollout not stated. Semantic IDs are ranking features and graph keys, so no items are generated | Ranking: subtotal +0.31%, carousel add-to-cart rate +5.5% (bundled with other ranker updates); query suggestions, against showing none: purchase MRR +0.558% |
| 2026-08 | [IntHQ](https://arxiv.org/abs/2608.09634) · [code](https://github.com/AMAP-ML/DreamX-Rec) | Alibaba | retrieval | Amap travel recommendation, serving all traffic in the scenario; 7-day A/B test with 20% of traffic per bucket. Predicts when, where, how and via; places are matched by ANN search, not generated | UVCTR +1.60% |
| 2026-07 | [PSG](https://arxiv.org/abs/2607.26427) | Kuaishou | re-ranking | Kuaishou main app single-column feed; 7-day A/B test with 10% of traffic per arm | Stay time per user +0.178%; generator latency 38.42 ms to 20.99 ms on dry-run traffic |
| 2026-07 | [Gwhere](https://arxiv.org/abs/2607.26073) · [code](https://github.com/alibaba/SimCIT) | Alibaba | one-model | Guess Where You Go card on the Amap homepage; one-week and one-month A/B tests, traffic share not disclosed | P-CTR +5.83%, U-CTR +6.20%, retention rate +2.60%, negative feedback rate -11.11% |
| 2026-07 | [RGD](https://arxiv.org/abs/2607.25344) | Kuaishou | retrieval | Kuaishou live-streaming recommendation, deployed; two-week A/B test, traffic share not disclosed | Page-level CTR +0.392%, watch time +0.689%, watch count +0.349% |
| 2026-07 | [UniR²](https://arxiv.org/abs/2607.24439) | Kuaishou | one-model | Live-streaming on Kuaishou and Kuaishou Lite; two-week A/B test in June 2026 on 5% of traffic, replacing the recall and pre-ranking models; full rollout not stated | Kuaishou: plays +1.177%, follow rate +0.655%; Kuaishou Lite: gifting amount +2.569% |
| 2026-07 | [OxygenREC-v2](https://arxiv.org/abs/2607.24255) | JD | one-model | Six JD surfaces; A/B tests on 5-20% of surface traffic for five to eight days | UCTCVR +0.56% to +4.44%; GMV -2.34% to +21.21% by surface, significant on two of them (homepage floor +21.21%, product detail +4.25%) |
| 2026-07 | [WHALE](https://arxiv.org/abs/2607.17017) | Meta | ranking | Deployed ranking model that joins Wukong feature interaction with HSTU sequence modeling (discriminative); metrics are anonymized | Primary metric +0.113%, Metric 1 +0.824%, Metric 2 +1.820% |
| 2026-07 | [Multi-Decoder OneRec](https://arxiv.org/abs/2607.26500) | Kuaishou | retrieval | 7-day production A/B test on Kwai short video | App usage time per device +0.37%, Day-7 retained users +0.19%, cold-start new content +2.09% |
| 2026-07 | [SnapLGR](https://arxiv.org/abs/2607.28895) | Snap | retrieval | Launched in Snapchat content recommendation; live A/B test against a TIGER-style generative retrieval baseline; served with TensorRT-LLM beam search | View time +0.37%, time spent +0.09% |
| 2026-06 | [GenPage](https://arxiv.org/abs/2606.31031) | Netflix | one-model | Netflix homepage; 14-day A/B test against the production multi-stage recommender, still using its candidate sets. Traffic share and full rollout not stated | Core engagement metric +0.24% for the best of five variants; end-to-end serving latency -20% |
| 2026-06 | [G2Rec](https://arxiv.org/abs/2606.20554) | Meta | tokenization | Several Meta product surfaces (not named); 7-day and long-term A/B tests with settings withheld | +0.06% to +0.19% on engagement metrics such as time spent, likes and shares |
| 2026-06 | [Gryphon](https://arxiv.org/abs/2606.08604) | Yandex | retrieval | 7-day A/B test on a music service as the only candidate source, replacing 15+ generators and pre-ranking | Total listening time +0.25% (not significant) with a much simpler stack |
| 2026-06 | [TokenMinds](https://arxiv.org/abs/2606.25147) | Google | tokenization | Live A/B tests on YouTube's main ranking surfaces | No online figure in abstract; shared Semantic-ID vocabulary cuts upstream training and serving compute by 50% and 31% |
| 2026-05 | [UniPinRec](https://arxiv.org/abs/2606.00422) | Pinterest | one-model | Production on Pinterest core surfaces | Engagement about +1%; serving latency -11.1%; QPS +63.6% |
| 2026-04 | [GenRec (JD)](https://arxiv.org/abs/2604.14878) | JD | retrieval | JD App; month-long online A/B tests | Clicks +9.5%, transactions +8.7% over the existing pipeline |
| 2026-04 | [UniRec](https://arxiv.org/abs/2604.12234) | Shopee | retrieval | Deployed on Shopee | PVCTR +5.37%, orders +4.76%, GMV +5.60% |
| 2026-04 | [Snapchat SIDs](https://arxiv.org/abs/2604.03949) | Snap | tokenization | SID variants launched in multiple Snapchat production models | No figure in abstract; reports positive metrics impact |
| 2026-03 | [GLIDE](https://arxiv.org/abs/2603.17540) | Spotify | retrieval | Spotify home; large online A/B tests with millions of users | Non-habitual podcast streaming up to +5.4%; new-show discovery up to +14.3% |
| 2026-02 | [SIGMA](https://arxiv.org/abs/2602.22913) | Alibaba | retrieval | AliExpress; two-week A/B test on 5% of traffic across four recommendation tasks, nearline serving | Orders +2.80%, conversion rate +3.84%, GMV +7.84% |
| 2026-02 | [GEMs](https://arxiv.org/abs/2602.13631) | Kuaishou | retrieval | Kuaishou and Kuaishou Lite, deployed; 7-day A/B test with 5% of users per group | App usage time +0.13% (Kuaishou) and +0.17% (Lite); video watch time +0.20% and +0.35% |
| 2026-02 | [OneLive](https://arxiv.org/abs/2602.08612) | Kuaishou | one-model | Live-streaming on Kuaishou and Kuaishou Lite, deployed; observed online for nearly a month, traffic share not stated | Kuaishou: clicks +1.73%, watch time +0.58%, follows +1.36%; Kuaishou Lite: clicks +2.70%, watch time +0.41%, follows +2.07% |
| 2026-02 | [PIT](https://arxiv.org/abs/2602.08530) | Kuaishou | tokenization | Short video on Kuaishou and Kuaishou Lite; 24-day A/B test with 5% of traffic per group against OneRec-V2, full rollout not stated | App stay time +0.217% (Kuaishou) and +0.402% (Lite) |
| 2026-02 | [ULTRA-HSTU](https://arxiv.org/abs/2602.16986) | Meta | ranking | Deployed in production, serving billions of users daily | Consumption and engagement +4% to +8%; 5x faster training scaling, 21x faster inference scaling |
| 2026-02 | [QuaSID](https://arxiv.org/abs/2603.00632) | Kuaishou | tokenization | Kuaishou e-commerce, deployed; 5-day A/B test on about 5% of traffic. The Semantic IDs feed both generative retrieval and a discriminative ranker | Ranking: orders +0.20%, GMV-S1 +1.44%, GMV-S2 +2.38%; generative retrieval: orders +0.21%, GMV-S1 +1.03%, GMV-S2 +0.55% |
| 2026-01 | [OneMall](https://arxiv.org/abs/2601.21770) | Kuaishou | retrieval | Kuaishou e-commerce product cards, short video and live-streaming; deployed for over 400M daily active users; A/B traffic share and duration not disclosed | GMV: product card +14.71%, short video +10.33%, live-streaming +4.90%; orders +8.35%, +11.65%, +4.47% |
| 2026-01 | [MERGE](https://arxiv.org/abs/2601.20199) · [code](https://github.com/baiyimeng/MERGE) | ByteDance | tokenization | Video recommendation (platform not named), deployed; one-week A/B test with millions of users. Builds item clusters from the stream in place of a fixed VQ codebook, for conventional retrieval only | Watch time +0.1006%, active hours +0.0546%, active days +0.0081% over VQ |
| 2025-12 | [HiGR](https://arxiv.org/abs/2512.24787) | Tencent | one-model | Several Tencent surfaces (news, videos, web novels), deployed; A/B test on 5% of live traffic | Stay time +1.03%, watch time +1.22%, video views +1.73% |
| 2025-12 | [OxygenREC](https://arxiv.org/abs/2512.22386) | JD | one-model | Six JD scenarios, fully deployed in core ones, with one of the six replacing recall and pre-ranking end to end; A/B tests with 10% of traffic per group | By scenario: orders +1.49% to +8.03%, GMV +1.46% to +11.80% |
| 2025-12 | [RecGPT-V2](https://arxiv.org/abs/2512.14503) | Taobao | retrieval | Online A/B tests on Taobao | +2.98% CTR, +3.71% IPV, +2.19% TV, +11.46% NER |
| 2025-11 | [DualGR](https://arxiv.org/abs/2511.12518) | Kuaishou | retrieval | Kuaishou double-column Explore feed; one-week A/B test on 6% of traffic, as an added retrieval channel | Video views +0.527%, watch time +0.432% |
| 2025-10 | [OneTrans](https://arxiv.org/abs/2510.26104) | ByteDance | ranking | Online A/B tests | +5.68% per-user GMV |
| 2025-10 | [OneRec-Think](https://arxiv.org/abs/2510.11639) · [code](https://github.com/wangshy31/OneRec-Think) | Kuaishou | one-model | Deployed on Kuaishou | App Stay Time +0.159% |
| 2025-10 | [PLUM](https://arxiv.org/abs/2510.07784) | Google | retrieval | Deployed to billions of YouTube users | No figure in abstract; reports large retrieval gains over the production embedding-table model |
| 2025-09 | [IntSR](https://arxiv.org/abs/2509.21179) | Alibaba | one-model | Amap digital assets feed, POI recommendation and travel mode suggestion, deployed; no live search result reported | Digital assets GMV +9.34%, POI CTR +2.76%, travel mode suggestion accuracy +7.04% |
| 2025-08 | [Spacetime-GR](https://arxiv.org/abs/2508.16126) | Alibaba | ranking | Amap POI recommendation, deployed; 7-day A/B test on 20% of traffic, feeding embeddings and scores to the ranker | CTR +6%, CVR +4.2% |
| 2025-08 | [OneLoc](https://arxiv.org/abs/2508.14646) | Kuaishou | one-model | Kuaishou local life service, full traffic; one-week A/B test on 10% of traffic | GMV +21.016%, orders +17.891%, paying users +18.585% |
| 2025-08 | [TBGRecall](https://arxiv.org/abs/2508.11977) | Alibaba | retrieval | Taobao homepage Guess You Like; 7-day A/B test on 5% of traffic, as an added recall route with ANN lookup on generated session embeddings | Transactions +0.60%, transaction amount +2.16% |
| 2025-08 | [OneRec-V2](https://arxiv.org/abs/2508.20900) | Kuaishou | one-model | Online A/B tests on Kuaishou | App Stay Time +0.467% / +0.741% |
| 2025-07 | [RecGPT](https://arxiv.org/abs/2507.22879) | Taobao | retrieval | Fully deployed on the Taobao App | No figure in abstract; more diversity for users, more exposure and conversions for merchants |
| 2025-07 | [RankMixer](https://arxiv.org/abs/2507.15551) | ByteDance | ranking | 1B dense-parameter model serving full traffic (recommendation and ads) | Active days +0.3%, in-app usage duration +1.08%; MFU 4.5% to 45% |
| 2025-07 | [PinFM](https://arxiv.org/abs/2507.12704) | Pinterest | ranking | Pinterest, more than half a billion users | Engagement with new items +20% |
| 2025-07 | [ARGUS](https://arxiv.org/abs/2507.15994) | Yandex | ranking | Large-scale music platform | Total listening time +2.26%, likelihood of likes +6.37% |
| 2025-06 | [OneRec](https://arxiv.org/abs/2506.13695) | Kuaishou | one-model | 25% of total QPS (Kuaishou, Kuaishou Lite) | App Stay Time +0.54% / +1.24%; OPEX 10.6% of the cascade |
| 2025-06 | [GPSD](https://arxiv.org/abs/2506.03699) | Alibaba | ranking | Online A/B tests | No figure in abstract |
| 2025-05 | [MTGR](https://arxiv.org/abs/2505.18654) | Meituan | ranking | Serving main traffic (food delivery) | Largest offline and online gain in nearly two years (no figure in abstract); 65x FLOPs per sample vs. DLRM |
| 2025-05 | [SORT-Gen](https://arxiv.org/abs/2505.07197) | Taobao | re-ranking | Multiple scenarios of the Taobao app | CLCK +4.13%, GMV +8.10% (Baiyibutie) |
| 2025-05 | [GenRank](https://arxiv.org/abs/2505.04180) | Xiaohongshu | ranking | Online A/B tests on the Xiaohongshu Explore feed | No figure in abstract; reports better user satisfaction |
| 2025-05 | [LONGER](https://arxiv.org/abs/2505.04421) | ByteDance | ranking | Fully deployed in more than 10 ByteDance scenarios | No figure in abstract |
| 2025-04 | [PinRec](https://arxiv.org/abs/2504.10507) | Pinterest | retrieval | Built and deployed at Pinterest scale | Search saves +4% |
| 2025-02 | [OneRec (v1)](https://arxiv.org/abs/2502.18965) | Kuaishou | one-model | Main scene of Kuaishou | Watch time +1.6% |
| 2025-02 | [LUM](https://arxiv.org/abs/2502.08309) | Alibaba | ranking | Deployed in an industrial application with A/B tests | No figure in abstract |
| 2025-02 | [Climber](https://arxiv.org/abs/2502.09888) | NetEase Cloud Music | ranking | Deployed on NetEase Cloud Music | Overall lift +12.19% |
| 2025-02 | [SessionRec](https://arxiv.org/abs/2502.10157) | Meituan | retrieval | Meituan app homepage recommendation, retrieval stage (replaces SASRec); 7-day A/B test | Pay PV +0.603%, PVCTCVR +0.564% |
<!-- END:reports_rec -->

### Search

<!-- BEGIN:reports_search -->
| Date | System | Company | Stage | Deployment | Reported online gain |
|---|---|---|---|---|---|
| 2026-12 | [FiGen](https://arxiv.org/abs/2612.22932) | Kuaishou | pre-ranking | Deployed in Kuaishou Search pre-ranking; 7-day A/B test on 20% of search traffic, split between the two arms. The generator produces embeddings for late interaction, and scoring stays discriminative | Query reformulation rate -0.151% (lower is better), video playback duration +0.232%, share of page views with strongly relevant top-4 results +0.143% |
| 2026-11 | [REM](https://arxiv.org/abs/2611.35508) | Taobao | re-ranking | Taobao visual search, staged rollout across 5,600+ categories; two-week A/B tests with 5% of traffic per treatment. LLMs supply product and query attributes, and a rule-based fusion re-orders the results | CTR +1.19%, CVR +1.87%, transactions +2.16%, GMV +4.11% against weighted-score re-ranking |
| 2026-11 | [OneQuery](https://arxiv.org/abs/2611.33653) | Alibaba | search | Deployed on AliExpress search; offline cache for head queries and a distilled student model for tail queries | L2P +0.5%, side-by-side relevance +0.8 points |
| 2026-11 | [CARE-SID](https://arxiv.org/abs/2611.20721) | Tencent | tokenization | Deployed in the generative retrieval stage of an industrial video search system (not named); the paper's second tokenizer, CARE-LR, is an offline pilot | None reported; all results are offline and measured on the Semantic IDs themselves |
| 2026-10 | [WeSearch](https://arxiv.org/abs/2611.00530) | Tencent | retrieval | WeChat Search, 100% of production traffic; one-month A/B test. Retrieves by query-relevant cluster and drops fixed Semantic IDs, so it does not generate items | CTR +0.68%, SERP dwell time +0.71%, article clicks per user +2.27%; retrieval resource cost -41% |
| 2026-10 | [AGR](https://arxiv.org/abs/2610.26831) | Kuaishou | retrieval | Kuaishou Search; 7-day A/B test with 10% of users per arm, full rollout not stated | Relevance +0.205%, query reformulation rate -0.690% (lower is better), search penetration +0.060% |
| 2026-10 | [WeGR](https://arxiv.org/abs/2610.16979) | Tencent | retrieval | WeChat e-commerce search (named in v1 of the paper only); A/B test from June 22 to August 4, traffic share not disclosed | Orders +2.539%, CTR +1.508%, CVR +1.381%; CPU -25.5%, GPU -26.1% |
| 2026-10 | [PailitaoMMSearch2.0](https://arxiv.org/abs/2610.36958) | Taobao | search | Taobao Pailitao; 14-day A/B test on about 10% of traffic, then full rollout | Multimodal Search: GMV +8.94%, transactions +27.04%, IPV +17.90% |
| 2026-10 | [SID-Map](https://arxiv.org/abs/2610.26105) | Tmall | tokenization | Three-week online A/B test on the Tmall app | UCTCVR +0.29%, GMV +1.16% |
| 2026-09 | [VARG](https://arxiv.org/abs/2609.14493) | Tmall | retrieval | Tmall app search; 14-day A/B test on 20% of traffic | GMV +1.45%, per-user IPV +0.22%, PCTR +0.31% |
| 2026-08 | [ICEGR](https://arxiv.org/abs/2608.29652) | Baidu | retrieval | Baidu e-commerce search; two-week A/B test on 20% of live traffic, added to the existing cascade | Orders +15.96%, GMV +7.53%, CTR +3.52%, with product impressions also up 8.84% |
| 2026-08 | [DME](https://arxiv.org/abs/2608.02148) | ByteDance | retrieval | Douyin search, covering generative search, image search and AI search, and as a ranking feature; A/B settings not disclosed. A multimodal LLM embedding with latent reasoning; it does not generate items | Lifetime (LT) +0.1% in Douyin search |
| 2026-07 | [Prompt Generation](https://arxiv.org/abs/2607.11326) | Taobao | retrieval | Taobao Search (new retrieval channel, 1% of traffic, 14 days), Taobao Newdetail recommendation (2%, 12 days) and Shop Search (10%, over two weeks) | Taobao Search: transactions +0.47%, GMV +0.51%; recommendation: IPV +0.66%; Shop Search: transactions +4.01% |
| 2026-07 | [TSGR](https://arxiv.org/abs/2607.18796) | Taobao | retrieval | Fully deployed in Taobao Search; one model is both retriever and pre-ranker | IPV +0.43%, transactions +1.12%, GMV +1.64% |
| 2026-07 | [Pailitao-MMSearch](https://arxiv.org/abs/2607.17499) | Taobao | search | Taobao Pailitao image search, against the previous multimodal pipeline | GMV up to +13.61%, transactions +8.21% |
| 2026-07 | [CRID](https://arxiv.org/abs/2607.11392) | Taobao | retrieval | Taobao search, deployed to full traffic as an extra retrieval channel; 30-day A/B test on 1% of traffic. The ID is a semantic cluster plus the item's business-value rank inside it | IPV +0.18%, orders +0.54%, GMV +1.06% |
| 2026-06 | [OneRetrieval](https://arxiv.org/abs/2606.13533) · [code](https://github.com/xuxinzhang/oneretrieval) | Kuaishou | retrieval | Kuaishou out-of-mall e-commerce search; 11-day A/B test on about 8.2% of traffic per bucket | Replacing the inverted index: orders +0.710%; replacing the inverted index and dense retrieval: CTR +0.821%, with no significant change in buyers or orders |
| 2026-05 | [CQ-SID](https://arxiv.org/abs/2605.14434) | Tmall | retrieval | Tmall app search; generative recall runs as a production channel | GMV +1.15%, UCTCVR +0.40%; the channel drives 72.63% of purchases |
| 2026-05 | [GrowthGR](https://arxiv.org/abs/2605.17994) | Taobao | retrieval | Taobao search, observed for more than two months; a separate channel for new items, traffic share not stated | New-item GMV +5.39%, new-item share of exposures +1.54%, overall search GMV +0.31% |
| 2026-03 | [OneSearch-V2](https://arxiv.org/abs/2603.24422) · [code](https://github.com/benchen4395/onesearch-family) | Kuaishou | search | Online A/B in e-commerce search, with no extra inference cost | Item CTR +3.98%, buyers +2.07%, orders +2.11% |
| 2026-03 | [GenFacet](https://arxiv.org/abs/2603.19665) | JD | retrieval | Online A/B on JD.com (facet generation and query rewriting) | Facet CTR +42.0%, UCVR +2.0% |
| 2026-03 | [EASP](https://arxiv.org/abs/2603.15262) | JD | retrieval | Deployed in JD.com AI Search for complex queries; online A/B | No figure in abstract; reports lifts in UCVR and GMV |
| 2026-02 | [SA²CRQ](https://arxiv.org/abs/2602.23978) | JD | tokenization | JD search, fully deployed as part of a larger version upgrade; 4-day A/B test against the production RQ-KMeans Semantic IDs, traffic share not stated | UCVR +0.13%, user value +0.42% |
| 2026-01 | [TRM](https://arxiv.org/abs/2601.22694) | ByteDance | ranking | A large personalized video search engine (not named), deployed; ranking model that replaces item IDs with Semantic IDs, scoring stays discriminative. The online baseline is a much smaller model (7M vs 352M parameters) | Search active days +0.26%, change query ratio -0.75% (lower is better), strict CTR +0.39% |
| 2026-01 | [LEAPS](https://arxiv.org/abs/2601.05513) | Taobao | retrieval | Taobao AI Search since August 2025, hundreds of millions of users a month | No figure in abstract |
| 2025-09 | [OnePiece](https://arxiv.org/abs/2509.18091) | Shopee | pre-ranking | Shopee personalized search, fully deployed; A/B tests on 10% of traffic in recall and pre-ranking. Adds context and latent reasoning steps; it does not generate items | Recall: GMV/UU +1.08%; pre-ranking: GMV/UU +1.12%, ad revenue/UU +2.90%, with bad query rate up 0.21% |
| 2025-09 | [OneSearch](https://arxiv.org/abs/2509.03236) · [code](https://github.com/benchen4395/onesearch-family) | Kuaishou | search | Several Kuaishou search scenarios; online A/B | Item CTR +1.67%, buyers +2.40%, orders +3.22%; OPEX -75.40% |
| 2025-06 | [OneSug](https://arxiv.org/abs/2506.06913) | Kuaishou | search | All traffic of Kuaishou e-commerce search for over a month | CTR +2.01%, orders +2.04%, revenue +1.69% |
| 2025-04 | [GRAM](https://arxiv.org/abs/2504.01403) | JD | retrieval | Online A/B tests in e-commerce search | No figure in abstract |
<!-- END:reports_search -->

### Advertising

<!-- BEGIN:reports_ads -->
| Date | System | Company | Stage | Deployment | Reported online gain |
|---|---|---|---|---|---|
| 2026-12 | [S2T-PO](https://arxiv.org/abs/2612.35210) | Kuaishou | retrieval | Fully deployed since September 2026 as the generative retrieval policy in several Kuaishou ad scenarios, over 300M ad retrieval requests per day; 7-day A/B test in two of them | Mini-games: advertiser value (ADVV) +2.56%, cost +0.54%; novel reader: ADVV +9.36%, cost +0.62% |
| 2026-12 | [TopoSID](https://arxiv.org/abs/2612.20909) | Alibaba | tokenization | Large e-commerce advertising platform (not named); 10-day A/B test on 10% of live traffic, full rollout not stated | Ad revenue +1.77%, ROI +2.90%, GMV +4.64% |
| 2026-12 | [GRAM-RR](https://arxiv.org/abs/2612.12974) | JD | one-model | 9-day A/B test on 5% of live search traffic for search ads; full rollout not stated | Ad revenue +1.15%, impressions +0.32%, CTR +0.30%, CPC +0.51% |
| 2026-12 | [BAD](https://arxiv.org/abs/2612.07775) | Alibaba | retrieval | Alibaba International ad recommendation platform; 5-day A/B test on 10% of users | Revenue +1.26%, CTR +1.03%, GMV +0.42% |
| 2026-12 | [RLEF](https://arxiv.org/abs/2612.03359) | Meta | retrieval | Two launches in App Ads retrieval; an RL-trained LLM writes semantic profiles for dense retrieval (no Semantic ID generation) | Launch 1 topline +2.1%, conversion rate +1.0%; launch 2 a further +2.79% topline, +0.8% conversion rate (bundled with a candidate-ordering update) |
| 2026-11 | [OmniPreRank](https://arxiv.org/abs/2611.40289) | Taobao | pre-ranking | Fully deployed for ads pre-ranking at Taobao and Tmall (discriminative model) at 45 ms P99 | RPM +2.14%, ROI +1.09%, CTR +1.34%; 36.7% fewer prediction machines |
| 2026-11 | [ReSID](https://arxiv.org/abs/2611.16404) · [code](https://github.com/Gabriel-reina/ReSID) | Alibaba | retrieval | Alibaba International e-commerce advertising platform; A/B test on 15% of traffic, fully deployed since July 2026 | Ad revenue +1.3%, CTR +1.1%, GMV +0.8%, long-tail exposure share +4.0% |
| 2026-11 | [TS-GEAR](https://arxiv.org/abs/2611.12180) | Taobao | retrieval | Taobao Shangou search ads, over 150 million queries a day (0.1B backbone) | Ad impressions +3.8%, ad revenue +4.2% |
| 2026-11 | [TUGB](https://arxiv.org/abs/2611.09091) | JD | ads | Full deployment on JD Search Ads | Cost +2.32%, target cost +3.57% |
| 2026-11 | [BRIDGE](https://arxiv.org/abs/2611.07425) | Kuaishou | retrieval | E-commerce advertising on a large short-video platform (not named); one-week A/B test on 5% of traffic, full rollout not stated | eCPM +0.65% |
| 2026-10 | [OneLatent](https://arxiv.org/abs/2610.30675) | Kuaishou | retrieval | One sub-scenario of Kuaishou local-services ads, rolled out to all production traffic; 7-day A/B test with 5% of traffic per group, as an added retrieval channel with asynchronous inference | Impressions +2.566%, ad spend +5.157%; revenue +9.6% is an estimate, not a direct measurement |
| 2026-10 | [GR4AD-X](https://arxiv.org/abs/2610.38378) | Kuaishou | ads | Online A/B tests on Kuaishou ads against the deployed GR4AD | Revenue +3.07% over GR4AD |
| 2026-09 | [OneBid](https://arxiv.org/abs/2609.21550) | Kuaishou | ads | Kuaishou oCPX ads, fully deployed since May 2026; A/B tests on 33% of traffic. Generates bids, not items | ADVV +2.2% overall; by goal: ROAS +13.1%, purchase +2.5%, activation +1.8% |
| 2026-09 | [UniPolicy](https://arxiv.org/abs/2609.20630) | Meituan | retrieval | A search advertising retrieval system from Meituan (platform not named); 7-day A/B test, traffic share and full rollout not stated | CTR +0.71%, RPS +1.58%, ad revenue +1.32%; P99 latency +2.5% |
| 2026-09 | [GEAR](https://arxiv.org/abs/2609.39327) | ByteDance | retrieval | Douyin Ads, hundreds of millions of daily active users; online A/B tests | No figure in abstract |
| 2026-06 | [RaG](https://arxiv.org/abs/2606.25496) | Kuaishou | ads | Kuaishou advertising; 10-day A/B test with 10% of traffic per arm. Semantic IDs drive nearline generation of personalized ad videos | Ad revenue +1.870% over the production generative baseline, +5.462% over DLRM |
| 2026-06 | [Taiji](https://arxiv.org/abs/2606.03866) | Kuaishou | ranking | Kuaishou advertising, fully deployed since May 2026; one-week A/B test with 10% of traffic per arm. A reasoning LLM writes user features for the ad ranker; it does not generate items | ADVV +2.83%, revenue +3.30%; long-tail users: ADVV +5.26%, revenue +5.32% |
| 2026-05 | [UniVA](https://arxiv.org/abs/2605.05803) | Tencent | ads | WeChat Channels ads, online A/B tests | GMV +1.5% |
| 2026-04 | [JD-BP](https://arxiv.org/abs/2604.05845) | JD | ads | Online A/B tests on JD.com | Ad revenue +4.70%, target cost +6.48% |
| 2026-04 | [MBGR](https://arxiv.org/abs/2604.02684) | Meituan | retrieval | Meituan real-time bidding ads, deployed; one-week A/B test on 30% of traffic. Trained to predict Semantic IDs, but served as embeddings for a retrieval channel and as ranking features | CTCVR +3.98% |
| 2026-03 | [OneRanker](https://arxiv.org/abs/2603.02999) | Tencent | one-model | Fully deployed on WeChat Channels ads | GMV +1.34% |
| 2026-02 | [GR4AD](https://arxiv.org/abs/2602.22732) | Kuaishou | ads | Fully deployed in Kuaishou ads, over 400 million users | Ad revenue up to +4.2% over the DLRM stack |
| 2026-02 | [GRAB](https://arxiv.org/abs/2602.01865) | Baidu | ranking | Full online deployment in Baidu ads | Revenue +3.05%, CTR +3.49% |
| 2026-01 | [MDGR](https://arxiv.org/abs/2601.19501) | Alibaba | retrieval | Ad platform of a leading e-commerce company in Southeast Asia (not named); A/B test with 20% of users per group, January 5 to 12, 2026, full rollout not stated | Ad revenue +1.20%, GMV +3.69%, CTR +2.36% |
| 2025-11 | [GPR](https://arxiv.org/abs/2511.10138) | Tencent | one-model | Fully deployed in WeChat Channels ads | No figure in abstract; reports gains in GMV and CTCVR |
| 2025-08 | [DAS](https://arxiv.org/abs/2508.10584) | Kuaishou | tokenization | Kuaishou advertising, fully deployed; multi-week A/B test on 10% of traffic | eCPM +3.48%, of which +0.79% comes from the generative model and +2.69% from Semantic-ID features; cold start +8.98% |
| 2025-08 | [GRAD](https://arxiv.org/abs/2508.02002) | Meituan | ads | Several Meituan marketing scenarios | GMV +2.18%, ROI +10.68% |
| 2025-07 | [GenCTR (JD)](https://arxiv.org/abs/2507.11246) | JD | ranking | In production on a large e-commerce platform's search ads | No figure in abstract |
| 2025-05 | [EGA-V1](https://arxiv.org/abs/2505.19755) | Meituan | one-model | One generative model replaces the multi-stage ads cascade; A/B test on a low-traffic Meituan ad slot | CTR +5.2%, RPM +13.6%, ROI +3.1% |
| 2025-04 | [RARE](https://arxiv.org/abs/2504.01304) | Tencent | retrieval | Real-world online sponsored search system | Consumption +5.04%, GMV +6.37%, CTR +1.28%, shallow conversions +5.29% |
| 2025-04 | [Semantic ID (Meta Ads)](https://arxiv.org/abs/2504.02137) | Meta | tokenization | Semantic ID features in Meta production Ads Ranking models | Top-line online metric +0.15% |
| 2025-03 | [COBRA](https://arxiv.org/abs/2503.02453) | Baidu | retrieval | Online A/B tests on an advertising platform with over 200 million daily users | No figure in abstract |
| 2025-02 | [URM](https://arxiv.org/abs/2502.03041) | Alibaba | retrieval | Online advertising platform | Core online advertising metric +3% |
<!-- END:reports_ads -->

## Papers

Recent work that reports no clear online gain: benchmarks, open models, serving engines and tokenizers.

<!-- BEGIN:papers -->
| Date | Paper | Org | Stage | What it does |
|---|---|---|---|---|
| 2026-12 | [N-best Verifier for Semantic-ID Generative Retrieval](https://arxiv.org/abs/2612.27573) | Meta | retrieval | Trains a 3-5M-parameter verifier to reorder the beam-search candidates of a frozen Semantic-ID generator. |
| 2026-12 | [Challenges and Solutions: Scaling LLM-Native Generative Retrieval to Large-scale In-Feed Recommendations](https://arxiv.org/abs/2612.27628) | Meta | retrieval | Lessons from scaling an LLM-based generative retriever for in-feed recommendation: reasoning data in pre-training, a recency token, and rolling-window incremental updates. |
| 2026-12 | [Generative Recommendation Is Not Language Processing: Decoupling Item Sequences from Discrete Tokens in Generative Retrieval](https://arxiv.org/abs/2612.29693) | Meta | retrieval | CRISP feeds the history as one dense embedding per item and keeps Semantic IDs for the output only, which shortens the sequence and speeds up inference. |
| 2026-12 | [Generalizable Generative Recommendation with Relationship-Aware Code Indices (GenGR)](https://arxiv.org/abs/2612.40566) | Academic | tokenization | Renumbers each codebook so that nearby codes are similar, then shares training targets and beam-search probability among neighbors. Beam 20 beats plain beam 80 at about a quarter of the time. |
| 2026-12 | [Shared Sparse Semantic IDs for Autoregressive and Parallel Generative Recommendation (LARS–NTB)](https://arxiv.org/abs/2612.41137) · [code](https://github.com/zhangfengshi61-del/data/tree/main/data/LARS-NTB-paper-code-server-20261207) | Academic | tokenization | Uses one dictionary for every Semantic-ID position and picks codes jointly with the Lasso, so a token means the same thing wherever it appears; tokens are then reordered to spread popular items across prefixes. |
| 2026-11 | [RoutingTrie: Metadata Routing for Constrained Generative Retrieval](https://arxiv.org/abs/2611.11016) | Shopify | training-serving | RoutingTrie applies country, stock and shop filters inside beam search; Hit@100 rises from 67.5% to 96.1% over post-filtering, with median latency going from 27.1 to 28.2 ms. |
| 2026-11 | [Efficient Wide-Beam Generative Retrieval with Model-Native Trie Decoding and Shared-Context Attention](https://arxiv.org/abs/2611.22309) | LinkedIn | training-serving | Moves trie-constrained decoding into the model and shares context attention across beams; up to 5.57x throughput for wide-beam generative retrieval. |
| 2026-11 | [RecoGEM: A Serving System for Production-Scale Generative Recommendation](https://arxiv.org/abs/2611.12296) | Kuaishou | training-serving | Serving system for generative recommendation, in production at Kuaishou for over nine months; peak 60,000 QPS at under 80 ms P99. |
| 2026-11 | [ZeroGR: Filtering-First Constrained Decoding for Generative Recommendation](https://arxiv.org/abs/2611.04715) | HKU, Kuaishou | training-serving | GPU constrained decoding that filters out invalid Semantic-ID continuations before scoring them, with an index that can be rebuilt in under a second. |
| 2026-10 | [Beyond Semantic IDs: Atomic Creator Tokens for Large-Scale Generative Recommendation](https://arxiv.org/abs/2611.00323) | Meta | tokenization | ACT gives each popular creator its own LLM token instead of a Semantic ID; offline Recall@15 rises from 23.58% to 43.41%. |
| 2026-08 | [GRACE: Generative Recommender Acceleration Engine for Real-Time Ads Retrieval](https://arxiv.org/abs/2608.00938) | Meta | training-serving | Serving engine for generative ad retrieval with eligibility-aware constrained decoding and wide-beam kernels; decoder latency down 11.1x on GH200. |
| 2026-07 | [TopoGR: Revealing and Preserving Latent Structure of Semantic ID in Generative Recommendation](https://arxiv.org/abs/2607.25216) | Xidian University, Alibaba | tokenization | Binary Semantic IDs whose Hamming distance reflects item similarity, used in input features, soft training targets and candidate re-ranking. |
| 2026-06 | [GR2 Technical Report](https://arxiv.org/abs/2606.31984) | Meta | re-ranking | GR2, an LLM ads re-ranker over Semantic IDs, trained with RL and then distilled to answer without a reasoning trace; +18.7% R@1 over the point-wise baseline. |
| 2026-06 | [OneReason Technical Report](https://arxiv.org/abs/2606.06260) | Kuaishou | one-model | Adds reasoning to OneRec-style models through item-token pre-training, a chain-of-thought SFT format and staged RL. |
| 2026-04 | [Versioned Late Materialization for Ultra-Long Sequence Training in Recommendation Systems at Scale](https://arxiv.org/abs/2604.24806) | Meta | training-serving | Training-data infrastructure that materializes user sequences late, so HSTU-style models can train on much longer histories. |
| 2026-04 | [MTServe: Efficient Serving for Generative Recommendation Models with Hierarchical Caches](https://arxiv.org/abs/2604.22881) | Meituan, NVIDIA | training-serving | Hierarchical GPU and host-memory KV cache for serving generative recommenders; over 3.5x faster than recomputation with a hit ratio above 98%. |
| 2026-03 | [HierarchicalKV: A GPU Hash Table with Cache Semantics for Continuous Online Embedding Storage](https://arxiv.org/abs/2603.17168) | NVIDIA | training-serving | The GPU embedding store behind NVIDIA's DynamicEmb for large GR models; up to 3.9 billion key-value lookups per second on an H100 NVL. |
| 2026-02 | [End-to-End Semantic ID Generation for Generative Advertisement Recommendation](https://arxiv.org/abs/2602.10445) | Tencent | tokenization | UniSID learns ad embeddings and Semantic IDs jointly from raw ad data. |
| 2025-12 | [OpenOneRec Technical Report](https://arxiv.org/abs/2512.24762) | Kuaishou | one-model | Open training pipeline, the RecIF-Bench benchmark and 1.7B and 8B OneRec foundation models. |
<!-- END:papers -->

## Engineering articles

Posts and talks from teams that run GR in production. Figures in the notes are the publisher's own.

<!-- BEGIN:articles -->
| Date | Article | Source | Lang | Note |
|---|---|---|---|---|
| 2026-12 | [Generative Recommendation at Netflix with Semantic IDs](https://netflixtechblog.com/generative-recommendation-at-netflix-with-semantic-ids-8626c8d802f4) | Netflix Technology Blog | en | Adds Semantic IDs to Netflix's LLM recommender and compares autoregressive decoding with parallel prediction. Offline results only; online tests are listed as the next step. |
| 2026-12 | [Meta Long Memory Search Modeling: How Meta Is Scaling Extended History Context for Ads Recommendation Modeling](https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/) | Engineering at Meta | en | Retrieves the relevant parts of very long user histories for ads ranking instead of feeding longer sequences. |
| 2026-11 | [Shopify's generative discovery model](https://shopify.engineering/generative-discovery) | Shopify Engineering | en | One generative model trained on both search and recommendation data produces product candidates as three-token Semantic IDs; companion post to the SID-LLM report. |
| 2026-10 | [SLM 生成式高并发推理引擎：延迟约束下的有效吞吐优化](https://tech.meituan.com/2026/10/15/Small-Language-Model-in-meituan.html) | 美团技术团队 | zh | 为 0.5B 到 1B 小模型自建的推理引擎，已在搜索意图分流、相关性判断和生成式召回等场景验证有效；短 prompt 的 beam search 有效算力利用率约为 SGLang 的 6 倍。 |
| 2026-10 | [GenRecs Tokenization: Transforming Ads Recommendation at Meta with Stable Model Vocabulary](https://engineering.fb.com/2026/10/19/ml-applications/genrecs-tokenization-transforming-ads-recommendation-at-meta-with-stable-model-vocabulary/) | Engineering at Meta | en | Replaces unique ad and product IDs with shared semantic tokens to help cold-start and long-tail items. |
| 2026-10 | [Meta's Generative Ads Model (GEM): Scaling the Central Model and Compute Engine for Frontier Ads AI](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) | Engineering at Meta | en | Merges ads models into one central foundation model; Meta reports +18.9% conversions and +12% CTR. |
| 2026-10 | [Advancing Generative Recommendation Inference: our collaboration with NVIDIA on TensorRT LLM](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm) | Spotify Engineering | en | Extends TensorRT LLM for GR beam search and scoring to cut inference cost. |
| 2026-09 | [MTFM：美团统一推荐基座大模型在外卖多业务场景的落地实践](https://tech.meituan.com/2026/09/22/Meituan-Foundation-Model-for-Recommendation.html) | 美团技术团队 | zh | 在 MTGR 基础上做成覆盖外卖多业务的统一排序基座，文中报告订单提升 2.06% 到 6.68%，推理成本降低 24%。 |
| 2026-09 | [Deploying an HSTU Generative Recommender with NVIDIA Dynamo-Triton](https://developer.nvidia.com/blog/deploying-an-hstu-generative-recommender-with-nvidia-dynamo-triton/) | NVIDIA Technical Blog | en | Takes HSTU from PyTorch to production serving with AOTInductor and a FlexKV cache; up to 5.93x faster for the eight-layer model. |
| 2026-09 | [GR-Inference：面向生成式推荐的推理系统设计与性能评估](https://developer.nvidia.cn/blog/gr-inference-generative-recommendation-inference-system-design-performance-evaluation/) | NVIDIA 技术博客 | zh | Semantic ID 生成式推荐的 beam search 推理系统，拆分 KV cache、GPU 上做 SID 前缀树；吞吐是 SGLang 的 1.50 到 2.53 倍，已在小红书和唯品会上线。 |
| 2026-08 | [美团搜索3.0：LLM 语义表征在排序模型的探索与应用](https://tech.meituan.com/2026/08/20/01-meituan-Query-3.0.html) | 美团技术团队 | zh | 把微调大模型产出的 Query 和商家语义向量接入搜索精排，分三期全量上线；第三期服务零售订单提升 0.32%。 |
| 2026-08 | [From Models to Products: LLMs for Recommendation at Spotify Scale](https://research.atspotify.com/2026/8/from-models-to-products-llms-for-recommendation-at-spotify-scale) | Spotify Research | en | How Spotify takes Semantic-ID generative recommendation to production, including GLIDE for podcasts. |
| 2026-08 | [From User Sequences to Scaling Laws: A Multi-Stage Architecture for Meta's Ads Ranking](https://engineering.fb.com/2026/08/05/ml-applications/from-user-sequences-to-scaling-laws-a-multi-stage-architecture-for-metas-ads-ranking/) | Engineering at Meta | en | Splits the ads sequence model into an offline long-history stage and an online real-time stage. |
| 2026-08 | [How Generative Recommenders Are Redefining RecSys at Scale](https://developer.nvidia.com/blog/how-generative-recommenders-are-redefining-recsys-at-scale/) | NVIDIA Technical Blog | en | NVIDIA's recsys-examples and embedding cache for HSTU and Semantic-ID models; training MFU 31.40% vs 7.65% on two DGX H100 nodes. |
| 2026-07 | [GenRec: Towards LLM-Native Recommendation at Netflix](https://netflixtechblog.com/genrec-towards-llm-native-recommendation-at-netflix-f20be6f643e3) | Netflix Technology Blog | en | How Netflix post-trains its foundation model into an LLM-backed ranker and serves it; blog companion to the GenRec paper. |
| 2026-06 | [From Scoring to Spelling: Rebuilding Ads Retrieval at Instacart](https://tech.instacart.com/from-scoring-to-spelling-rebuilding-ads-retrieval-at-instacart-cf36b4e8d1bb) | Instacart Tech | en | Generative Semantic-ID ad retrieval replaced an encoder scorer; Instacart reports +5% CTR and +34% add-to-carts in an A/B test. |
| 2026-04 | [NVIDIA Platform Delivers Lowest Token Cost Enabled by Extreme Co-Design](https://developer.nvidia.com/blog/nvidia-platform-delivers-lowest-token-cost-enabled-by-extreme-co-design) | NVIDIA Technical Blog | en | MLPerf Inference v6.0 adds DLRMv3, a generative recommendation benchmark; NVIDIA's submission on recsys-examples reaches 99,997 queries per second. |
| 2026-03 | [How LinkedIn Is Improving the Feed to Show More Relevant, Authentic Professional Content](https://news.linkedin.com/2026/ImprovingTheFeed) | LinkedIn Newsroom | en | LinkedIn says feed ranking now uses larger sequence models it calls Generative Recommenders. |
| 2026-03 | [Build Industrial-Scale Generative Recommenders with GPU-Optimized Retrieval and Training (GTC 2026, S81689)](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81689/) | NVIDIA GTC | en | GTC talk on lessons from large GR deployments that merge retrieval and ranking. |
| 2026-03 | [基于 NVIDIA HPC 打造端到端生成式推荐 OneRec 训练 (GTC 2026, S81984)](https://www.nvidia.com/en-us/on-demand/session/gtc26-s81984/) | NVIDIA GTC | zh | 快手 OneRec 团队讲 OneRec 训练在英伟达 GPU 上的单机算力和多机 RDMA 联合优化。 |
| 2026-02 | [The generative recommender behind Shopify's commerce engine](https://shopify.engineering/generative-recommendations) | Shopify Engineering | en | An HSTU-based autoregressive recommender over raw buyer event sequences, serving Shopify storefronts and the Shop app. |
| 2025-12 | [破解集合价值建模与实时推理难题：生成式召回大模型的工业级落地实践](https://hub.baai.ac.cn/view/51060) | 阿里妈妈技术（智源社区转载） | zh | 阿里妈妈搜索广告的三种生成式召回方法（GFlowGR、NEZHA、VALUE），文中报告整体收入提升约 8%。 |
| 2025-11 | [Meta's Generative Ads Model (GEM): The Central Brain Accelerating Ads Recommendation AI Innovation](https://engineering.fb.com/2025/11/10/ml-applications/metas-generative-ads-model-gem-the-central-brain-accelerating-ads-recommendation-ai-innovation/) | Engineering at Meta | en | GEM, an LLM-scale ads foundation model that transfers what it learns to downstream ranking models. |
| 2025-09 | [Semantic IDs for Generative Search and Recommendation](https://research.atspotify.com/2025/9/semantic-ids-for-generative-search-and-recommendation) | Spotify Research | en | Shows that IDs tuned for search or rec alone do poorly in a joint model and proposes shared IDs. |
| 2025-06 | [NVIDIA recsys-examples：生成式推荐系统大规模训练推理的高效实践（上篇）](https://developer.nvidia.cn/blog/nvidia-recsys-generative-recommenders-1) | NVIDIA 技术博客 | zh | 介绍 recsys-examples 如何做大规模 GR 训练与推理，包括 HSTU 算子、混合并行和动态 embedding。 |
| 2025-01 | [NVIDIA TensorRT-LLM 在推荐广告及搜索广告的生成式召回的加速实践](https://developer.nvidia.cn/blog/nvidia-tensorrt-llm-ad-generation/) | NVIDIA 技术博客 | zh | 京东和英伟达合写，京东广告的大模型生成式召回用 TensorRT-LLM 部署，100 ms 时延内吞吐超过基线 5 倍。 |
<!-- END:articles -->

## Datasets

<!-- BEGIN:datasets -->
| Dataset | Domain | Good for |
|---|---|---|
| [Explorer LLM-Rec Competition](https://huggingface.co/datasets/OpenOneRec/Explorer_LLM_Rec_Competition) | Short video, e-commerce, ads and live-streaming (Kuaishou, 2026) | Histories of 500K users (733M records) across four domains, with Semantic IDs and captions for reasoning-based GR |
| [KuaiRecV2](https://github.com/cxli2333/KuaiRecV2) | Short video (Kuaishou, 2026) | A month of logs from 124K users with 8-level Semantic IDs and multimodal embeddings, built for continual-learning and multi-task benchmarks |
| [VK-LSVD](https://huggingface.co/datasets/deepvk/VK-LSVD) | Short video (VK, 2026) | Over 40B interactions from 10M users with content embeddings and a global time split |
| [KuaiSearch](https://github.com/benchen4395/KuaiSearch) | E-commerce search (Kuaishou, 2026) | Real queries and products for generative search across recall, ranking and relevance |
| [OpenOneRec-RecIF](https://huggingface.co/datasets/OpenOneRec/OpenOneRec-RecIF) | Short video, ads and e-commerce (Kuaishou, 2025) | Multi-domain behavior with item-to-Semantic-ID maps for GR foundation models |
| [TencentGR-10M](https://huggingface.co/datasets/TAAC2025/TencentGR-10M) | Advertising (Tencent, 2025) | All-modality generative ad recommendation with multimodal embeddings |
| [Yambda-5B](https://huggingface.co/datasets/yandex/yambda) | Music streaming (Yandex, 2025) | About 4.79B interactions with audio embeddings for long-sequence GR and scaling studies |
| [Qilin](https://github.com/RED-Search/Qilin) | Multimodal search and feed (Xiaohongshu, SIGIR 2025) | Search and recommendation sessions in one log, for joint generative search and rec |
| [IntTravel](https://github.com/DreamX-Rec/IntTravel) | Travel and local services (Amap, 2026) | Multi-task travel recommendation data with a generative baseline |
| [KuaiRand](https://github.com/chongminggao/KuaiRand) | Short video (Kuaishou) | Unbiased sequential recommendation; videos exposed at random |
| [KuaiRec](https://github.com/chongminggao/KuaiRec) | Short video (Kuaishou) | Fully observed user-item matrix for offline evaluation |
| [Tenrec](https://github.com/yuangh-x/2022-NIPS-Tenrec) | Multi-scenario feeds (Tencent) | Benchmarking across several recommendation tasks (NeurIPS 2022) |
| [MicroLens](https://github.com/westlake-repl/MicroLens) | Short video | Raw text, audio, image and video for multimodal Semantic IDs |
| [PixelRec](https://github.com/westlake-repl/PixelRec) | Content feeds | Large-scale multimodal recommendation with raw images |
| [Amazon Reviews 2023](https://github.com/hyp1231/AmazonReviews2023) | E-commerce | Processing scripts and BLaIR checkpoints for the most common GR benchmark data |
<!-- END:datasets -->

## Open-source code

✅ marks code released by the paper's authors or their organization. Stars refresh weekly.

<!-- BEGIN:code -->
| Repo | Implements | Official | Stars |
|---|---|---|---|
| [meta-recsys/generative-recommenders](https://github.com/meta-recsys/generative-recommenders) | HSTU (Meta) | ✅ | 2047 |
| [AkaliKong/MiniOneRec](https://github.com/AkaliKong/MiniOneRec) | Minimal OneRec reproduction |  | 2024 |
| [datawhalechina/torch-rechub](https://github.com/datawhalechina/torch-rechub) | PyTorch recommendation framework with HSTU, HLLM and TIGER implementations |  | 1249 |
| [Kuaishou-OneRec/OpenOneRec](https://github.com/Kuaishou-OneRec/OpenOneRec) | Open GR foundation model and benchmark (Kuaishou) | ✅ | 1004 |
| [EdoardoBotta/RQ-VAE-Recommender](https://github.com/EdoardoBotta/RQ-VAE-Recommender) | TIGER (RQ-VAE Semantic IDs, generative retrieval) |  | 862 |
| [snap-research/GRID](https://github.com/snap-research/GRID) | GR framework with Semantic IDs (Snap) | ✅ | 777 |
| [bytedance/HLLM](https://github.com/bytedance/HLLM) | Hierarchical LLMs for item and user modeling (ByteDance) | ✅ | 621 |
| [alibaba/TorchEasyRec](https://github.com/alibaba/TorchEasyRec) | Alibaba recsys framework with HSTU, ULTRA-HSTU, HSTU-OneRank and HSTU-Match models | ✅ | 504 |
| [NVIDIA/recsys-examples](https://github.com/NVIDIA/recsys-examples) | NVIDIA reference for HSTU training and inference (TorchRec, Megatron-Core, paged KV cache) and a Semantic-ID GR example | ✅ | 374 |
| [wangshy31/OneRec-Think](https://github.com/wangshy31/OneRec-Think) | OneRec-Think | ✅ | 290 |
| [vllm-project/vllm-gr](https://github.com/vllm-project/vllm-gr) | Efficient inference for GR models | ✅ | 280 |
| [XiaoLongtaoo/TIGER](https://github.com/XiaoLongtaoo/TIGER) | TIGER in PyTorch (RQ-VAE Semantic IDs plus seq2seq) |  | 273 |
| [selous123/al_sid](https://github.com/selous123/al_sid) | FORGE: Semantic IDs for industrial generative retrieval (KDD 2026) | ✅ | 246 |
| [kaipengm2/2025-tencent-advertising-algorithm-competition-finalist](https://github.com/kaipengm2/2025-tencent-advertising-algorithm-competition-finalist) | Finalist solution, 2025 Tencent Advertising Algorithm Competition (all-modality GR) |  | 214 |
| [NVIDIA-Merlin/HierarchicalKV](https://github.com/NVIDIA-Merlin/HierarchicalKV) | NVIDIA GPU hash table for embeddings, used by DynamicEmb in recsys-examples (HierarchicalKV paper) | ✅ | 211 |
| [HonghuiBao2000/LETTER](https://github.com/HonghuiBao2000/LETTER) | Learnable item tokenization (CIKM 2024) | ✅ | 198 |
| [snailma0229/GR](https://github.com/snailma0229/GR) | Generative regression for watch-time prediction (WWW 2026) | ✅ | 191 |
| [benchen4395/onesearch-family](https://github.com/benchen4395/onesearch-family) | OneSearch and OneSearch-V2, Kuaishou's end-to-end generative e-commerce search | ✅ | 183 |
| [AMAP-ML/DreamX-Rec](https://github.com/AMAP-ML/DreamX-Rec) | DreamX-Rec series of GR models (Amap) | ✅ | 178 |
| [eugeneyan/semantic-ids-llm](https://github.com/eugeneyan/semantic-ids-llm) | Tutorial code for an LLM-recommender hybrid on Semantic IDs |  | 150 |
| [phonism/genrec](https://github.com/phonism/genrec) | PyTorch GR toolkit with RQ-VAE Semantic IDs, Transformer retrieval and distributed training |  | 150 |
| [facebookresearch/RPG_KDD2025](https://github.com/facebookresearch/RPG_KDD2025) | RPG (KDD 2025): parallel generation of long Semantic IDs | ✅ | 149 |
| [WestbrookLong/OneTrans_Pytorch](https://github.com/WestbrookLong/OneTrans_Pytorch) | OneTrans in PyTorch |  | 124 |
| [sohu-mptc/FlashRec](https://github.com/sohu-mptc/FlashRec) | CUDA-graph inference engine for wide beam search over Semantic IDs (Sohu) | ✅ | 80 |
| [junchen-fu/DIGER](https://github.com/junchen-fu/DIGER) | Differentiable Semantic IDs, an end-to-end learnable tokenizer | ✅ | 72 |
| [cynthia-shengjia/Generative-Recommendation-Benchmark](https://github.com/cynthia-shengjia/Generative-Recommendation-Benchmark) | Generative recommendation benchmark (ZLST-Project) | ✅ | 69 |
| [Jamesding000/MemGen-GR](https://github.com/Jamesding000/MemGen-GR) | How Well Does Generative Recommendation Generalize? (KDD 2026 oral) | ✅ | 52 |
| [Gabriel-reina/ReSID](https://github.com/Gabriel-reina/ReSID) | ReSID long-tail generative retrieval (Alibaba) | ✅ | 20 |
<!-- END:code -->

## Foundations

Work from before 2025 that later systems build on.

<!-- BEGIN:foundations -->
| Date | Work | Org | Stage | Note |
|---|---|---|---|---|
| 2024-11 | [KuaiFormer](https://arxiv.org/abs/2411.10057) | Kuaishou | retrieval | No figure in abstract; reports higher average daily usage time |
| 2024-11 | [LEADRE](https://arxiv.org/abs/2411.13789) | Tencent | retrieval | GMV +1.57% and +1.17% for served users |
| 2024-09 | [HLLM](https://arxiv.org/abs/2409.12740) | ByteDance | ranking | No figure in abstract |
| 2024-05 | [LEARN](https://arxiv.org/abs/2405.03988) | Kuaishou | ranking | No figure in abstract |
| 2024-05 | [LLM Interest Exploration](https://arxiv.org/abs/2405.16363) | Google | retrieval | No figure in abstract |
| 2024-05 | [Learnable Item Tokenization for Generative Recommendation (LETTER)](https://arxiv.org/abs/2405.07314) | Academic | tokenization | Learnable tokenizer that adds collaborative signals and code diversity to Semantic IDs. |
| 2024-02 | [HSTU](https://arxiv.org/abs/2402.17152) | Meta | ranking | Online A/B +12.4% (1.5T-parameter model); up to +65.8% NDCG offline |
| 2023-05 | [Recommender Systems with Generative Retrieval (TIGER)](https://arxiv.org/abs/2305.05065) | Google | tokenization | RQ-VAE Semantic IDs plus a seq2seq model that decodes the next item's ID. |
<!-- END:foundations -->

## Pipeline stages

Each entry carries one stage tag.

| Tag | Covers |
|---|---|
| `tokenization` | Turning items, users or ads into tokens: Semantic IDs, RQ-VAE, learned codebooks |
| `retrieval` | Generating candidates instead of looking them up |
| `pre-ranking` / `ranking` | Sequence-first and scaled ranking models that replace DLRMs |
| `re-ranking` | Generating the final slate as a whole |
| `one-model` | One generative model in place of the retrieval-ranking cascade |
| `training-serving` | Training systems, inference engines, latency and cost |
| `search` / `ads` | End-to-end systems that span a whole search or ads pipeline, including bidding |

## How entries are chosen

- **Deployed means the authors say so.** A system goes under Deployed systems only if the paper reports an online A/B test or production traffic. The list does not verify this independently.
- **Numbers come from the source.** Each gain is quoted from the linked paper. When an entry was checked against the abstract only and it gives no figure, the entry says "No figure in abstract".
- **Company names come from the paper.** The abstract, the title or the author affiliations on the first page. Taobao, Tmall and Alibaba stay separate when a paper names them that way, so the company count treats them as three.
- **One source of truth.** All entries live in [`data/`](data). [`scripts/render_readme.py`](scripts/render_readme.py) builds the tables above and [`scripts/build_site.py`](scripts/build_site.py) builds the website. CI fails if the README and the data disagree, and a weekly job refreshes stars and checks links.

## Related lists

- [Doragd/Algorithm-Practice-in-Industry](https://github.com/Doragd/Algorithm-Practice-in-Industry): industrial search, ads and recommendation articles, mostly in Chinese.
- [uestc-huangyw/Awesome-Generative-Recommendation](https://github.com/uestc-huangyw/Awesome-Generative-Recommendation): industry-oriented GR papers.
- [HaFred/awesome-generative-recsys](https://github.com/HaFred/awesome-generative-recsys): daily arXiv feed of GR papers.
- [WLiK/LLM4Rec-Awesome-Papers](https://github.com/WLiK/LLM4Rec-Awesome-Papers) and [CHIANGEL/Awesome-LLM-for-RecSys](https://github.com/CHIANGEL/Awesome-LLM-for-RecSys): LLMs for recommendation.
- [gabriben/awesome-generative-information-retrieval](https://github.com/gabriben/awesome-generative-information-retrieval): generative IR and search.

## Contributing

Add an entry to the matching file in [`data/`](data), run `python scripts/render_readme.py`, and open a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) lists the fields. To suggest an entry without editing files, open an issue with the **Add an entry** template.

## License

[MIT](LICENSE)
