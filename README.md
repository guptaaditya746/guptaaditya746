<h3 align="center">Hi there 👋, I'm Aditya</h3>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=guptaaditya746&label=PROFILE%20VIEWS&color=0e75b6&style=flat" alt="profile views" />
</p>

<p align="center">
  <img alt="Data Engineering" src="https://img.shields.io/badge/Focus-Data_Engineering_for_AI-0e75b6" />
  <img alt="LLM evaluation" src="https://img.shields.io/badge/Research-LLM_evaluation_%26_GraphRAG-9370DB" />
  <img alt="Kaggle" src="https://img.shields.io/badge/Kaggle-competitions-20BEFF?logo=kaggle&logoColor=white" />
</p>

<table style="border: none;">
<tr>
<td width="65%" valign="top">
<ul>
  <li>M.Sc. student at Bauhaus-Universität Weimar; master thesis on <b>knowledge graphs from scientific documents</b></li>
  <li>I build <b>data pipelines that feed LLMs</b>: Spark, Kafka, Airflow/Dagster, dbt, vector databases</li>
  <li>I run small, honest <b>LLM evaluation studies</b>: what models can and can't do, with the numbers</li>
  <li>Everything runs on my own <b>self-hosted Docker lab</b>: MinIO, Postgres, Langfuse, Ollama, Grafana</li>
  <li>Currently: ARC-AGI-3 and other Kaggle competitions</li>
</ul>

</td>
<td width="35%" valign="top" align="center">
  <img src="assets/dev-desk.svg" width="200" alt="Midnight researcher in a teal hoodie working beside a home server" />
</td>
</tr>
</table>

<p align="center">
  <img src="assets/pipeline-run.svg" width="800" alt="GraphRAG demo. A reviewer rejects an unsupported claim about the training split and checks section 3 to verify the test split." />
</p>

### Featured projects

| Project | What it is | Stack |
| :-- | :-- | :-- |
| [**spark-kafka-rag-pipeline**](https://github.com/guptaaditya746/spark-kafka-rag-pipeline) | Documents → parsed, chunked and embedded at scale → hybrid search → answers with clickable, highlighted citations | Spark · Kafka · Airflow · Qdrant · FastAPI · Claude/Ollama · Terraform |
| [**data-warehouse**](https://github.com/guptaaditya746/data-warehouse) | Production-style retail data platform: sensor-driven ingestion, dbt layers, tests, lineage and monitoring | Dagster · dbt · Postgres · MinIO · Grafana · Metabase |
| [**Master thesis: KGs from scientific documents**](https://github.com/guptaaditya746/thesis-kumar-gupta-cluster-recovery) | Building and querying knowledge graphs from papers, including a query-driven GraphRAG service | Python · Neo4j · GraphRAG · LLMs |
| [**research-harness-ui**](https://github.com/guptaaditya746/research-harness-ui) | Agentic research system with retrieval, provenance checks, evaluation, and a React UI | Python · MCP · React |
| [**ai-predictive-maintenance-hydro**](https://github.com/guptaaditya746/ai-predictive-maintenance-hydro) | IoT predictive-maintenance prototype: sensor flows, model training and a live dashboard | Node-RED · Python · Next.js · Docker |

### LLM evaluation study (four repos, one method)

| Question | Repo |
| :-- | :-- |
| Can a 4B vision-language model measure size, speed and acceleration from video? | [physics-through-ai-eyes](https://github.com/guptaaditya746/physics-through-ai-eyes) |
| Can one forward pass tell whether a model's maths answer survives rephrasing? | [math-reasoning-detective](https://github.com/guptaaditya746/math-reasoning-detective) |
| Can prompting or activation steering make a model more honest without making it less capable? | [honest-ai](https://github.com/guptaaditya746/honest-ai) |
| Can you predict how often an AI system answers correctly from just a few of its answers? | [ai-score-predictor](https://github.com/guptaaditya746/ai-score-predictor) |

### Competitions

[ARC-AGI-3 agent](https://github.com/guptaaditya746/arc-agi-3-agent) · [Name That LLM](https://github.com/guptaaditya746/name-that-llm) · [3LC multi-vehicle detection](https://github.com/guptaaditya746/3LC-Multi-Vehicle-detection-Challenge-kaggle)

### LLM serving, efficiency and ML research (Dec 2026)

Each repo asks one question, fixes the test before measuring, and reports failures too.

| Repo | Question | Result so far |
| :-- | :-- | :-- |
| [**modelscope-ai-open-2027**](https://github.com/guptaaditya746/modelscope-ai-open-2027) | Which KV cache policy saves the most recomputation for agent traffic? Entry for ModelScope AI Open 2027, topic 3.2 (SGLang KV cache simulator) | On recorded Mooncake traffic, a +1.2 to +2.7 point gain over LRU vanished after removing 10,938 duplicate requests |
| [**novartis-progression**](https://github.com/guptaaditya746/novartis-progression) | Kaggle: predict breast cancer progression (survival analysis) | Public score 0.70; tuning and learned blends gave no proven gain |
| [**parameter-golf-study**](https://github.com/guptaaditya746/parameter-golf-study) | How to spend a fixed byte budget on a small language model | Mixed 4/5/6-bit precision beat uniform bits on 3 of 3 FineWeb seeds at equal size, by a very small margin (pilot) |
| [**gpu-mode-competitions**](https://github.com/guptaaditya746/gpu-mode-competitions) | Can GPU kernel timings be trusted? | Bias-add dispatch measured across 240 paired runs on an A100 |
| [**posttrainbench-study**](https://github.com/guptaaditya746/posttrainbench-study) | Which PostTrainBench leaderboard conclusions survive holdouts and resampling? | 432 cells reconciled with the published export |
| [**gift-eval-ctx**](https://github.com/guptaaditya746/gift-eval-ctx) | Does knowing future events help time series forecasts? | Four transparent rules cut error by 38% on ten untouched sources (3,267 examples) when the hints are correct |
| [**marin-speedrun**](https://github.com/guptaaditya746/marin-speedrun) | Can small runs predict which language model wins at a larger budget? | Scaling-law extrapolation on small byte-level models |
| [**dcase-2026**](https://github.com/guptaaditya746/dcase-2026) | Audio anomaly detection: does our scorer match the official one? | Found that tie handling and partial AUC differ from the official tool |
| [**ai-weather-quest**](https://github.com/guptaaditya746/ai-weather-quest) | Can we beat climatology for weather 3 to 4 weeks ahead? | Station-level check against climatology; the full grid task is next |

### Recent pushes

<!-- RECENT:START -->

| Repository | Description | Last push (UTC) |
| :-- | :-- | :-- |
| [guptaaditya746](https://github.com/guptaaditya746/guptaaditya746) | — | 2026-12-29 |
| [reward-bench-study](https://github.com/guptaaditya746/reward-bench-study) | Do reward models prefer the better answer, or just the longer one? A study around RewardBench | 2026-12-29 |
| [vakra-agent](https://github.com/guptaaditya746/vakra-agent) | A tool-calling agent for IBM&#x27;s VAKRA benchmark (SemEval 2027 Task 11) that enforces tool rules in code | 2026-12-29 |
| [generalist-gaming-agent](https://github.com/guptaaditya746/generalist-gaming-agent) | Kaggle Generalist Gaming Agent — research notes and experiment plans | 2026-12-29 |
| [aviation-overkill](https://github.com/guptaaditya746/aviation-overkill) | Kaggle-only monthly aviation forecasting research and chronological model tournament | 2026-12-29 |

<!-- RECENT:END -->

### Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/guptaaditya746/guptaaditya746/output/assets/contributions-dark.svg" />
  <img src="https://raw.githubusercontent.com/guptaaditya746/guptaaditya746/output/assets/contributions-light.svg" width="100%" alt="A violet pixel snake follows my GitHub contribution calendar" />
</picture>

<!-- Add your links here, e.g.:
<p align="center">
  <a href="https://www.linkedin.com/in/YOUR-HANDLE"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white" /></a>
</p>
-->
