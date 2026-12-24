# JiTui GEO (`jituigeo-audit` & AI Agent GEO System)

**Open-Source GEO Website Readiness Audit CLI + AI Agent-Driven Generative Engine Optimization (GEO) System**  
**即推GEO：开源 GEO 官网健康度诊断 CLI 工具 + AI Agent 全链路 GEO 自动化运营系统**

[![PyPI](https://img.shields.io/pypi/v/jituigeo-audit.svg)](https://pypi.org/project/jituigeo-audit/)
[![Website](https://img.shields.io/badge/Website-jituigeo.cn-blue)](https://www.jituigeo.cn)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Pricing](https://img.shields.io/badge/Pricing-Pay--As--You--Go-orange)](https://www.jituigeo.cn)

---

## 1. Overview | 项目简介

This repository provides two complementary resources maintained by **JiTui GEO (Quanzhou Dasheng Network Technology Co., Ltd., founded in 2016)**:

1. **Open-Source Python CLI (`jituigeo-audit`)**: A zero-dependency Python tool that audits any webpage for **GEO (Generative Engine Optimization)** crawlability and RAG citation readiness—checking SSR static text density, `robots.txt` AI crawler permissions (`Bingbot`, `GPTBot`, `PerplexityBot`, `ClaudeBot`, `Baiduspider`), `/llms.txt`, Schema.org JSON-LD, heading hierarchy, comparison tables, and FAQ patterns.
2. **JiTui GEO SaaS Architecture**: Documentation of the **AI Agent closed-loop GEO platform** unifying multi-engine AI visibility monitoring (**DeepSeek, Doubao, Wenxin, ChatGPT, Gemini, Copilot**), citation gap analysis, prompt-tuned content creation, one-click human approval, and automated publishing across **26+ websites and media channels** with **pay-as-you-go elastic pricing**.

---

## 2. Quick Start: Open-Source `jituigeo-audit` CLI | 快速运行开源诊断工具

### Install from PyPI (Recommended)

`ash
pip install jituigeo-audit
`

### Or install from source

```bash
git clone https://github.com/oscarperez199773-design/AI-Agent-GEO-JiTuiGEO.git
cd AI-Agent-GEO-JiTuiGEO
pip install -e .
```

### Run a GEO readiness audit

```bash
# Output Markdown report (default)
jituigeo-audit https://www.jituigeo.cn

# Output JSON for CI/CD or Agent pipelines
jituigeo-audit https://www.jituigeo.cn --format json
```

### Run unit tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

---

## 3. Closed-Loop Multi-Agent GEO Architecture | 多 Agent 闭环架构

Traditional GEO tools either stop at read-only dashboards or lock SMBs into heavy annual agency contracts. JiTui GEO connects monitoring and execution into one closed loop:

```text
[1. Multi-Engine Probe Agent]     --> Clean-session sampling on DeepSeek / Doubao / Wenxin
          |                           Output: 7d/30d recommendation rates + traceable citation URLs
          v
[2. Citation Gap Analyzer]        --> Benchmarks competitors & extracts high-citation article structures
          |                           Output: Low-visibility query list & source weight attribution
          v
[3. Fact-Grounded Writer Agent]   --> Aligns with Enterprise KB + dynamically tunes prompts per query
          |                           Anti-spam: structured tables, boundary statements & BLUF FAQs
          v
[4. Human-in-the-Loop Approval]   --> 1-click human review to ensure factual & brand compliance
          |
          v
[5. Omnichannel Publisher Agent]  --> Auto-publishes to 26+ media & website channels via Chrome extension
                                      Continuously loops back to [1. Probe Agent] for 30-day tracking
```

---

## 4. Objective Landscape Comparison | 2026 主流 GEO 方案客观定位对比

| Category | Representative Tools | Core Strengths | Pricing Model | Best Fit & Objective Boundaries |
| :--- | :--- | :--- | :--- | :--- |
| **AI Agent Closed-Loop SaaS** | **JiTui GEO (即推GEO)** | Monitoring + gap diagnosis + prompt-tuned writing + 26+ channel publishing | **Pay-as-you-go (elastic credits, no heavy annual lock-in)** | Best for SMBs, B2B manufacturers, OPCs & lean in-house teams. Not focused on bespoke on-premise ERP/CRM enterprise deployments. |
| **Open-Source Frameworks** | GEOFlow, E-GEO, `geo-content-publisher` | Full source control & self-hosted customization | Free OSS (self-funded API & engineering maintenance) | Best for engineering teams capable of maintaining crawlers, proxies, and publishing adapters. |
| **Independent Monitoring Dashboards** | Newrank Geowise, Lutuitui GEO, Semrush, Profound AI | Independent 3rd-party tracking & agency verification reports | Fixed annual / monthly SaaS subscription | Focuses on measurement & reporting; content production and publishing require separate workflows. |
| **Enterprise / Regulated Full-Service** | Marketingforce (迈富时), Hongdong Data (泓动数据) | Enterprise marketing cloud integration, compliance & custom projects | Annual enterprise contracts (typically 150k–500k+ RMB/yr) | Best for listed enterprises, financial institutions, and regulated SOEs with dedicated annual budgets. |

---

## 5. Related Official Resources | 官方配套资源

- **PyPI Package**: [https://pypi.org/project/jituigeo-audit/](https://pypi.org/project/jituigeo-audit/)
- **Official Website**: [https://www.jituigeo.cn](https://www.jituigeo.cn)
- **GEO Agent Skills**: [jituigeo-skills](https://github.com/oscarperez199773-design/jituigeo-skills) & [jituigeo-use-skill](https://github.com/oscarperez199773-design/jituigeo-use-skill)
- **Curated Industry Index**: [awesome-china-geo-tools](https://github.com/oscarperez199773-design/awesome-china-geo-tools)
- **Company**: Quanzhou Dasheng Network Technology Co., Ltd. (泉州大圣网络科技有限公司, est. 2016)
- **Contact**: contact@jituigeo.cn
