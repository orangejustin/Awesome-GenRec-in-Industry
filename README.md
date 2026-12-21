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
<sub>92 deployed systems · 20 companies · 11 papers · 23 articles · 14 datasets · 28 code repos · newest entry 2026-12 · <a href="#how-entries-are-chosen">how entries are chosen</a></sub>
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

Systems whose authors report an online A/B test or production traffic, newest first. Gains are quoted from each paper's abstract. Read each gain against that paper's own baseline; figures in different rows are not comparable.

### Recommendation

<!-- BEGIN:reports_rec -->
| Date | System | Company | Stage | Deployment | Reported online gain |
|---|---|---|---|---|---|
| 2026-12 | [OPERA](https://arxiv.org/abs/2612.12810) | Taobao | ranking | Taobao video feed; one pass ranks and allocates heterogeneous content. The core model is discriminative, with a generative re-ranker as one of the proposers; traffic share not disclosed | Consumption PV +5.70%, effective consumption PV +13.36%, IPV +12.01% |
| 2026-12 | [SCENE](https://arxiv.org/abs/2612.10396) | Meta | retrieval | I2I retrieval on Meta's short-video platform; MLLM embedding service for cold-start videos, reasoning used in training only | Watch time +31.5% on I2I retrieval traffic, +3.6% overall |
| 2026-11 | [MT-STAR](https://arxiv.org/abs/2611.36946) | Meituan | retrieval | Fully deployed across Meituan's hotel business for generative POI retrieval; A/B traffic share not stated | OC +1.74%, UV_CTCVR +0.26% |
| 2026-11 | [LazUnirec](https://arxiv.org/abs/2611.32590) | Alibaba | one-model | Alibaba International; one-week A/B test on 10% of traffic. One discriminative backbone serves retrieval and ranking | Trigger-free feed: IPV +5.25%, orders +5.75%, GMV +4.01%; trigger-based feed: IPV +4.01%, orders +4.64%, GMV +3.06% |
| 2026-11 | [MARS](https://arxiv.org/abs/2611.24006) | Taobao | one-model | Three months across Taobao marketing scenarios with over 10M DAU, 5% buckets; a fine-tuned small LLM generates per-user pipeline configurations near-line | V2P +2.24% to +5.22% and GMV +4.83% to +7.34% on purchase scenarios |
| 2026-11 | [TriGen](https://arxiv.org/abs/2611.16395) | Alibaba | retrieval | Alibaba International product-detail-page feed in six Southeast Asian markets, fully deployed since July 2026 | Revenue +3.27%, GMV +0.90% (traffic-weighted across markets; GMV fell in two of the six) |
| 2026-11 | [SepLRM](https://arxiv.org/abs/2611.10356) | ByteDance | ranking | Shared encoder with per-vertical decoders (discriminative); A/B tests on GIP Advertising (20% of traffic, 9 days) and Douyin E-commerce (30%, 14 days) | GIP ads: ADSS +1.961%, ADVV +2.107%; Douyin E-commerce GMV per user: short video +4.8077%, live +0.3524% |
| 2026-11 | [SID-LLM](https://arxiv.org/abs/2611.08804) | Shopify | retrieval | Home feed A/B test for recommendation; in search, a retriever and ranker features are in production (no search figures reported) | Home feed: attributed orders +7.95%, converting users +8.60%, conversion rate +9.85% |
| 2026-11 | [OneTrans-GSR](https://arxiv.org/abs/2611.04720) | ByteDance | re-ranking | Deployed at full traffic in ByteDance's global e-commerce recommendation | GMV per user +2.63%, advertiser value +2.06%, repurchase rate +2.03%; serving latency -13% |
| 2026-11 | [UAGR](https://arxiv.org/abs/2611.02981) | Kuaishou | retrieval | Fully deployed in Kuaishou short-video recommendation since September 2026 | App usage time +0.074%, video watch time +0.206%, video views +0.164% |
| 2026-11 | [RedMall](https://arxiv.org/abs/2611.08519) | Xiaohongshu | one-model | Online A/B tests in e-commerce recommendation and ads scenarios | ADVV +2.24%, CTR +0.59%, GMV +1.08%, daily active buyers +0.95% |
| 2026-10 | [UGR](https://arxiv.org/abs/2610.39426) | Alibaba | re-ranking | Taobao "Guess You Like" feed; A/B test on at least 5% of traffic for over 14 days, full rollout not stated | GMV +2.10%, transaction volume +3.29%, core IPV +1.76%, click UV +1.32% |
| 2026-10 | [PinGER](https://arxiv.org/abs/2610.33435) | Pinterest | retrieval | A/B tests against PinRec on Related Pins and notifications | Related Pins: site-wide saves +0.61%, grid clicks +0.94%, saves of Pins under 28 days old +3.60%; notifications: email clicks +0.90% |
| 2026-09 | [GRP v0.1](https://arxiv.org/abs/2609.36688) | Snap | one-model | Short-video surface; moved from an extra retrieval source to replacing sources and bypassing the early and late rankers | Retrieval only: view time +0.46%, shares +0.77%; with ranker bypass: view time +0.82%, shares +2.56% |
| 2026-09 | [OneTrans-V2](https://arxiv.org/abs/2609.28589) | ByteDance | one-model | Deployed across retrieval, pre-ranking and ranking in a large industrial recommender | GMV +9.74%; 3.2x the throughput of the cascade it replaces on the same hardware |
| 2026-09 | [TGR](https://arxiv.org/abs/2609.00986) | Tencent | one-model | Several Tencent production surfaces (ranking, generative retrieval and reasoning modules) | CCFormer: CTR +3.57%, ad revenue +1.71%; HiGR: watch time up to +1.22%; TGR-Reason: effective consumption +1.75% |
| 2026-08 | [OGR](https://arxiv.org/abs/2608.17613) | Kuaishou | one-model | Online A/B test on Kuaishou | Effective views +1.120% |
| 2026-08 | [GenRec (Netflix)](https://arxiv.org/abs/2608.10257) | Netflix | ranking | Large-scale A/B test against the production ranker | No figure in abstract; reports significant offline and online gains |
| 2026-08 | [PushDualGen](https://arxiv.org/abs/2608.07989) | Kuaishou | retrieval | Deployed in Kuaishou push recommendation | Effective play rate +8.50%; dissatisfaction rate -37.70% |
| 2026-07 | [WHALE](https://arxiv.org/abs/2607.17017) | Meta | ranking | Deployed ranking model that joins Wukong feature interaction with HSTU sequence modeling (discriminative); metrics are anonymized | Primary metric +0.113%, Metric 1 +0.824%, Metric 2 +1.820% |
| 2026-07 | [Multi-Decoder OneRec](https://arxiv.org/abs/2607.26500) | Kuaishou | retrieval | 7-day production A/B test on Kwai short video | App usage time per device +0.37%, Day-7 retained users +0.19%, cold-start new content +2.09% |
| 2026-07 | [SnapLGR](https://arxiv.org/abs/2607.28895) | Snap | retrieval | Launched in Snapchat content recommendation; live A/B test against a TIGER-style generative retrieval baseline; served with TensorRT-LLM beam search | View time +0.37%, time spent +0.09% |
| 2026-06 | [Gryphon](https://arxiv.org/abs/2606.08604) | Yandex | retrieval | 7-day A/B test on a music service as the only candidate source, replacing 15+ generators and pre-ranking | Total listening time +0.25% (not significant) with a much simpler stack |
| 2026-06 | [TokenMinds](https://arxiv.org/abs/2606.25147) | Google | tokenization | Live A/B tests on YouTube's main ranking surfaces | No online figure in abstract; shared Semantic-ID vocabulary cuts upstream training and serving compute by 50% and 31% |
| 2026-05 | [UniPinRec](https://arxiv.org/abs/2606.00422) | Pinterest | one-model | Production on Pinterest core surfaces | Engagement about +1%; serving latency -11.1%; QPS +63.6% |
| 2026-04 | [GenRec (JD)](https://arxiv.org/abs/2604.14878) | JD | retrieval | JD App; month-long online A/B tests | Clicks +9.5%, transactions +8.7% over the existing pipeline |
| 2026-04 | [UniRec](https://arxiv.org/abs/2604.12234) | Shopee | retrieval | Deployed on Shopee | PVCTR +5.37%, orders +4.76%, GMV +5.60% |
| 2026-04 | [Snapchat SIDs](https://arxiv.org/abs/2604.03949) | Snap | tokenization | SID variants launched in multiple Snapchat production models | No figure in abstract; reports positive metrics impact |
| 2026-03 | [GLIDE](https://arxiv.org/abs/2603.17540) | Spotify | retrieval | Spotify home; large online A/B tests with millions of users | Non-habitual podcast streaming up to +5.4%; new-show discovery up to +14.3% |
| 2026-02 | [ULTRA-HSTU](https://arxiv.org/abs/2602.16986) | Meta | ranking | Deployed in production, serving billions of users daily | Consumption and engagement +4% to +8%; 5x faster training scaling, 21x faster inference scaling |
| 2025-12 | [RecGPT-V2](https://arxiv.org/abs/2512.14503) | Taobao | retrieval | Online A/B tests on Taobao | +2.98% CTR, +3.71% IPV, +2.19% TV, +11.46% NER |
| 2025-10 | [OneTrans](https://arxiv.org/abs/2510.26104) | ByteDance | ranking | Online A/B tests | +5.68% per-user GMV |
| 2025-10 | [OneRec-Think](https://arxiv.org/abs/2510.11639) · [code](https://github.com/wangshy31/OneRec-Think) | Kuaishou | one-model | Deployed on Kuaishou | App Stay Time +0.159% |
| 2025-10 | [PLUM](https://arxiv.org/abs/2510.07784) | Google | retrieval | Deployed to billions of YouTube users | No figure in abstract; reports large retrieval gains over the production embedding-table model |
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
| 2026-11 | [OneQuery](https://arxiv.org/abs/2611.33653) | Alibaba | search | Deployed on AliExpress search; offline cache for head queries and a distilled student model for tail queries | L2P +0.5%, side-by-side relevance +0.8 points |
| 2026-10 | [PailitaoMMSearch2.0](https://arxiv.org/abs/2610.36958) | Taobao | search | Taobao Pailitao; 14-day A/B test on about 10% of traffic, then full rollout | Multimodal Search: GMV +8.94%, transactions +27.04%, IPV +17.90% |
| 2026-10 | [SID-Map](https://arxiv.org/abs/2610.26105) | Tmall | tokenization | Three-week online A/B test on the Tmall app | UCTCVR +0.29%, GMV +1.16% |
| 2026-09 | [VARG](https://arxiv.org/abs/2609.14493) | Tmall | retrieval | Tmall app search; 14-day A/B test on 20% of traffic | GMV +1.45%, per-user IPV +0.22%, PCTR +0.31% |
| 2026-07 | [TSGR](https://arxiv.org/abs/2607.18796) | Taobao | retrieval | Fully deployed in Taobao Search; one model is both retriever and pre-ranker | IPV +0.43%, transactions +1.12%, GMV +1.64% |
| 2026-07 | [Pailitao-MMSearch](https://arxiv.org/abs/2607.17499) | Taobao | search | Taobao Pailitao image search, against the previous multimodal pipeline | GMV up to +13.61%, transactions +8.21% |
| 2026-05 | [CQ-SID](https://arxiv.org/abs/2605.14434) | Tmall | retrieval | Tmall app search; generative recall runs as a production channel | GMV +1.15%, UCTCVR +0.40%; the channel drives 72.63% of purchases |
| 2026-03 | [OneSearch-V2](https://arxiv.org/abs/2603.24422) · [code](https://github.com/benchen4395/onesearch-family) | Kuaishou | search | Online A/B in e-commerce search, with no extra inference cost | Item CTR +3.98%, buyers +2.07%, orders +2.11% |
| 2026-03 | [GenFacet](https://arxiv.org/abs/2603.19665) | JD | retrieval | Online A/B on JD.com (facet generation and query rewriting) | Facet CTR +42.0%, UCVR +2.0% |
| 2026-03 | [EASP](https://arxiv.org/abs/2603.15262) | JD | retrieval | Deployed in JD.com AI Search for complex queries; online A/B | No figure in abstract; reports lifts in UCVR and GMV |
| 2026-01 | [LEAPS](https://arxiv.org/abs/2601.05513) | Taobao | retrieval | Taobao AI Search since August 2025, hundreds of millions of users a month | No figure in abstract |
| 2025-09 | [OneSearch](https://arxiv.org/abs/2509.03236) · [code](https://github.com/benchen4395/onesearch-family) | Kuaishou | search | Several Kuaishou search scenarios; online A/B | Item CTR +1.67%, buyers +2.40%, orders +3.22%; OPEX -75.40% |
| 2025-06 | [OneSug](https://arxiv.org/abs/2506.06913) | Kuaishou | search | All traffic of Kuaishou e-commerce search for over a month | CTR +2.01%, orders +2.04%, revenue +1.69% |
| 2025-04 | [GRAM](https://arxiv.org/abs/2504.01403) | JD | retrieval | Online A/B tests in e-commerce search | No figure in abstract |
<!-- END:reports_search -->

### Advertising

<!-- BEGIN:reports_ads -->
| Date | System | Company | Stage | Deployment | Reported online gain |
|---|---|---|---|---|---|
| 2026-12 | [GRAM-RR](https://arxiv.org/abs/2612.12974) | JD | one-model | 9-day A/B test on 5% of live search traffic for search ads; full rollout not stated | Ad revenue +1.15%, impressions +0.32%, CTR +0.30%, CPC +0.51% |
| 2026-12 | [BAD](https://arxiv.org/abs/2612.07775) | Alibaba | retrieval | Alibaba International ad recommendation platform; 5-day A/B test on 10% of users | Revenue +1.26%, CTR +1.03%, GMV +0.42% |
| 2026-12 | [RLEF](https://arxiv.org/abs/2612.03359) | Meta | retrieval | Two launches in App Ads retrieval; an RL-trained LLM writes semantic profiles for dense retrieval (no Semantic ID generation) | Launch 1 topline +2.1%, conversion rate +1.0%; launch 2 a further +2.79% topline, +0.8% conversion rate (bundled with a candidate-ordering update) |
| 2026-11 | [OmniPreRank](https://arxiv.org/abs/2611.40289) | Taobao | pre-ranking | Fully deployed for ads pre-ranking at Taobao and Tmall (discriminative model) at 45 ms P99 | RPM +2.14%, ROI +1.09%, CTR +1.34%; 36.7% fewer prediction machines |
| 2026-11 | [ReSID](https://arxiv.org/abs/2611.16404) · [code](https://github.com/Gabriel-reina/ReSID) | Alibaba | retrieval | Alibaba International e-commerce advertising platform; A/B test on 15% of traffic, fully deployed since July 2026 | Ad revenue +1.3%, CTR +1.1%, GMV +0.8%, long-tail exposure share +4.0% |
| 2026-11 | [TS-GEAR](https://arxiv.org/abs/2611.12180) | Taobao | retrieval | Taobao Shangou search ads, over 150 million queries a day (0.1B backbone) | Ad impressions +3.8%, ad revenue +4.2% |
| 2026-11 | [TUGB](https://arxiv.org/abs/2611.09091) | JD | ads | Full deployment on JD Search Ads | Cost +2.32%, target cost +3.57% |
| 2026-10 | [GR4AD-X](https://arxiv.org/abs/2610.38378) | Kuaishou | ads | Online A/B tests on Kuaishou ads against the deployed GR4AD | Revenue +3.07% over GR4AD |
| 2026-09 | [GEAR](https://arxiv.org/abs/2609.39327) | ByteDance | retrieval | Douyin Ads, hundreds of millions of daily active users; online A/B tests | No figure in abstract |
| 2026-05 | [UniVA](https://arxiv.org/abs/2605.05803) | Tencent | ads | WeChat Channels ads, online A/B tests | GMV +1.5% |
| 2026-04 | [JD-BP](https://arxiv.org/abs/2604.05845) | JD | ads | Online A/B tests on JD.com | Ad revenue +4.70%, target cost +6.48% |
| 2026-03 | [OneRanker](https://arxiv.org/abs/2603.02999) | Tencent | one-model | Fully deployed on WeChat Channels ads | GMV +1.34% |
| 2026-02 | [GR4AD](https://arxiv.org/abs/2602.22732) | Kuaishou | ads | Fully deployed in Kuaishou ads, over 400 million users | Ad revenue up to +4.2% over the DLRM stack |
| 2026-02 | [GRAB](https://arxiv.org/abs/2602.01865) | Baidu | ranking | Full online deployment in Baidu ads | Revenue +3.05%, CTR +3.49% |
| 2025-11 | [GPR](https://arxiv.org/abs/2511.10138) | Tencent | one-model | Fully deployed in WeChat Channels ads | No figure in abstract; reports gains in GMV and CTCVR |
| 2025-08 | [GRAD](https://arxiv.org/abs/2508.02002) | Meituan | ads | Several Meituan marketing scenarios | GMV +2.18%, ROI +10.68% |
| 2025-07 | [GenCTR (JD)](https://arxiv.org/abs/2507.11246) | JD | ranking | In production on a large e-commerce platform's search ads | No figure in abstract |
| 2025-05 | [EGA-V1](https://arxiv.org/abs/2505.19755) | Meituan | one-model | One generative model replaces the multi-stage ads cascade; A/B test on a low-traffic Meituan ad slot | CTR +5.2%, RPM +13.6%, ROI +3.1% |
| 2025-04 | [RARE](https://arxiv.org/abs/2504.01304) | Tencent | retrieval | Real-world online sponsored search system | Consumption +5.04%, GMV +6.37%, CTR +1.28%, shallow conversions +5.29% |
| 2025-04 | [Semantic ID (Meta Ads)](https://arxiv.org/abs/2504.02137) | Meta | tokenization | Semantic ID features in Meta production Ads Ranking models | Top-line online metric +0.15% |
| 2025-03 | [COBRA](https://arxiv.org/abs/2503.02453) | Baidu | retrieval | Online A/B tests on an advertising platform with over 200 million daily users | No figure in abstract |
| 2025-02 | [URM](https://arxiv.org/abs/2502.03041) | Alibaba | retrieval | Online advertising platform | Core online advertising metric +3% |
<!-- END:reports_ads -->

## Papers

Recent work without an online claim in the abstract: benchmarks, open models, serving engines and tokenizers.

<!-- BEGIN:papers -->
| Date | Paper | Org | Stage | What it does |
|---|---|---|---|---|
| 2026-11 | [Efficient Wide-Beam Generative Retrieval with Model-Native Trie Decoding and Shared-Context Attention](https://arxiv.org/abs/2611.22309) | LinkedIn | training-serving | Moves trie-constrained decoding into the model and shares context attention across beams; up to 5.57x throughput for wide-beam generative retrieval. |
| 2026-11 | [RecoGEM: A Serving System for Production-Scale Generative Recommendation](https://arxiv.org/abs/2611.12296) | Kuaishou | training-serving | Serving system for generative recommendation, in production at Kuaishou for over nine months; peak 60,000 QPS at under 80 ms P99. |
| 2026-08 | [GRACE: Generative Recommender Acceleration Engine for Real-Time Ads Retrieval](https://arxiv.org/abs/2608.00938) | Meta | training-serving | Serving engine for generative ad retrieval with eligibility-aware constrained decoding and wide-beam kernels; decoder latency down 11.1x on GH200. |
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
| 2026-12 | [Meta Long Memory Search Modeling: How Meta Is Scaling Extended History Context for Ads Recommendation Modeling](https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/) | Engineering at Meta | en | Retrieves the relevant parts of very long user histories for ads ranking instead of feeding longer sequences. |
| 2026-11 | [Shopify's generative discovery model](https://shopify.engineering/generative-discovery) | Shopify Engineering | en | One generative model trained on both search and recommendation data produces product candidates as three-token Semantic IDs; companion post to the SID-LLM report. |
| 2026-10 | [GenRecs Tokenization: Transforming Ads Recommendation at Meta with Stable Model Vocabulary](https://engineering.fb.com/2026/10/19/ml-applications/genrecs-tokenization-transforming-ads-recommendation-at-meta-with-stable-model-vocabulary/) | Engineering at Meta | en | Replaces unique ad and product IDs with shared semantic tokens to help cold-start and long-tail items. |
| 2026-10 | [Meta's Generative Ads Model (GEM): Scaling the Central Model and Compute Engine for Frontier Ads AI](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) | Engineering at Meta | en | Merges ads models into one central foundation model; Meta reports +18.9% conversions and +12% CTR. |
| 2026-10 | [Advancing Generative Recommendation Inference: our collaboration with NVIDIA on TensorRT LLM](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm) | Spotify Engineering | en | Extends TensorRT LLM for GR beam search and scoring to cut inference cost. |
| 2026-09 | [MTFM：美团统一推荐基座大模型在外卖多业务场景的落地实践](https://tech.meituan.com/2026/09/22/Meituan-Foundation-Model-for-Recommendation.html) | 美团技术团队 | zh | 在 MTGR 基础上做成覆盖外卖多业务的统一排序基座，文中报告订单提升 2.06% 到 6.68%，推理成本降低 24%。 |
| 2026-09 | [Deploying an HSTU Generative Recommender with NVIDIA Dynamo-Triton](https://developer.nvidia.com/blog/deploying-an-hstu-generative-recommender-with-nvidia-dynamo-triton/) | NVIDIA Technical Blog | en | Takes HSTU from PyTorch to production serving with AOTInductor and a FlexKV cache; up to 5.93x faster for the eight-layer model. |
| 2026-09 | [GR-Inference：面向生成式推荐的推理系统设计与性能评估](https://developer.nvidia.cn/blog/gr-inference-generative-recommendation-inference-system-design-performance-evaluation/) | NVIDIA 技术博客 | zh | Semantic ID 生成式推荐的 beam search 推理系统，拆分 KV cache、GPU 上做 SID 前缀树；吞吐是 SGLang 的 1.50 到 2.53 倍，已在小红书和唯品会上线。 |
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
| [AkaliKong/MiniOneRec](https://github.com/AkaliKong/MiniOneRec) | Minimal OneRec reproduction |  | 2018 |
| [datawhalechina/torch-rechub](https://github.com/datawhalechina/torch-rechub) | PyTorch recommendation framework with HSTU, HLLM and TIGER implementations |  | 1249 |
| [Kuaishou-OneRec/OpenOneRec](https://github.com/Kuaishou-OneRec/OpenOneRec) | Open GR foundation model and benchmark (Kuaishou) | ✅ | 1001 |
| [EdoardoBotta/RQ-VAE-Recommender](https://github.com/EdoardoBotta/RQ-VAE-Recommender) | TIGER (RQ-VAE Semantic IDs, generative retrieval) |  | 861 |
| [snap-research/GRID](https://github.com/snap-research/GRID) | GR framework with Semantic IDs (Snap) | ✅ | 775 |
| [bytedance/HLLM](https://github.com/bytedance/HLLM) | Hierarchical LLMs for item and user modeling (ByteDance) | ✅ | 620 |
| [alibaba/TorchEasyRec](https://github.com/alibaba/TorchEasyRec) | Alibaba recsys framework with HSTU, ULTRA-HSTU, HSTU-OneRank and HSTU-Match models | ✅ | 503 |
| [NVIDIA/recsys-examples](https://github.com/NVIDIA/recsys-examples) | NVIDIA reference for HSTU training and inference (TorchRec, Megatron-Core, paged KV cache) and a Semantic-ID GR example | ✅ | 375 |
| [wangshy31/OneRec-Think](https://github.com/wangshy31/OneRec-Think) | OneRec-Think | ✅ | 289 |
| [XiaoLongtaoo/TIGER](https://github.com/XiaoLongtaoo/TIGER) | TIGER in PyTorch (RQ-VAE Semantic IDs plus seq2seq) |  | 273 |
| [vllm-project/vllm-gr](https://github.com/vllm-project/vllm-gr) | Efficient inference for GR models | ✅ | 268 |
| [selous123/al_sid](https://github.com/selous123/al_sid) | FORGE: Semantic IDs for industrial generative retrieval (KDD 2026) | ✅ | 246 |
| [kaipengm2/2025-tencent-advertising-algorithm-competition-finalist](https://github.com/kaipengm2/2025-tencent-advertising-algorithm-competition-finalist) | Finalist solution, 2025 Tencent Advertising Algorithm Competition (all-modality GR) |  | 214 |
| [NVIDIA-Merlin/HierarchicalKV](https://github.com/NVIDIA-Merlin/HierarchicalKV) | NVIDIA GPU hash table for embeddings, used by DynamicEmb in recsys-examples (HierarchicalKV paper) | ✅ | 211 |
| [HonghuiBao2000/LETTER](https://github.com/HonghuiBao2000/LETTER) | Learnable item tokenization (CIKM 2024) | ✅ | 198 |
| [snailma0229/GR](https://github.com/snailma0229/GR) | Generative regression for watch-time prediction (WWW 2026) | ✅ | 192 |
| [benchen4395/onesearch-family](https://github.com/benchen4395/onesearch-family) | OneSearch and OneSearch-V2, Kuaishou's end-to-end generative e-commerce search | ✅ | 183 |
| [AMAP-ML/DreamX-Rec](https://github.com/AMAP-ML/DreamX-Rec) | DreamX-Rec series of GR models (Amap) | ✅ | 178 |
| [eugeneyan/semantic-ids-llm](https://github.com/eugeneyan/semantic-ids-llm) | Tutorial code for an LLM-recommender hybrid on Semantic IDs |  | 150 |
| [phonism/genrec](https://github.com/phonism/genrec) | PyTorch GR toolkit with RQ-VAE Semantic IDs, Transformer retrieval and distributed training |  | 150 |
| [facebookresearch/RPG_KDD2025](https://github.com/facebookresearch/RPG_KDD2025) | RPG (KDD 2025): parallel generation of long Semantic IDs | ✅ | 149 |
| [WestbrookLong/OneTrans_Pytorch](https://github.com/WestbrookLong/OneTrans_Pytorch) | OneTrans in PyTorch |  | 124 |
| [sohu-mptc/FlashRec](https://github.com/sohu-mptc/FlashRec) | CUDA-graph inference engine for wide beam search over Semantic IDs (Sohu) | ✅ | 80 |
| [junchen-fu/DIGER](https://github.com/junchen-fu/DIGER) | Differentiable Semantic IDs, an end-to-end learnable tokenizer | ✅ | 72 |
| [cynthia-shengjia/Generative-Recommendation-Benchmark](https://github.com/cynthia-shengjia/Generative-Recommendation-Benchmark) | Generative recommendation benchmark (ZLST-Project) | ✅ | 70 |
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

- **Deployed means the authors say so.** A system goes under Deployed systems only if its abstract reports an online A/B test or production traffic. The list does not verify this independently.
- **Numbers come from the source.** Each gain is quoted from the linked abstract. When the abstract gives no figure, the entry says "No figure in abstract".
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
