# A Systematic Review and Clinical Workflow Analysis of Generative Artificial Intelligence in Breast Cancer Surgery

**Authors**: Mohammad Hossein Zolfagharnasab, Felipe Coutinho, Helena Montenegro, Bruno Coelho, Leonardo Ferreira, Eduard-Alexandru Bonci, Helena Vaz Cruz, Helder P. Oliveira, Maria J. Cardoso, Jaime S. Cardoso  
**Corresponding author**: mohammad.h.zolfagharnasab@inesctec.pt

**Accepted in**: Healthcare Analytics Elsevier Dec 2026 ([10.1016/j.health.2026.100519](https://www.sciencedirect.com/science/article/pii/S2772442526000754))

---

## Repository overview

This repository accompanies the systematic review **“A Systematic Review and Clinical Workflow Analysis of Generative Artificial Intelligence in Breast Cancer Surgery”** (submitted to *Healthcare Analytics*).  
It contains the screening trail, categorized PRISMA 2020 exclusions, full-text methodological appraisal of 484 records, a comprehensive map of all **426 quality-passing records**, and a **209-study detailed synthesis**. The other 217 quality-passing records remain in the complete-pool analyses. The detailed synthesis contains 202 database and seven manual-search studies, with 142 preoperative, 24 operative and 43 postoperative primary assignments. The complete map contains 315 preoperative, 40 operative and 71 postoperative records. The saved retrieval export, screening decisions, quality evidence and extraction remain available in the stage-wise folders.

Appendix A reports complementary checks: the complete 426-record indicator comparison (Table A.1), leading subdomains and rank agreement across analyses (Table A.2), dimension correlations across analyses (Table A.3), index robustness (Table A.4), the 66 score intervals underlying the 209-study figures (Table A.5), and the 60-record random-sample audit with its seven sample-weighted specifications (Appendix A.3; Tables A.2, A.3 and A.7). The [coding folder](prisma/11_study_coding/CODEBOOK.md) supplies the evidence, CSV results, companion workbook and standalone reproduction scripts. The complete map extends the source-grounded extraction while preserving the 209-study indicator ratings, selections and main maturity figures.

The review is organized around a **workflow-oriented view of breast surgical planning**, spanning:

- **preoperative assessment and planning**,
- **operative planning and treatment**, and
- **postoperative management and follow-up**.

The review covers **generative language, image, data and scene models**, together with pretrained language, vision--language and self-supervised foundation components used in breast-specific tasks. Promptable models such as **SAM** qualify through conditional mask generation. Standard supervised image-classification pretraining or ImageNet transfer alone falls outside the model criteria.

---

## Clinical framing and motivation

A central premise of the paper is that breast surgical planning is not a single task, but a longitudinal clinical workflow that must integrate imaging, pathology, staging, treatment constraints, patient goals, and post-operative management. The figures below summarize that framing and the role assigned to GenAI in the manuscript.

### Breast-surgery planning workflow

![Breast surgery workflow and GenAI motivation](figs/clinical_workflow.png)

This figure maps the clinical continuum into **preoperative**, **operative**, and **postoperative** phases, while also highlighting where GenAI may reduce repetitive documentation, synthesize multi-source evidence, support reasoning, and improve patient communication.

### Why GenAI instead of only conventional AI?

![GenAI hierarchy and rationale](figs/genai.png)

The manuscript positions GenAI as a clinically relevant extension of prior ML/DL pipelines, particularly because of its potential for:

- multimodal contextual integration,
- flexible language-based interaction,
- reasoning-driven adaptation across timepoints, and
- agentic support for multi-step workflow automation.

---

## Research questions and evidence-analytics framework

![Evidence-analytics framework](figs/framework.png)

The framework starts with **1,846 identified records** before duplicate removal. Retrieved-corpus descriptive analyses use the **1,056 database records entering title screening**. The comprehensive evidence map covers all **426 quality-passing records**; the workflow narrative, Sankey and main maturity figures use the **209-study detailed synthesis**. Complete-pool and model-scope analyses are reported in Appendix A.

The review answers four research questions, each linked to the evidence layer and the analysis that answers it:

| RQ | Question | Evidence and analysis | Manuscript sections |
|---|---|---|---|
| **RQ1 – Coverage** | Which stages and subdomains of the breast cancer surgical workflow have GenAI studies addressed, and how are the underlying clinical tasks formulated (extraction, generation, recommendation, simulation)? | Descriptive analytics of 1056 title-screened database records; complete 426-record workflow map; phase-wise detailed synthesis of 209 studies | Overview 4.2; Results by workflow phase 5.1–5.3 |
| **RQ2 – Data and methods** | Which data modalities, public resources, training paradigms, and model families underpin these applications, and how do they combine along the workflow? | `11_study_coding/complete_study_map.csv`; 209-study `method_coding.csv`, resource inventory and Sankey flow analysis | Overview 4.3–4.4 |
| **RQ3 – Maturity** | How mature is the evidence in each subdomain (patient-centeredness, grounding and faithfulness, data availability, technical maturity, workflow integration, clinical validation), and what explains the differences? | 209-study coding, radar profiles and evidence matrix; complete-pool, model-scope, component-removal and selection sensitivities | Results 5.4, Discussion 6.1, Appendix A |
| **RQ4 – Translation** | Which gaps separate current systems from deployable, workflow-integrated decision support, and which priorities follow for clinicians, developers, and healthcare organizations? | All of the above | Discussion 6.2, Open challenges and research agenda 7, Conclusions 9 |


The answers to the four research questions, summarized at the start of the Conclusions of the manuscript, are shown below.

![Answers to the research questions](figs/research-questions.png)

### Objectives distilled from the manuscript

The repository supports the following review objectives:

- systematically identify and categorize current **GenAI use-cases** in breast surgical planning;
- analyze the field across **algorithm families, training strategies, data modalities, and workflow stage**;
- document the literature selection pipeline in a **fully auditable, machine-readable** form;
- appraise the **minimum validity of the principal clinical or technical finding** from full-text evidence, then assess analytical relevance and study-family overlap during qualitative selection;
- expose limitations related to **data availability, validation heterogeneity, interpretability, privacy, and clinical deployment**; and
- support future extensions of the review through reusable stage-wise artifacts.

---

## Search strategy and literature retrieval

### Databases and source coverage

To capture both clinical and technical literature, the search strategy targeted multiple repositories used in the manuscript:

- **Scopus**,
- **PubMed**,
- **IEEE Xplore**,
- **Semantic Scholar**, and
- **arXiv**.

The raw retrieved set is stored in:

```text
01_articles_per_source/articles.csv
```

This file preserves the source-level origin of each record and functions as the **identification-stage entry point** for the full PRISMA-style screening workflow.

### Raw retrieval schema

`01_articles_per_source/articles.csv`

```text
title,authors,abstract,year,repo_origin
```

### Search logic used in the review

The search strategy combines a **clinical axis** (breast + cancer or surgery) with a **GenAI axis** (foundation models, LLMs, VLMs, agentic systems, and related terminology).

```text
SEARCH FIELDS: Title, Abstract, Keywords
(
  (("breast" OR "mammary") AND ("cancer" OR "surgery"))
  AND
  ("generative artificial intelligence" OR "generative AI" OR
   "generative models" OR "foundation model" OR
   "large language model" OR "vision language model" OR
   "genai" OR "LLM" OR "VLM" OR "agentic models")
)
AND (Publication year >= 2020)
AND (Language = "English")
```

The manuscript presents the common search concepts; source-specific search formulations and interface settings are provided below. The concept set does not require the phrase “surgical planning”.

### Source-specific search strategies

Figure 5a presents the common search concepts. The formulations below adapt those concepts to each source's search mechanism, supported fields, query syntax and interface controls.

The search cutoff is **24 October 2026**, with publication coverage from **2020 onward** and an **English-language** criterion. Articles assigned to 2027 journal volumes remain eligible when published online by the cutoff. The language criterion is applied during screening where a source has no language filter.

#### Scopus

```text
TITLE-ABS-KEY (
  (("breast" OR "mammary") AND ("cancer" OR "surgery"))
  AND (
    "generative artificial intelligence" OR "generative AI" OR
    "generative models" OR "foundation model" OR
    "large language model" OR "vision language model" OR
    "genai" OR "LLM" OR "VLM" OR "agentic models"
  )
)
AND PUBYEAR > 2019
AND (LIMIT-TO (LANGUAGE, "English"))
```

#### PubMed

```text
(
  (breast[Title/Abstract] OR mammary[Title/Abstract])
  AND
  (cancer[Title/Abstract] OR surgery[Title/Abstract])
)
AND (
  "generative artificial intelligence"[Title/Abstract] OR
  "generative AI"[Title/Abstract] OR
  "generative models"[Title/Abstract] OR
  "foundation model"[Title/Abstract] OR
  "large language model"[Title/Abstract] OR
  "vision language model"[Title/Abstract] OR
  genai[Title/Abstract] OR
  LLM[Title/Abstract] OR
  VLM[Title/Abstract] OR
  "agentic models"[Title/Abstract]
)
AND ("2020/01/01"[Date - Publication] : "2026/10/24"[Date - Publication])
AND english[Language]
```

#### IEEE Xplore — Command Search

```text
(
  ("All Metadata":breast OR "All Metadata":mammary)
  AND
  ("All Metadata":cancer OR "All Metadata":surgery)
)
AND (
  "All Metadata":"generative artificial intelligence" OR
  "All Metadata":"generative AI" OR
  "All Metadata":"generative models" OR
  "All Metadata":"foundation model" OR
  "All Metadata":"large language model" OR
  "All Metadata":"vision language model" OR
  "All Metadata":genai OR
  "All Metadata":LLM OR
  "All Metadata":VLM OR
  "All Metadata":"agentic models"
)
```

Publication-year interface filter: **2020 onward**.

#### Semantic Scholar — separate keyword searches

Semantic Scholar uses keyword searches rather than Boolean AND/OR expressions. Each line below is a separate query; the publication-year interface filter is **2020 onward**.

```text
breast cancer "generative artificial intelligence"
breast cancer "generative AI"
breast cancer "generative models"
breast cancer "foundation model"
breast cancer "large language model"
breast cancer "vision language model"
breast cancer genai
breast cancer LLM
breast cancer VLM
breast cancer "agentic models"

breast surgery "generative artificial intelligence"
breast surgery "generative AI"
breast surgery "generative models"
breast surgery "foundation model"
breast surgery "large language model"
breast surgery "vision language model"
breast surgery genai
breast surgery LLM
breast surgery VLM
breast surgery "agentic models"

mammary cancer "generative artificial intelligence"
mammary cancer "generative AI"
mammary cancer "generative models"
mammary cancer "foundation model"
mammary cancer "large language model"
mammary cancer "vision language model"
mammary cancer genai
mammary cancer LLM
mammary cancer VLM
mammary cancer "agentic models"

mammary surgery "generative artificial intelligence"
mammary surgery "generative AI"
mammary surgery "generative models"
mammary surgery "foundation model"
mammary surgery "large language model"
mammary surgery "vision language model"
mammary surgery genai
mammary surgery LLM
mammary surgery VLM
mammary surgery "agentic models"
```

#### arXiv — Advanced Search

Use three advanced-search rows joined by AND:

```text
Row 1 — All fields:
breast OR mammary

AND Row 2 — All fields:
cancer OR surgery

AND Row 3 — All fields:
"generative artificial intelligence" OR "generative AI" OR
"generative models" OR "foundation model" OR
"large language model" OR "vision language model" OR
genai OR LLM OR VLM OR "agentic models"
```

arXiv date controls concern submissions or announcements; journal publication year, peer-reviewed publication status and the English-language criterion are assessed during screening against the shared cutoff.

The [known-study retrieval check](prisma/01_articles_per_source/known_study_retrieval_check.csv) traces all 77 primary reports cited in the initial submission to the saved updated materials: 72 occur in the database export and five in the manual-search ledger. Their current dispositions are recorded separately from retrieval. The [publication-status evidence](prisma/01_articles_per_source/publication_status_evidence.csv) links the 132 quality-passing records carrying 2026 or 2027 labels to the recorded sources and source versions. Issue-year labels and recorded source versions are kept distinct from dated online-availability evidence.

### Repository-level distribution

![Repository distribution](figs/repo_dist.png)

This figure summarizes how much each search source contributed to the retrieved corpus. In the manuscript, Semantic Scholar and PubMed provide the largest shares, followed by Scopus, with IEEE Xplore and arXiv contributing engineering and emerging work.

### Vocabulary check of the retrieved corpus

![Word cloud of record titles](figs/wordcloud.png)

The word cloud is used in the paper as a sanity check that the identification-stage corpus actually captures the intended intersection between:

- **clinical terms** such as breast, cancer, surgery, planning, and treatment; and
- **methodological terms** such as model, language, multimodal, image, and learning.

### Conceptual structure after screening

![Keyword co-occurrence graph](figs/graph.png)

The co-occurrence network in the manuscript shows how the screened literature organizes into interacting clusters around:

- LLM-based clinical reasoning and decision support,
- imaging / foundation-model pipelines,
- and technical GenAI methods for prediction, segmentation, and multimodal integration.

---

## PRISMA-style screening workflow

The screening process follows the stage order represented below.

**Identification → Study categorization → Title screening → Abstract screening → Full-text screening → Eligibility and appraisal → Qualitative selection → Evidence synthesis**

![PRISMA 2020 flow diagram](figs/prisma2020.png)

The existing PRISMA steps account for **1,846 identified records: 1,834 database and 12 manual-search records**. Initial duplicate removal consolidates **779** source representations (778 database and one manual), including 767 cross-source representations and 12 individually documented duplicate/version records. The database route screens **1,056** records on title, excludes **275**, screens **781** on abstract, and excludes **182**. Its remaining **599** records join **11** manual-search records for **610 records screened on full text**. Full-text screening excludes **126**, including **40 whose full text could not be obtained**, leaving **484** for methodological quality appraisal.

Quality appraisal excludes **58** records and retains **426** (144 supported and 282 bounded exploratory contributions; 417 database and nine manual). All 426 are mapped. Qualitative selection retains **209** for detailed synthesis (202 database and seven manual); the other **217** remain in the comprehensive map and complete-pool analyses. The screening and detailed-synthesis partition reconciles as **779 + 275 + 182 + 126 + 58 + 217 + 209 = 1,846**. The flow remains within the existing PRISMA stages.

The 439-row `qualitative_selection.csv` preserves the complete pool initially examined for qualitative selection. Thirteen decisions were relocated to the appropriate earlier stages: **three duplicate/version consolidations, eight full-text scope corrections and two publication-status exclusions**. These thirteen are not additional qualitative exclusions. The active quality-passing pool is therefore 426, and **426 = 217 + 209**. The current quality gate and qualitative decisions are documented separately in stage 06.

A key design choice in this repository is that each stage produces explicit machine-readable files for:

- the **marked full stage output**,
- the **accepted subset**, and
- the **rejected subset with reasons**.

This makes the review pipeline inspectable, reversible, and easy to extend.

### Study eligibility logic used across the pipeline

The manuscript applies the following inclusion and exclusion logic.

| Category | Criterion | Description |
|---|---|---|
| **General** | Timeline | Published from 2020 to the search date (24 October 2026) |
| **General** | Language | Full text available in English |
| **General** | Scope | Intersection of GenAI and breast surgical planning |
| **Publication** | Venue | Peer-reviewed full research reports, including empirical letters and accepted/in-press articles with verified acceptance by the cutoff |
| **Publication** | Access | Open access and subscription (no filter) |
| **Screening** | Title | Potential relevance to a breast surgical workflow task |
| **Screening** | Abstract | Eligible generative, language, vision-language or foundation-model application |
| **Screening** | Clinical | Separately extractable breast-specific task and results |
| **Screening** | Full text | Substantive contribution to a task within the surgical workflow |
| **Quality appraisal** | Data and independence | Identifiable sample units and evaluation data; appropriate separation where model generalization is tested |
| **Quality appraisal** | Reference standard | Outcome labels, source documents, technical references or evaluator procedures suited to the actual task |
| **Quality appraisal** | Evaluation and analysis | Interpretable principal outcomes, appropriate metrics and comparators for the claims made |
| **Quality appraisal** | Model and methods | Sufficient specification of the evaluated model, processing and evaluation workflow |
| **Quality appraisal** | Claim support | At least one valid, bounded finding from the principal clinical or technical evaluation |

The model scope covered content-generating language, image, structured-data and scene models, including autoregressive language models, GANs, diffusion models, variational autoencoders, neural image priors and neural rendering. It also covered pretrained language and vision–language models, and reusable self-supervised or masked-representation foundation encoders, used for breast-specific extraction, prediction or segmentation. Promptable foundation models such as SAM were included for image- and prompt-conditioned mask generation. A qualifying component had to be implemented and empirically evaluated, including substantive breast-specific comparisons with generative methods. Conventional task-specific classification or segmentation using standard supervised pretraining or ImageNet transfer alone was outside this model scope. Model architecture, pretraining objective and the evaluated breast-specific component determined inclusion. Original empirical letters are eligible. Missing abstracts are metadata rather than exclusion reasons; mixed-domain results must be separately extractable for breast tasks. Small samples, poor performance, unavailable public code/data, unimodal designs and absent external validation are not automatic quality exclusions. Exploratory work in uncommon workflow domains is retained when its principal finding is interpretable. The full-text appraisal uses these five domains as the quality gate.

### How the repository maps to the manuscript

The repository is organized to mirror the methodology and evidence-synthesis workflow described in the manuscript, from literature retrieval and PRISMA screening to qualitative assessment, final corpus construction and evidence extraction.

| Manuscript component | Main repository artifacts |
|---|---|
| **Search strategy and literature retrieval** | `01_articles_per_source/articles.csv`, `known_study_retrieval_check.csv`, `publication_status_evidence.csv`; `figs/search_query.png`, `figs/repo_dist.png`, `figs/wordcloud.png`, `figs/graph.png` |
| **PRISMA workflow and screening methodology** | `03_title_screening/`, `04_abstract_screening/`, `05_fulltext_screening/`, `figs/prisma2020.png`, `10_prisma_flow/` |
| **Eligibility criteria and corpus refinement** | Stage-wise screening logs (`03_*`, `04_*`, `05_*`), `06_quality_appraisal_and_selection/quality_appraisal.csv`, `06_quality_appraisal_and_selection/articles_after_quality_appraisal.csv`, `06_quality_appraisal_and_selection/articles_rejected_by_quality_appraisal.csv` |
| **Descriptive statistical analysis** | `02_study_categorization/articles_categorized.csv`, `figs/general_stat.png`, `figs/world_map.png`, `figs/three_pies.png`, `figs/data_vs_train.png`, `figs/algorithm_share_by_year.png` |
| **Dataset and resource analysis** | `11_study_coding/public_datasets.csv`, `08_summarized_texts/reviews_summarized.xlsx`, `09_confirmed_prisma/confirmed_prisma.csv` |
| **Keyword and thematic structure analysis** | `figs/wordcloud.png`, `figs/graph.png` |
| **Current qualitative selection** | `06_quality_appraisal_and_selection/qualitative_selection.csv` |
| **Current appraisal pool and candidate provenance** | `06_quality_appraisal_and_selection/articles_after_quality_appraisal.csv`, `07_candidate_papers/systematic_search.csv`, `07_candidate_papers/manual_search.csv` |
| **Evidence extraction** | `08_summarized_texts/reviews_summarized.xlsx`, `09_confirmed_prisma/confirmed_prisma.csv`, `08_summarized_texts/Review-Instructions.md` |
| **Composite maturity index** | `11_study_coding/study_coding.csv`, `11_study_coding/subdomain_indicators.csv`, `11_study_coding/subdomain_scores.csv`, `figs/radar_phases.png`, `figs/evidence_matrix.png` |
| **Sensitivity analyses (Appendix A)** | `11_study_coding/eligible_vs_included.csv`, `index_*.csv`, retained `selection_*` audit/results, `complete_study_map.csv`, `complete_pool_*.csv`, both reproduction scripts and the companion workbook |
| **Study-level evidence indicators** | `11_study_coding/study_coding.csv`, [table below](#study-level-evidence-indicators) |
| **Workflow-wide landscape analysis** | `11_study_coding/method_coding.csv`, `figs/sankey.png` |
| **Comprehensive map and detailed synthesis** | `11_study_coding/complete_study_map.csv` (426 quality-passing records); `09_confirmed_prisma/confirmed_prisma.csv` (209 detailed-synthesis studies) |
| **Supporting clinical and related-work references** | `09_confirmed_prisma/supplementary_clinical_work.csv`, `09_confirmed_prisma/supplementary_related_work.csv` |
| **Discussion, limitations, and future directions** | `09_confirmed_prisma/confirmed_prisma.csv`, `08_summarized_texts/reviews_summarized.xlsx`, `figs/sankey.png`, `figs/radar_phases.png`, `figs/evidence_matrix.png` |
| **Current narrative synthesis and conclusions** | `09_confirmed_prisma/confirmed_prisma.csv`, `08_summarized_texts/reviews_summarized.xlsx` |

### Mapping to the manuscript structure

| Manuscript section | Primary repository support |
|---|---|
| **1 Introduction** (incl. 1.1 Distinguishing factors) | `09_confirmed_prisma/supplementary_related_work.csv`, `09_confirmed_prisma/supplementary_methodological_and_context.csv`, `figs/genai.png`, `figs/framework.png` |
| **2 Clinical background** | `09_confirmed_prisma/supplementary_clinical_work.csv`, `figs/clinical_workflow.png` |
| **3 Methods** (search, eligibility, selection, appraisal, extraction, evidence analytics, maturity index) | `01_articles_per_source/` to `07_candidate_papers/`, `09_confirmed_prisma/`, `10_prisma_flow/`, `11_study_coding/CODEBOOK.md`, `figs/prisma2020.png`, `figs/search_query.png` |
| **4 Overview of the evidence base** (selection, retrieved corpus, included studies, public datasets) | `02_study_categorization/articles_categorized.csv`, `11_study_coding/method_coding.csv`, `11_study_coding/public_datasets.csv`, `figs/general_stat.png`, `figs/world_map.png`, `figs/three_pies.png`, `figs/data_vs_train.png`, `figs/algorithm_share_by_year.png`, `figs/graph.png`, `figs/sankey.png` |
| **5 Results by workflow phase** (preoperative, operative, postoperative, maturity) | `09_confirmed_prisma/confirmed_prisma.csv`, `08_summarized_texts/reviews_summarized.xlsx`, `11_study_coding/subdomain_scores.csv`, `figs/radar_phases.png`, `figs/evidence_matrix.png` |
| **6 Discussion** | `11_study_coding/subdomain_scores.csv`, `index_axis_correlations.csv`, `complete_pool_correlations.csv`, `complete_pool_rank_stability.csv` |
| **7 Open challenges and research agenda** | `11_study_coding/study_coding.csv`, `11_study_coding/public_datasets.csv` |
| **8 Threats to validity** | `06_quality_appraisal_and_selection/`, retrieval-availability comparisons, export/full-text crosswalk, retained 60-record audit and `11_study_coding/complete_pool_*.csv` |
| **9 Conclusions** (answers to the research questions) | `figs/research-questions.png` |
| **Appendix A** – Sensitivity analyses | A.1: complete-map comparison; A.2: leading subdomains and rank agreement across analyses; A.3: dimension correlations across analyses; A.4: index robustness; A.5: 66 score intervals; A.6: export comparison; A.7: sample-audit indicators. Inputs and outputs are in `11_study_coding/`. |
| **Study-level evidence indicators** (Section 3.8) | `11_study_coding/study_coding.csv` (209), `complete_study_map.csv` and `complete_indicator_evidence.csv` (426); [209-study table below](#study-level-evidence-indicators) |
| **Appendix B** – Included-study characteristics | The original 209-study extraction in `08_summarized_texts/` and `09_confirmed_prisma/`; selections and primary figure coding are unchanged. |

The overall workflow implemented by the repository follows:

**Identification → Categorization → Title Screening → Abstract Screening → Full-Text Screening → Quality Appraisal → Qualitative Selection → Evidence Extraction → Study-Level Coding → Evidence Analytics → Manuscript Synthesis**

---

## Stage-wise repository artifacts

This section documents the actual folder structure and the role of every file in the review pipeline.

### 1) Identification

**Folder**

```text
01_articles_per_source/
```

**Files**

| File | Purpose | Columns |
|---|---|---|
| `articles.csv` | Raw merged retrieval set from all repositories | `title, authors, abstract, year, repo_origin` |
| [`known_study_retrieval_check.csv`](prisma/01_articles_per_source/known_study_retrieval_check.csv) | Links all 77 initially cited primary reports to the updated saved records and current dispositions | Study identifiers, title/DOI links, match route and disposition |
| [`publication_status_evidence.csv`](prisma/01_articles_per_source/publication_status_evidence.csv) | Recorded source/version evidence for 132 quality-passing records with 2026 or 2027 labels | Record identity, year label, source links and recorded evidence |

This stage is intentionally **recall-oriented**. No paper is excluded for scientific reasons here; the aim is to preserve breadth before screening.

---

### 2) Study categorization

**Folder**

```text
02_study_categorization/
```

**Files**

| File | Purpose | Columns |
|---|---|---|
| `articles_categorized.csv` | Preserved export categorization used for retrieved-corpus distributions | `title, abstract, publication_date, authors, keywords, document_type, affiliation, algorithm, training_technology, journal_categorization, medical_goal, country, continent, modality_reference, modality_type, modality_count` |
| [`export_fulltext_crosswalk.csv`](prisma/02_study_categorization/export_fulltext_crosswalk.csv) | Links export categories and full-text classifications for all 209 detailed-synthesis studies and all 77 initially cited primary reports: 244 distinct records | Source identifiers, frame membership, export fields, full-text codes and dispositions |

This file is the first major **organization layer** of the corpus. It turns the raw retrieval set into a structured dataset that can be analyzed by:

- algorithm family,
- training strategy,
- clinical goal,
- geography,
- modality,
- modality type,
- and unimodal vs multimodal design.

---

### 3) Title screening

**Folder**

```text
03_title_screening/
```

**Files**

| File | Purpose | Columns |
|---|---|---|
| `title_screened_marked.csv` | Full title-screening log with inclusion flag and rejection reason | `title, abstract, publication_date, authors, keywords, rejected_by_title_screening, title_screening_reason` |
| `articles_rejected_by_title_screening.csv` | Papers rejected at title stage | `title, abstract, publication_date, authors, keywords, title_screening_reason` |
| `articles_after_title_screening.csv` | Papers retained for abstract screening | `title, abstract, publication_date, authors, keywords` |

This is the **first relevance filter**. It removes studies that are obviously outside the review scope while keeping ambiguous cases for deeper inspection.

---

### 4) Abstract screening

**Folder**

```text
04_abstract_screening/
```

**Files**

| File | Purpose | Columns |
|---|---|---|
| `abstract_screened_marked.csv` | Full abstract-screening log with inclusion flag and rejection reason | `title, abstract, publication_date, authors, keywords, rejected_by_abstract_screening, abstract_screening_reason` |
| `articles_after_abstract_screening.csv` | Papers retained for full-text review | `title, abstract, publication_date, authors, keywords` |
| `articles_rejected_by_abstract_screening.csv` | Papers rejected after abstract inspection | `title, abstract, publication_date, authors, keywords, abstract_screening_reason` |

At this stage, papers are checked for:

- real methodological relevance,
- explicit connection to breast surgical planning,
- and whether the abstract actually supports inclusion beyond keyword overlap.

---

### 5) Full-text screening

**Folder**

```text
05_fulltext_screening/
```

**Files**

| File | Purpose | Columns |
|---|---|---|
| `fulltext_review_marked.csv` | All 610 records screened on full text: 599 database and 11 manual; 40 could not be obtained | `title`, `path_to_fulltext`, `rejected_by_fulltext_review`, `fulltext_review_reason` |
| `articles_after_fulltext_review.csv` | 484 records passing scope/publication screening and entering quality appraisal: 474 database and 10 manual | Original title, article link and current decision fields |
| `articles_rejected_by_fulltext_review.csv` | All 126 full-text exclusions, including 40 access failures and 86 scope/publication exclusions | Original title, article link and current decision fields |

This stage verifies the complete article against the scope and publication criteria. Its 126 exclusions are documented under the existing full-text step:

- Full-text article could not be obtained (n = 40).
- No evaluation of a breast-care workflow application (n = 34).
- Conference abstract only, without a full research article (n = 18).
- Conventional methods without a generative or foundation-model component (n = 15).
- LLM component presented without evaluation of its outputs (n = 3).
- Foundation-model architecture and implementation not specified (n = 1).
- Breast-specific results not reported separately (n = 5).
- No original evaluation of the proposed model or application (n = 5).
- Evaluation dataset, sample size and performance results inadequately reported (n = 1).
- Non-peer-reviewed preprints (n = 4).

Full-text access was unavailable for 40 articles. These records are excluded under the access subcategory. Duplicate and version records are consolidated at initial duplicate removal. The stage files retain the article link and exclusion reason.

---

### 6) Quality appraisal and qualitative selection

**Folder**

```text
06_quality_appraisal_and_selection/
```

The current quality gate evaluates the principal finding across five task-adapted domains: data and independence, reference standard, evaluation and analysis, model and methods, and support for the principal claim. Contribution selection follows this appraisal within clinical-task groups. Each record was assessed by three authors with clinical and computer-science expertise, with decisions reached by consensus and validated by senior authors and clinical team members. Detailed extraction, coding and synthesis were allocated across the author team, with the same senior and clinical validation.

#### 6.1) Current full-text quality appraisal

| File | Current role |
|---|---|
| `quality_appraisal_evidence.csv` | Source-linked evidence and page/section locations supporting each quality judgment |
| `quality_appraisal.csv` | Complete appraisal of 484 records (474 database and 10 manual), with source IDs, source identity, domain judgments, evidence locations, principal findings and decisions |
| `articles_after_quality_appraisal.csv` | 426 quality-passing records: 144 supported and 282 exploratory; 417 database and nine manual |
| `articles_rejected_by_quality_appraisal.csv` | 58 critical quality exclusions, with a primary reason and supporting full-text evidence |
| `qualitative_selection.csv` | 439-row decision audit: 209 included, 217 not selected, three duplicate/version consolidations and ten full-text scope/publication corrections |

The 58 primary quality reasons are:

| Code | Primary exclusion reason | Count |
|---|---|---:|
| Q1 | Evaluation data reused for training or model selection | 6 |
| Q2 | No suitable reference standard for assessing the outcome | 2 |
| Q3 | Proposed method lacked an empirical performance evaluation | 3 |
| Q4 | Model, evaluation sample, data split or scoring procedure insufficiently specified | 41 |
| Q5 | Sample counts, scores or performance results were internally inconsistent | 6 |
| **Total** | | **58** |

A quality-passing record must retain an interpretable principal clinical or technical outcome. Incidental word counts or processing times do not rescue an invalid principal evaluation. Exploratory status restricts the finding to what the evaluation supports; it is not an automatic exclusion. SRC-0117 is excluded at the preceding publication/full-text step and is not one of the 484 active quality-appraised records.

Qualitative selection retained 209 studies for detailed synthesis from the 426-record comprehensive map. The other 217 records remain in the complete-pool analyses. Their detailed-synthesis nonselection reasons comprise 122 additional technical variants, 47 repeated knowledge or advice evaluations, 42 studies with limited additional breast-workflow evidence and six overlapping analyses. After methodological appraisal, studies were compared within the same clinical task and model-application group. Selection considered distinct evaluated endpoints, independent validation, task-relevant comparators, direct workflow evidence and informative failures. When several reports addressed the same question, the fuller task-specific evaluation was retained; reports with complementary findings remained separate. Less frequent workflow tasks were represented by studies providing a distinct, interpretable contribution under the same methodological requirements. The selection ledger records the contribution and retained comparison supporting each decision.

The validation script in `validation/decision_consistency_check.py` checks the recorded appraisal and qualitative-selection decisions, counts and study identities against the CSV files above.

---

### 7) Candidate papers

**Folder**

```text
07_candidate_papers/
```

**Files**

| File | Purpose |
|---|---|
| `systematic_search.csv` | The 202 selected database studies, retaining the original candidate-paper columns and public article links. |
| `manual_search.csv` | The 12 manual-search candidates and their current decisions: one duplicate, one full-text exclusion, one quality exclusion, two qualitative nonselections and seven included studies. |
| `candidate_and_manual.bib` | Bibliographic records for the 209 included studies, linked by the citation keys used in the extraction. Supporting references are listed separately in stage 09. |

---

### 8) Summarized texts and writing support material

**Folder**

```text
08_summarized_texts/
```

> This directory contains the extraction of all 209 included studies. The CSV retains the original eleven columns and matches `09_confirmed_prisma/confirmed_prisma.csv`. The workbook retains the original eight topic sheets and their presentation.

Typical uses of this folder include:

- reviewing the included studies by topic in `reviews_summarized.xlsx`: `LLM`, `RAG-Agentic`, `VLM`, `Diffusions`, `Mixed`, `Foundation models`, `Manual`, and `Related work`;
- comparing each study's objective, datasets, model, training, clinical phase, input and evaluation results using the original extraction columns;
- consulting the current eleven-subdomain indicators and scores in `radar_plot.csv`.

**Files**

| File | Purpose |
|---|---|
| `reviews_summarized.xlsx` | The original eight-sheet workbook. Study sheets retain eleven columns; `Full-text file` contains a public article link, `Bibtex` contains its citation key, and `Training  Approach` retains its original header. The `Related work` sheet presents the 17 compared reviews and the current-study comparison using Title, BibTex, Year, Domain, Scope, PR, OP, PO, GA, WM, DA and ES, with the comparison definitions below. |
| `Review-Instructions.md` | The extraction guide for source versions, evaluated denominators and public links. |
| `radar_plot.csv` | The eleven current subdomain rows, with indicator proportions and maturity scores matching `11_study_coding/`. |

**CSV columns**

```text
title,path_to_fulltext,bibtex_to_cite,Summary of the paper (highlighting novelty & goals),Datasets names (also is public or private),Baseline model/architecture,Training Approach,Medical Phase (pre/post),Medical Modality,Model input modality,Evaluation Metric & corresponding value
```

The 202 database studies are distributed across the model-topic sheets, and the seven selected manual studies appear in `Manual` without duplication. The separate `Related work` sheet does not contribute to the 209-study count. Detailed quality judgments and indicator evidence remain in stages 06 and 11.

### 9) Confirmed PRISMA

**Folder**

```text
09_confirmed_prisma/
```

> This directory holds the final 209-study synthesis and supporting clinical, methodological and related-review references.

The final core comprises **209 studies: 202 database and seven manual-search studies**. Primary assignments span **142 preoperative, 24 operative and 43 postoperative** studies across the original eleven subdomains. All 209 have matching extraction, evidence and method coding. Current inclusion and nonselection are documented in `06_quality_appraisal_and_selection/qualitative_selection.csv` and the preceding screening and quality logs.

**Files**

| File | Purpose |
|---|---|
| `confirmed_prisma.csv` | The final 209-study extraction in the original eleven-column extraction schema. |
| `supplementary_clinical_work.csv` | Clinical references supporting the manuscript background. |
| `supplementary_related_work.csv` | The 17 related reviews used in the manuscript's comparison. |
| `supplementary_methodological_and_context.csv` | Methodological standards and Healthcare Analytics context references. |

### 10) PRISMA 2020 flow

**Folder**

```text
10_prisma_flow/
```

| File | Purpose |
|---|---|
| `exclusion_reasons_categorized.csv` | 870 individually documented removal/exclusion records: 12 duplicate/version consolidations, 275 title, 182 abstract, 126 full text, 58 quality and 217 qualitative nonselections. The other 767 cross-source representations are reconciled in `count_reconciliation.csv`. |
| `count_reconciliation.csv` | Counts by source and stage, reconciling all 1,846 identified records with the 209 included studies |

### 11) Study-level coding and composite maturity index

**Folder**

```text
11_study_coding/
```

| File | Purpose |
|---|---|
| `study_coding.csv` | The original 22 columns: citation key, title, primary and secondary workflow subdomain, 17 binary evidence indicators, and evaluated sample size for each of the 209 studies |
| `study_coding_evidence.csv` | Supporting evidence, sample units and denominator basis, source versions and page/section locations, linked to the study coding |
| `method_coding.csv` | The original four columns: `key`, `modalities`, `training`, `algorithm`, with current assignments for all 209 studies |
| `public_datasets.csv` | The original six columns: `dataset`, `modality`, `use_case`, `studies`, `link`, `phase`, covering 98 canonical public assets used by 93 studies |
| `subdomain_indicators.csv` | Weighted indicator proportions per subdomain |
| `subdomain_scores.csv` | Six maturity dimension scores (1–5) per subdomain |
| `weight_sensitivity.csv` | Robustness of the subdomain ranking to equal weights within each dimension |
| `indicator_removal_sensitivity.csv` | Rank agreement and leading subdomain after removing each of the 21 weighted terms in turn, with renormalized weights (Appendix A.2) |
| `index_weight_perturbation.csv` | Rank stability under 10,000 random weight perturbations (Table A.4) |
| `index_bootstrap_ci.csv` | Preserved 95% bootstrap intervals of all 66 original 209-study subdomain scores (Table A.5) |
| `index_leave_one_out.csv` | Largest score change when each single study is removed (Table A.4) |
| `index_axis_correlations.csv` | Bootstrap and weight-perturbation stability of four dimension correlations (Table A.3 and Appendix A.2) |
| `compute_index.py` | Computes the subdomain indicator proportions, the six maturity scores and the equal-weight check from `study_coding.csv` and `public_datasets.csv` (`subdomain_indicators.csv`, `subdomain_scores.csv`, `weight_sensitivity.csv`, `indicator_removal_sensitivity.csv`) |
| `sensitivity_analyses.py` | Weight perturbation, study bootstrap, leave-one-study-out and dimension-association stability for the 209-study index (`index_*.csv`; Tables A.3–A.5) |
| `eligible_vs_included.csv` | Counts and percentages for 417 quality-passing database records and the 202 included database studies using the original abstract-level categorization (Table A.6) |
| `included_study_statistics.csv` | Counts and percentages for the final 209 studies, including primary phase, model family, clinical modality and evidence indicators |
| `phase_scores.csv` | Study-weighted maturity profiles by clinical phase; cross-phase secondary assignments contribute fractionally |
| `index_sample_size_sensitivity.csv` | Upper-bound sensitivity of clinical-validation scores to 14 unestablished evaluated sample denominators |
| `selection_audit_studies.csv` | Full-text coding of the random 60-study non-selected sample, using the same 22-column schema as the included studies |
| `selection_audit_evidence.csv` | 1,320 source-linked evidence rows: 1,020 indicator judgments plus evaluated denominators, public resources and workflow assignments |
| `selection_indicator_comparison.csv` | All 17 included-versus-sampled indicator comparisons, exact finite-population intervals and estimated quality-passing pool proportions (Table A.7) |
| `selection_weighted_rank_stability.csv` | Six dimension rankings under seven specifications, with rank agreement, intervals and leading subdomains (Table A.2) |
| `selection_weighted_correlations.csv` | Four dimension correlations under seven specifications, with sampling intervals (Table A.3) |
| `selection_weighted_scores.csv` | All 66 subdomain scores under seven specifications, with ranks and intervals |
| `selection_sensitivity.py` | Reproduces the comparison and all weighted sensitivity outputs from the repository CSVs |
| `complete_study_map.csv` | All 426 quality-passing records: identity and citation metadata, selection status, workflow/method coding, 17 indicators, evaluated units, resources, scope and source links |
| `complete_indicator_evidence.csv` | 7,242 source-linked evidence rows: 17 indicators for every mapped record |
| `complete_pool_coverage.csv` | Primary phase counts for all seven analysis cohorts |
| `complete_pool_indicator_comparison.csv` | All 17 indicators and jointly used clinical modalities across cohorts (Table A.1) |
| `complete_pool_method_comparison.csv` | Model family, training, scope and nonexclusive clinical modality counts |
| `complete_pool_maturity_scores.csv` | 1,848 scores with intervals: seven cohorts × four specifications × 66 scores |
| `complete_pool_rank_stability.csv` | 168 dimension-rank results, leading domains, runner-up gaps and intervals (Table A.2) |
| `complete_pool_correlations.csv` | 112 dimension-pair results with resampled- and fixed-cohort-resource intervals (Table A.3) |
| `complete_pool_sensitivity.py` | Standalone reproduction of complete-map and model-scope results from the map CSV |
| `complete_map_and_scope_sensitivity.xlsx` | Seven-sheet companion workbook containing the complete map and analytical summaries |
| `CODEBOOK.md` | Definitions, weights, model scope, access conditions, analysis cohorts and reproduction methods |

---

## Protocol and retrieval availability

The protocol was not entered in a public registry; its eligibility criteria, extraction fields, indicator definitions and dimension weights are released in this repository (stage records and `prisma/11_study_coding/CODEBOOK.md`) with the record-linked screening and appraisal decisions. Each record was assessed by three authors with consensus at every screening and appraisal stage, and all decisions were validated by senior authors and clinical team members.

Forty of the 610 records screened on full text (6.6%) could not be obtained through available subscriptions or public versions. `prisma/05_fulltext_screening/retrieval_unavailable_records.csv` lists all 40 by full title, year and recorded sources. `retrieval_availability_summary.csv` compares their source and publication-year distributions with the 570 retrieved full texts and the 1056-record database corpus. Source memberships can overlap; percentages use the relevant group as denominator. The publication-year comparison with retrieved records gives Cramér’s V = 0.14. None of the unavailable records carried an arXiv source label, compared with 77 of the 570 retrieved records.

Figure 6 uses the **1056 title-screened records**, with the corpus size stated once in the main caption. Continent is recorded for **991** records. The temporal panel covers **1047 records dated 2020–2027**; seven lack a usable year and two have earlier years. Its bars show algorithm-family shares by year, without annual n labels. Training and modality pie percentages use coded category memberships, and the heatmap counts coded modality–training pairs. Corpus categories are distinct from the six study-level model families.

A dagger marks the four maturity subdomains with fewer than ten contributing studies: surgical approach selection (8), margin assessment (4), reconstruction planning (7), and communication/recovery support (9). Numerical scores and all selections are unchanged.

---

## Corpus statistics and descriptive analysis

The paper combines retrieved-corpus description (1056 title-screened database records), comprehensive mapping of all 426 quality-passing records, and the 209-study detailed synthesis. The figures below summarize retrieved-corpus and detailed-synthesis analyses; the complete-pool comparisons and model-scope results are provided in Appendix A and the coding files.

### General corpus statistics

![General corpus statistics](figs/general_stat.png)

This figure summarizes the literature by publication type, clinical phase, modality design, and unimodal versus multimodal setup.

### Geographic distribution

![World map of study origins](figs/world_map.png)

The geographic map shows the concentration of studies across Asia, North America, and Europe, which is important when discussing generalizability, data provenance, and cross-site transferability.

### High-level distribution by method, modality, and scope

![Three pies overview](figs/three_pies.png)

This panel summarizes the evidence base according to:

- training strategy,
- reference modality,
- and study scope / model family.

### Modality versus training-strategy co-occurrence

![Modality and training strategy heatmap](figs/data_vs_train.png)

This heatmap helps identify which training approaches dominate which data settings. In the manuscript, supervised fine-tuning and in-context learning dominate the landscape, while federated and reinforcement-learning variants remain sparse.

### Temporal trend in algorithm families

![Algorithm share by year](figs/algorithm_share_by_year.png)

Search date: **24 Oct 2026**. Articles assigned to 2027 volumes were published online by that date.

This figure supports one of the central conclusions of the review: the field is shifting from earlier image-generation and narrow-task paradigms toward **LLM-heavy, multimodal, and system-level GenAI pipelines**.

### Workflow-to-algorithm flow of the included studies

![Research focus across GenAI paradigms](figs/sankey.png)

The Sankey diagram traces all **209 included studies** from workflow subdomain through clinical data modality, training paradigm and model family. Studies spanning two subdomains or several modalities contribute fractionally, preserving total study weight. Its assignments are recorded in `prisma/11_study_coding/method_coding.csv` and `study_coding.csv`.

Full-text coding identifies **34 studies using multiple clinical data modalities**. Actual report, dialogue and guideline text is separated from **structured clinical variables**; generic class-name prompts alone do not establish an additional clinical text modality. Clinical/guideline text occurs in 106 studies and structured clinical variables in 12 (nonexclusive). The 98 canonical public resources are released **assets**, accessible openly or through documented institutional research-access routes, rather than 98 independent patient cohorts: derived datasets and distinct modalities from a shared cohort may overlap. Dataset breadth measures resource availability rather than independent clinical replication. The manuscript table illustrates 38 resources with distinct representative studies; the complete repository inventory contains 98 assets used by 93 studies.

---

### Composite maturity index: radar profiles and evidence matrix

![Radar profiles by clinical phase](figs/radar_phases.png)
![Evidence matrix](figs/evidence_matrix.png)

The maturity index is computed directly from the study-level coding in `prisma/11_study_coding/study_coding.csv`:

1. Every included study is coded on **17 binary evidence indicators** (patient-facing application, patient-reported endpoints, individualized output, source-controlled generation, extractive task, expert faithfulness audit, open-ended generation, public data, domain specialization, benchmarking, external validation, workflow proximity, pipeline integration, deployment, real clinical data, clinician or patient evaluation of outputs, prospective evaluation) and its sample size.
2. A study assigned to *k* subdomains contributes a weight of 1/*k* to each, and the value of each indicator for a subdomain is the **weighted proportion** of its studies exhibiting the property. Bounded generation (1 − open generation), a log-scaled sample-size term, an evidence-volume term, and a dataset-breadth term complete the indicator set.
3. Each of the six dimensions (patient-centeredness, grounding and faithfulness, data availability, technical maturity, workflow integration, clinical validation) is a **fixed weighted sum** of its indicators rescaled to 1–5: `S_d(s) = 1 + 4 * sum_i w_i * x_i(s)`. The weights are listed in `CODEBOOK.md`.
4. `weight_sensitivity.csv` reports the effect of equal weights within each dimension for the 209-study coded set using the stated dimension weights.

The radar figure groups the eleven subdomains by clinical phase, and the evidence matrix shows, for every subdomain, the six scores (squares) next to the indicator proportions from which they are computed (circles). The underlying scores and indicator proportions are provided in `subdomain_scores.csv` and `subdomain_indicators.csv`. The profiles and their uncertainty are recalculated from the final 209-study coding. Fourteen studies have no established exact evaluated denominator; their numeric sample-size cells remain blank and contribute zero to the demonstrated sample-size term. This does not represent zero participants. `index_sample_size_sensitivity.csv` supplies the upper-bound sensitivity of that term.

The final coding identifies 14 prospective evaluations and seven live, pilot, implementation or trial uses. The latter include educational and simulation applications as well as clinical-care pilots. The codebook distinguishes acquired public clinical images from synthetic examples, direct clinician/patient evaluation from historical annotation, and externally held-out validation from a random internal split.

`08_summarized_texts/radar_plot.csv` contains the indicators and scores.

### Sensitivity analyses (Appendix A)

The sensitivity outputs in `prisma/11_study_coding/` retain the original index checks, the 60-record sampling audit and all seven sample-weighted specifications, and add complete-pool and model-scope analyses.

- **Export comparison (A.6):** `eligible_vs_included.csv` compares the 417 quality-passing database records with the 202 selected database studies using their original abstract-level categories. The [record-level crosswalk](prisma/02_study_categorization/export_fulltext_crosswalk.csv) links them to the full-text definitions.
- **Weights and influence (A.4):** equal weights, 10,000 weight perturbations and single-study removal are documented in `weight_sensitivity.csv`, `index_weight_perturbation.csv` and `index_leave_one_out.csv`.
- **Original associations (A.3):** `index_axis_correlations.csv` contains the original 209-study association intervals and weight checks.
- **Original score intervals (A.5):** `index_bootstrap_ci.csv` retains all 66 intervals supporting Figures 8 and 9. These are distinct from the newly resampled complete-pool intervals.

**Full-text indicator comparison (A.7).** A simple random sample of 60 of the 217 other quality-passing records was assessed on all 17 indicators. `selection_audit_studies.csv` preserves its draw order, and `selection_audit_evidence.csv` retains all 1,320 detailed evidence entries. External or temporal validation occurs in 35.9% of the synthesis versus an estimated 22.7% of the full pool. Public task resources occur in 44.5% of the synthesis and 48/60 sampled records (80.0%; exact non-selected-population interval 69.6%–88.0%), giving a sample-estimated full-pool proportion of 62.6%. Named institutional releases under standard research-access conditions qualify alongside openly released assets. Unreleased author-curated collections offered only on request do not.

**Sample-weighted rankings (A.2).** Each included study retains weight 1 and each sampled other record receives weight 217/60. Assignments remain fractional. Intervals use 10,000 finite-population-rescaled bootstrap replicates with the 209 included ratings fixed. Under the primary specification, which retains the original normalized resource breadth, the leading subdomain is unchanged in every dimension:

| Dimension | Rank agreement, ρ | 95% interval | Leading subdomain |
|---|---:|---|---|
| Patient-centeredness | 0.93 | 0.83 to 0.97 | Patient consultation |
| Grounding & faithfulness | 0.54 | 0.29 to 0.77 | MDT, staging and risk |
| Data availability | 0.67 | 0.55 to 0.88 | Tumor and patient assessment |
| Technical maturity | 0.92 | 0.80 to 0.95 | Tumor and patient assessment |
| Workflow integration | 0.94 | 0.79 to 0.96 | Communication and recovery |
| Clinical validation | 0.87 | 0.64 to 0.91 | Margin assessment |

**Dimension correlations (A.3).** The primary sample-weighted estimates and the indicator-only check are shown below. Indicator-only scores omit resource breadth, evidence volume and sample size and renormalize the remaining weights.

| Dimension pair | Synthesis ρ | Weighted ρ | Weighted 95% interval |
|---|---:|---:|---|
| Data availability vs Technical maturity | 0.61 | 0.69 | 0.36 to 0.85 |
| Technical maturity vs Clinical validation | 0.52 | 0.35 | 0.04 to 0.65 |
| Grounding & faithfulness vs Workflow integration | 0.32 | 0.15 | -0.12 to 0.52 |
| Patient-centeredness vs Data availability | -0.57 | -0.46 | -0.58 to -0.14 |
| Data availability vs Technical maturity — indicator-only | 0.61 | 0.45 | 0.04 to 0.69 |
| Patient-centeredness vs Data availability — indicator-only | -0.53 | -0.38 | -0.51 to 0.05 |

Across all seven specifications, data–technical correlations range from 0.45 to 0.75 and patient–data correlations from −0.46 to −0.31. Grounding has the lowest primary rank agreement (0.54). The indicator-only patient–data interval includes zero. The retained specifications cover fixed original breadth, observed resource union, primary-subdomain calibration, primary assignments alone and the maximum sample-size contribution for 21 sampled records without an established exact denominator. All 28 correlations, 42 rank summaries and 462 scores are supplied.

The random-sampling seed is 20261027 and the sensitivity-bootstrap seed is 2026102703. The [CODEBOOK](prisma/11_study_coding/CODEBOOK.md#selection-sensitivity) gives the finite-population interval and weighting definitions. Reproduce the four outputs with Python 3 and NumPy:

```sh
python prisma/11_study_coding/selection_sensitivity.py /tmp/selection-sensitivity
```

**Complete quality-passing map (A.1).** `complete_study_map.csv` contains all 426 records, including every non-selected record. `complete_indicator_evidence.csv` supplies 7,242 indicator-evidence entries. The complete map uses actual record counts, while the retained sampling audit answers its original sampling and counterfactual questions. The 209-study coding is unchanged.

| Characteristic | Detailed synthesis (209) | Other mapped records (217) | Complete map (426) |
|---|---:|---:|---:|
| Preoperative primary assignment | 142 (67.9%) | 173 (79.7%) | 315 (73.9%) |
| Operative primary assignment | 24 (11.5%) | 16 (7.4%) | 40 (9.4%) |
| Postoperative primary assignment | 43 (20.6%) | 28 (12.9%) | 71 (16.7%) |
| Patient-facing output | 28 (13.4%) | 34 (15.7%) | 62 (14.6%) |
| Patient endpoint | 19 (9.1%) | 24 (11.1%) | 43 (10.1%) |
| Individualized output | 59 (28.2%) | 42 (19.4%) | 101 (23.7%) |
| Source-controlled output | 68 (32.5%) | 89 (41.0%) | 157 (36.9%) |
| Extraction or structuring | 45 (21.5%) | 35 (16.1%) | 80 (18.8%) |
| Expert faithfulness audit | 46 (22.0%) | 59 (27.2%) | 105 (24.6%) |
| Open-ended generation | 53 (25.4%) | 95 (43.8%) | 148 (34.7%) |
| Public task resources | 93 (44.5%) | 161 (74.2%) | 254 (59.6%) |
| Specialized model or pipeline | 156 (74.6%) | 152 (70.0%) | 308 (72.3%) |
| Comparator benchmark | 188 (90.0%) | 199 (91.7%) | 387 (90.8%) |
| External, temporal or source-held-out validation | 75 (35.9%) | 21 (9.7%) | 96 (22.5%) |
| Clinical workflow task | 108 (51.7%) | 99 (45.6%) | 207 (48.6%) |
| Integrated pipeline | 90 (43.1%) | 125 (57.6%) | 215 (50.5%) |
| Deployment or pilot | 7 (3.3%) | 3 (1.4%) | 10 (2.3%) |
| Patient-acquired data | 173 (82.8%) | 159 (73.3%) | 332 (77.9%) |
| Human evaluation | 87 (41.6%) | 85 (39.2%) | 172 (40.4%) |
| Prospective evaluation | 14 (6.7%) | 7 (3.2%) | 21 (4.9%) |

**Model-scope sensitivity (A.2–A.3).** Evaluated content-generating applications (G) are distinguished from mask-generating foundation applications (M), representation/prediction-only applications (E) and adjacent technologies (A). The full pool contains G=301, M=27, E=97 and A=1; the detailed synthesis contains G=148, M=8, E=52 and A=1. Generative pretraining or frozen model features alone do not establish generation in the evaluated breast task. The G+M analyses retain 328 full-pool and 156 selected records, preserving prompt-conditioned mask generation as a separate scope check.

The seven cohorts are the 209-study detailed synthesis, the complete 426-record pool, generative-only subsets of 148 selected and 301 complete-pool records, generative-plus-mask subsets of 156 selected and 328 complete-pool records, and the overlap-family-weighted complete pool. The latter keeps all 426 records but assigns each of five linked evaluation families total weight one, for total evidence weight 420. Dataset reuse alone does not define a family, and 420 is not a count of independent patient cohorts.

All cohorts use four score specifications: original weights; derived breadth/volume/sample-size terms removed; external validation assigned only to clinical validation; and both component changes. Evidence volume and canonical resource breadth are recomputed within each cohort. This produces 1,848 score results, 168 rank summaries and 112 correlation results. The 207-resource full-pool inventory includes distinct derived assets from shared parent cohorts. The 86 unestablished evaluated denominators remain blank; reported cases, patients, images and questions are not summed as interchangeable units. There are 51 studies with jointly used clinical modalities in the full pool.

The original full-pool and family-weighted specifications retain all six leading subdomains from the detailed synthesis. Scope restrictions change the grounding and workflow leaders:

| Dimension | Complete pool (426): leader; rank ρ | Generative only (301): leader; rank ρ | Generative + masks (328): leader; rank ρ |
|---|---|---|---|
| Patient-centeredness | Patient consultation; 0.98 | Patient consultation; 0.98 | Patient consultation; 0.98 |
| Grounding & faithfulness | MDT, staging and risk; 0.80 | Follow-up; 0.75 | Follow-up; 0.80 |
| Data availability | Tumor and patient assessment; 0.75 | Tumor and patient assessment; 0.65 | Tumor and patient assessment; 0.66 |
| Technical maturity | Tumor and patient assessment; 0.93 | Tumor and patient assessment; 0.92 | Tumor and patient assessment; 0.86 |
| Workflow integration | Communication and recovery; 0.97 | MDT, staging and risk; 0.91 | Surgical approach selection; 0.91 |
| Clinical validation | Margin assessment; 0.85 | Margin assessment; 0.76 | Margin assessment; 0.83 |

| Dimension pair or component check | Complete pool (426): ρ (95% interval) | Generative only (301): ρ (95% interval) | Generative + masks (328): ρ (95% interval) |
|---|---|---|---|
| Data availability – technical maturity | 0.58 (0.13 to 0.81) | 0.32 (0.04 to 0.77) | 0.38 (0.05 to 0.77) |
| Technical maturity – clinical validation | 0.37 (0.00 to 0.78) | 0.72 (0.11 to 0.83) | 0.46 (0.04 to 0.78) |
| Grounding – workflow integration | 0.39 (-0.05 to 0.75) | 0.48 (-0.15 to 0.76) | 0.51 (-0.07 to 0.78) |
| Patient-centeredness – data availability | -0.27 (-0.74 to -0.05) | -0.13 (-0.64 to 0.10) | -0.10 (-0.69 to 0.01) |
| Data–technical: derived terms removed | 0.31 (-0.06 to 0.76) | 0.22 (-0.24 to 0.69) | 0.32 (-0.12 to 0.71) |
| Data–technical: derived terms removed, validation only in clinical validation | 0.44 (-0.001 to 0.77) | 0.35 (-0.18 to 0.72) | 0.42 (-0.07 to 0.75) |

Preoperative coverage remains dominant and operative planning remains the smallest phase under every model definition. Grounding is led by follow-up in the restricted full-pool analyses. Workflow is led by MDT in G and surgical approach selection in G+M; the latter lead is only 0.015 points. Tumor/patient assessment remains technically strongest; its G data-availability lead over initial diagnosis is only 0.004 points. Correlation strength and exact grounding/workflow rankings depend on the model and score specification.

Complete-pool intervals use 2,000 whole-record bootstrap resamples per cohort, carrying each record's assignments together; the overlap analysis resamples linked families as clusters. The seed is 2026110201 plus the cohort index in the order listed above. Primary `ci_low`/`ci_high` values recompute the resource inventory in each resample. The `*_fixed_inventory` alternatives hold that same cohort's observed inventory fixed. Valid replicate counts are recorded when a sparse subdomain is absent from a resample. These intervals describe resampling stability conditional on the coding; they differ from the 60-record audit's finite-population sampling intervals with the 209 studies fixed. All four scoring specifications, rank intervals and score intervals are supplied in `complete_pool_*.csv`.

The [companion workbook](prisma/11_study_coding/complete_map_and_scope_sensitivity.xlsx) presents the complete map and summaries. To reproduce the six complete-pool CSVs and the JSON result bundle in a separate directory:

```sh
python prisma/11_study_coding/complete_pool_sensitivity.py /tmp/complete-pool-sensitivity
```

**Maturity index of the detailed synthesis.** The 209-study scores and their sensitivity outputs are reproduced from `study_coding.csv` and `public_datasets.csv`:

```sh
python prisma/11_study_coding/compute_index.py prisma/11_study_coding/study_coding.csv prisma/11_study_coding/public_datasets.csv /tmp/index
python prisma/11_study_coding/sensitivity_analyses.py prisma/11_study_coding /tmp/index-sensitivity
```

Re-running reproduces the subdomain scores, indicator proportions, equal-weight and single-term removal checks, dimension correlations and leave-one-study-out results exactly; bootstrap and weight-perturbation intervals agree with the preserved files within Monte Carlo variation (interval endpoints within 0.05).

**Detailed-synthesis score intervals (A.5).** The original 66 score intervals in [`index_bootstrap_ci.csv`](prisma/11_study_coding/index_bootstrap_ci.csv) correspond to the unchanged 209-study radar and evidence matrix. They remain available alongside the complete-pool and restricted-cohort intervals; none is replaced by a sampling estimate or a differently defined cohort interval.

### Study-level evidence indicators

The table lists all **209 included studies**, grouped by primary subdomain. ✓ denotes a documented feature; an empty indicator cell means the feature was not established for the evaluated contribution. **Real clinical data** includes acquired public patient images; **human evaluation** requires direct assessment of outputs or agreement with clinician reference judgments. **Held-out validation** covers external, temporal or source-held-out evaluation. **Prospective** concerns the evaluation itself, and **deployment** includes education/simulation pilots as well as care applications. Evaluated n is expressed in the source-specific unit documented in `study_coding_evidence.csv` (patients, cases, images, questions or other evaluated units); these denominators are not interchangeable or pooled. A dash denotes an exact denominator not established, including 14 blank numeric cells. The 17 indicators are in `prisma/11_study_coding/study_coding.csv`; sample units, denominator basis and source locations are in `study_coding_evidence.csv`. There are **195 established numeric denominators and 14 unestablished exact denominators**.

| Study (source ID) | Real clinical data | Public data | Evaluated n | Human evaluation | Expert audit | Comparator | Held-out validation | Prospective | Deployment |
|---|:-:|:-:|--:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Preoperative – Initial diagnosis and lesion characterization (40)** | | | | | | | | | |
| [Abbasian Ardakani et al. (2026); SRC-0508](https://doi.org/10.1016/j.acra.2026.03.009) | ✓ |  | 518 | ✓ |  | ✓ | ✓ |  |  |
| [Alarifi et al. (2026); SRC-0977](https://doi.org/10.3390/tomography12040045) | ✓ |  | 100 | ✓ |  | ✓ |  |  |  |
| [Buetas Arcas et al. (2024); SRC-0436](https://doi.org/10.1117/12.3025548) | ✓ | ✓ | 344 |  |  | ✓ |  |  |  |
| [Chen et al. (2024); SRC-0262](https://doi.org/10.1145/3688868.3689200) | ✓ |  | 120 |  |  | ✓ |  |  |  |
| [Chen et al. (2025); SRC-0177](https://doi.org/10.1016/j.acra.2025.07.046) | ✓ |  | 481 | ✓ | ✓ | ✓ | ✓ |  |  |
| [Chen et al. (2026); SRC-0533](https://doi.org/10.1002/mp.70261) | ✓ |  | 354 |  |  | ✓ | ✓ |  |  |
| [Cozzi et al. (2024); SRC-0308](https://doi.org/10.1148/radiol.232133) | ✓ |  | 2,400 | ✓ |  | ✓ | ✓ |  |  |
| [Dai et al. (2025); SRC-0995](https://doi.org/10.2196/80182) | ✓ |  | 307 | ✓ |  | ✓ |  |  |  |
| [Dennstädt et al. (2025); SRC-0708](https://doi.org/10.1093/jamiaopen/ooaf128) | ✓ |  | 199 |  |  | ✓ | ✓ |  |  |
| [Dogan et al. (2026); SRC-0872](https://doi.org/10.3390/app16125934) | ✓ | ✓ | 3,018 |  |  | ✓ | ✓ |  |  |
| [Dorfner et al. (2026); SRC-0821](https://doi.org/10.1148/radiol.254034) | ✓ | ✓ | 997 |  |  | ✓ | ✓ |  |  |
| [Feng et al. (2026); SRC-0656](https://doi.org/10.1186/s12911-026-03677-w) | ✓ |  | 121 | ✓ | ✓ | ✓ | ✓ |  |  |
| [García-Barragán et al. (2024); SRC-0043](https://doi.org/10.1007/s11042-024-19209-5) | ✓ |  | 545 |  |  | ✓ |  |  |  |
| [Germani et al. (2026); SRC-0498](https://doi.org/10.1007/978-3-032-05185-1_3) | ✓ | ✓ | – |  |  | ✓ | ✓ |  |  |
| [Godoy et al. (2025); SRC-0181](https://doi.org/10.1016/j.csbj.2025.07.018) | ✓ |  | 902 | ✓ |  | ✓ |  |  |  |
| [Güneş et al. (2025); SRC-0118](https://doi.org/10.4274/dir.2024.242876) | ✓ | ✓ | 100 | ✓ |  | ✓ |  |  |  |
| [Haver et al. (2025); SRC-0052](https://doi.org/10.1016/j.clinimag.2025.110525) |  |  | 150 |  |  | ✓ |  |  |  |
| [Huang et al. (2026); SRC-0490](https://arxiv.org/abs/2509.20271v2) | ✓ | ✓ | 500 | ✓ |  | ✓ | ✓ |  |  |
| [Huh et al. (2025); SRC-0520](https://doi.org/10.1016/j.compmedimag.2025.102697) | ✓ | ✓ | 30 | ✓ | ✓ | ✓ |  |  |  |
| [Khan et al. (2026); SRC-0850](https://doi.org/10.1016/j.jbi.2026.104986) | ✓ | ✓ | 1,833 |  |  | ✓ | ✓ |  |  |
| [Küskün et al. (2026); SRC-0910](https://doi.org/10.33880/EJFM.2026150209) | ✓ |  | 510 | ✓ | ✓ |  |  |  |  |
| [Li et al. (2025); SRC-0035](https://doi.org/10.1016/j.eswa.2025.128555) | ✓ | ✓ | 424 |  |  | ✓ | ✓ |  |  |
| [Liang et al. (2026); SRC-0926](https://doi.org/10.1038/s41467-026-69212-7) | ✓ |  | 805 | ✓ |  | ✓ | ✓ | ✓ |  |
| [Linardos et al. (2026); SRC-0780](https://doi.org/10.1038/s41598-026-58260-0) | ✓ | ✓ | 1,859 |  |  | ✓ |  |  |  |
| [Liu et al. (2024); SRC-0259](https://doi.org/10.1016/j.ultrasmedbio.2024.07.007) | ✓ |  | 100 | ✓ | ✓ | ✓ |  |  |  |
| [Liu et al. (2025); SRC-0032](https://doi.org/10.1186/s42492-025-00189-8) | ✓ |  | 7,419 |  |  | ✓ | ✓ |  |  |
| [Rangarajan et al. (2025); SRC-0130](https://doi.org/10.1007/s00330-024-11005-x) | ✓ |  | 50 | ✓ |  | ✓ |  | ✓ | ✓ |
| [Schaffer et al. (2026); SRC-0682](https://doi.org/10.1016/j.neucom.2026.134795) | ✓ | ✓ | 1,211 |  |  | ✓ | ✓ |  |  |
| [Sushil et al. (2024); SRC-0268](https://doi.org/10.1093/jamia/ocae146) | ✓ |  | 100 | ✓ | ✓ | ✓ |  |  |  |
| [Szafranowska et al. (2022); SRC-0455](https://doi.org/10.1117/12.2625781) | ✓ | ✓ | – |  |  | ✓ |  |  |  |
| [Wei et al. (2026); SRC-0568](https://doi.org/10.1109/JBHI.2026.3684147) | ✓ | ✓ | 1,100 | ✓ |  | ✓ | ✓ |  |  |
| [Yang et al. (2026); SRC-0620](https://doi.org/10.1038/s41523-026-01038-4) | ✓ | ✓ | 1,519 | ✓ |  | ✓ | ✓ |  |  |
| [Yao et al. (2025); SRC-1032](https://doi.org/10.21037/qims-2025-92) | ✓ |  | 80 | ✓ | ✓ | ✓ |  |  |  |
| [Zhang et al. (2025); SRC-0439](https://doi.org/10.1109/WACVW65960.2025.00035) | ✓ | ✓ | 457 |  |  | ✓ | ✓ |  |  |
| [Zhang et al. (2027); SRC-0723](https://doi.org/10.1007/978-3-032-38098-2_52) | ✓ | ✓ | 130 |  |  | ✓ |  |  |  |
| [Zhao et al. (2027); SRC-0843](https://doi.org/10.1016/j.eswa.2026.134108) | ✓ |  | 196 |  |  | ✓ | ✓ |  |  |
| [Zhou et al. (2021); SRC-0457](https://doi.org/10.1038/s41467-021-27577-x) | ✓ |  | 438 | ✓ |  | ✓ |  |  |  |
| [Zhou et al. (2025); SRC-0524](https://doi.org/10.1007/978-3-032-04971-1_59) | ✓ | ✓ | 300 |  |  | ✓ | ✓ |  |  |
| [Zhu et al. (2025); SRC-0912](https://doi.org/10.1038/s41467-025-66507-z) | ✓ | ✓ | 26,933 |  |  | ✓ | ✓ |  |  |
| [Åström et al. (2025); SRC-0194](https://doi.org/10.1007/978-3-031-95911-0_9) | ✓ |  | 531 |  |  | ✓ |  |  |  |
| **Preoperative – Tumor and patient assessment (68)** | | | | | | | | | |
| [Ahmed et al. (2025); SRC-1037](https://doi.org/10.1109/EMBC58623.2025.11253212) | ✓ | ✓ | 10,500 |  |  | ✓ |  |  |  |
| [Akebli et al. (2026); SRC-0610](https://doi.org/10.3390/jimaging12080381) | ✓ | ✓ | 583 |  |  | ✓ | ✓ |  |  |
| [Ali et al. (2026); SRC-0978](https://doi.org/10.1016/j.compmedimag.2026.102791) | ✓ |  | 5 |  |  | ✓ |  |  |  |
| [Arteaga-Arteaga et al. (2026); SRC-0950](https://doi.org/10.1016/j.eswa.2025.130196) | ✓ | ✓ | 1,102 |  |  | ✓ |  |  |  |
| [Banerjee et al. (2026); SRC-0496](https://doi.org/10.59275/j.melba.2026-6c1g) | ✓ | ✓ | 179 |  |  | ✓ | ✓ |  |  |
| [Bedőházi et al. (2026); SRC-0878](https://doi.org/10.1016/j.jpi.2026.100644) | ✓ | ✓ | 1,324 |  |  | ✓ | ✓ |  |  |
| [Boehm et al. (2025); SRC-0009](https://doi.org/10.1038/s41467-025-57283-x) | ✓ |  | 2,056 |  |  | ✓ | ✓ |  |  |
| [Campanella et al. (2025); SRC-0031](https://doi.org/10.1038/s41467-025-58796-1) | ✓ |  | 400 |  |  | ✓ |  |  |  |
| [Cao et al. (2025); SRC-0079](https://doi.org/10.1016/j.inffus.2025.102998) | ✓ |  | 601 | ✓ | ✓ | ✓ | ✓ |  |  |
| [Carrilero-Mardones et al. (2026); SRC-0906](https://doi.org/10.3389/fdgth.2025.1718330) | ✓ |  | 70 | ✓ | ✓ | ✓ |  |  |  |
| [Charoenlap et al. (2026); SRC-0546](https://doi.org/10.31557/APJCP.2026.27.5.1703) | ✓ |  | 81 |  |  |  |  |  |  |
| [Chen et al. (2024); CIT-0003](https://doi.org/10.1371/journal.pcbi.1012490) | ✓ | ✓ | 754 |  |  | ✓ |  |  |  |
| [Chen et al. (2025); SRC-0034](https://doi.org/10.1016/j.cag.2025.104341) | ✓ | ✓ | 55 |  |  | ✓ | ✓ |  |  |
| [Chen et al. (2025); SRC-0155](https://doi.org/10.1109/TMI.2024.3472672) | ✓ | ✓ | 232 |  |  | ✓ | ✓ |  |  |
| [Chen et al. (2026); SRC-0933](https://doi.org/10.1038/s43588-026-01042-5) | ✓ | ✓ | 968 |  |  | ✓ | ✓ |  |  |
| [Chow et al. (2026); SRC-0971](https://doi.org/10.3390/diagnostics16111644) | ✓ | ✓ | 75 |  |  | ✓ | ✓ |  |  |
| [Cohen et al. (2026); SRC-0781](https://doi.org/10.1038/s41523-026-00937-w) | ✓ |  | 3,500 |  |  | ✓ | ✓ |  |  |
| [Doyle et al. (2026); SRC-0686](https://doi.org/10.1038/s41523-026-00957-6) | ✓ |  | 1,195 |  |  | ✓ | ✓ |  |  |
| [Fernandez-Romero et al. (2026); SRC-0635](https://doi.org/10.1007/s11517-026-03590-4) | ✓ | ✓ | 120 |  |  | ✓ | ✓ |  |  |
| [Filiot et al. (2026); SRC-0836](https://doi.org/10.1007/978-3-032-04981-0_16) | ✓ | ✓ | – |  |  | ✓ | ✓ |  |  |
| [Gao et al. (2025); SRC-0139](https://doi.org/10.1109/JBHI.2025.3540574) | ✓ | ✓ | – |  |  | ✓ |  |  |  |
| [Garrucho et al. (2025); SRC-1024](https://doi.org/10.1007/978-3-031-77789-9_20) | ✓ | ✓ | 47 |  |  | ✓ | ✓ |  |  |
| [Ghosh et al. (2024); SRC-0341](https://doi.org/10.1007/978-3-031-72390-2_59) | ✓ | ✓ | – |  |  | ✓ | ✓ |  |  |
| [Gnanaolivu et al. (2024); SRC-0253](https://doi.org/10.1016/j.csbj.2024.10.008) |  | ✓ | 2,813 |  |  | ✓ |  |  |  |
| [Gu et al. (2025); SRC-0495](https://doi.org/10.1007/978-3-032-05559-0_11) | ✓ | ✓ | 200 |  |  | ✓ |  |  |  |
| [Hart et al. (2026); SRC-0665](https://doi.org/10.1093/jamiaopen/ooag016) | ✓ |  | 90 | ✓ | ✓ | ✓ |  |  |  |
| [Huang et al. (2026); SRC-0001](https://doi.org/10.1016/j.bspc.2025.108633) | ✓ | ✓ | 30 |  |  | ✓ | ✓ |  |  |
| [Huang et al. (2026); SRC-0798](https://doi.org/10.1371/JOURNAL.PCBI.1014762) | ✓ | ✓ | 93 |  |  | ✓ | ✓ |  |  |
| [Iesmantas et al. (2026); SRC-0672](https://doi.org/10.1016/j.compbiomed.2026.111995) | ✓ | ✓ | 15 |  |  | ✓ | ✓ |  |  |
| [Ivezić et al. (2025); SRC-0404](https://doi.org/10.1109/CVPRW67362.2025.00461) | ✓ | ✓ | 100 |  |  | ✓ |  |  |  |
| [Joseph et al. (2026); SRC-0975](https://doi.org/10.1200/CCI-25-00133) | ✓ |  | 101 |  |  | ✓ |  |  |  |
| [Kaczmarzyk et al. (2026); SRC-0492](https://doi.org/10.1038/s41746-025-02334-2) | ✓ | ✓ | 1,460 |  |  | ✓ | ✓ |  |  |
| [Kanasaki et al. (2026); SRC-0972](https://doi.org/10.1007/s11548-026-03619-x) | ✓ |  | 164 |  |  |  |  |  |  |
| [Kang et al. (2025); SRC-1043](https://doi.org/10.2196/73605) | ✓ |  | 100 | ✓ | ✓ | ✓ |  |  |  |
| [Kim et al. (2025); SRC-0030](https://doi.org/10.1186/s13058-025-02019-4) | ✓ | ✓ | 128 |  |  | ✓ | ✓ |  |  |
| [Kim et al. (2025); SRC-1028](https://doi.org/10.1109/ISBI60581.2025.10981225) | ✓ | ✓ | 43 |  |  | ✓ |  |  |  |
| [Kim et al. (2026); SRC-0758](https://doi.org/10.1007/s10278-026-02043-6) | ✓ |  | 4 | ✓ |  | ✓ |  |  |  |
| [Klöckner et al. (2026); SRC-0600](https://doi.org/10.1007/978-3-032-05472-2_12) | ✓ | ✓ | 5,980 | ✓ |  | ✓ |  |  |  |
| [Koleilat et al. (2025); SRC-0017](https://doi.org/10.1016/j.media.2025.103749) | ✓ | ✓ | 113 |  |  | ✓ | ✓ |  |  |
| [Kwok et al. (2025); SRC-0663](https://doi.org/10.1038/s41598-025-23461-6) | ✓ |  | 181 |  |  | ✓ |  |  |  |
| [Lorenzo et al. (2026); SRC-0905](https://doi.org/10.1007/978-3-032-30710-1_8) | ✓ |  | 377 | ✓ | ✓ | ✓ |  |  |  |
| [Luna et al. (2026); SRC-0953](https://doi.org/10.1007/978-3-032-05141-7_31) | ✓ |  | 65 |  |  | ✓ |  |  |  |
| [Montes-Torres et al. (2026); SRC-0859](https://doi.org/10.1016/j.mlwa.2026.100837) | ✓ |  | 100 | ✓ | ✓ | ✓ |  |  |  |
| [Neidlinger et al. (2026); SRC-0483](https://doi.org/10.1038/s41551-025-01516-3) | ✓ | ✓ | – |  |  | ✓ | ✓ |  |  |
| [Okolie et al. (2025); SRC-0131](https://doi.org/10.1007/s00330-024-10853-x) | ✓ |  | 100 | ✓ |  |  |  |  |  |
| [Osorio et al. (2024); SRC-0289](https://doi.org/10.3390/diagnostics14131442) | ✓ | ✓ | 57,486 | ✓ |  | ✓ |  |  |  |
| [Osuala et al. (2025); SRC-0809](https://doi.org/10.1117/1.JMI.12.S2.S22014) | ✓ | ✓ | 100 |  |  | ✓ |  |  |  |
| [Osuala et al. (2025); SRC-0993](https://doi.org/10.1007/978-3-031-77789-9_6) | ✓ | ✓ | 1,508 |  |  | ✓ | ✓ |  |  |
| [Rofena et al. (2026); SRC-0486](https://doi.org/10.1016/j.jbi.2025.104971) | ✓ |  | – |  |  | ✓ |  |  |  |
| [Schirris et al. (2025); SRC-0503](https://doi.org/10.1016/j.landig.2025.100921) | ✓ | ✓ | 2,340 |  |  | ✓ | ✓ |  |  |
| [Shodiev et al. (2025); SRC-0947](https://doi.org/10.3390/informatics12040112) | ✓ | ✓ | 1,000 | ✓ |  | ✓ |  |  |  |
| [Sousa et al. (2025); SRC-1046](https://doi.org/10.1109/CBMS65348.2025.00037) | ✓ | ✓ | 922 |  |  | ✓ | ✓ |  |  |
| [Trost et al. (2026); SRC-0846](https://doi.org/10.1038/s41591-026-04357-y) | ✓ | ✓ | 492 |  |  | ✓ | ✓ |  |  |
| [Vorontsov et al. (2026); SRC-0904](https://doi.org/10.1038/s41591-026-04521-4) | ✓ | ✓ | 100 |  |  | ✓ | ✓ |  |  |
| [Wang et al. (2024); SRC-0264](https://doi.org/10.1038/s41586-024-07894-z) | ✓ | ✓ | 1,893 |  |  | ✓ | ✓ |  |  |
| [Wang et al. (2025); SRC-0046](https://doi.org/10.3390/diagnostics15172131) | ✓ |  | 66 |  |  | ✓ |  |  |  |
| [Wenckstern et al. (2026); SRC-0615](https://doi.org/10.1038/s41586-026-10884-y) | ✓ | ✓ | 688 |  |  | ✓ | ✓ |  |  |
| [Wong et al. (2025); SRC-0473](https://doi.org/10.1186/s13058-025-02118-2) | ✓ |  | 1,266 |  |  |  | ✓ |  |  |
| [Xiang et al. (2025); SRC-0957](https://doi.org/10.1186/s12880-025-01974-w) | ✓ |  | 916 |  |  | ✓ |  |  |  |
| [Xiong et al. (2024); SRC-0372](https://doi.org/10.1007/978-3-031-45673-2_18) | ✓ | ✓ | 505 |  |  | ✓ | ✓ |  |  |
| [Xu et al. (2025); SRC-0111](https://doi.org/10.1016/j.media.2025.103456) | ✓ |  | 2,384 |  |  | ✓ | ✓ |  |  |
| [Yu et al. (2026); SRC-0505](https://doi.org/10.1038/s41551-026-01639-1) | ✓ | ✓ | – | ✓ |  | ✓ | ✓ |  |  |
| [Yuan et al. (2025); SRC-0015](https://doi.org/10.1038/s41392-025-02374-w) | ✓ | ✓ | 3,316 |  |  | ✓ | ✓ |  |  |
| [Zama et al. (2024); SRC-0369](https://doi.org/10.3390/medicina60010014) | ✓ |  | 100 | ✓ |  | ✓ |  |  |  |
| [Zhaksylyk et al. (2026); SRC-0742](https://doi.org/10.3390/jimaging12040168) | ✓ | ✓ | 82 |  |  | ✓ | ✓ |  |  |
| [Zhang et al. (2025); SRC-0983](https://doi.org/10.1109/TMI.2024.3519307) | ✓ | ✓ | 147 |  |  | ✓ |  |  |  |
| [Zhang et al. (2026); SRC-0805](https://doi.org/10.1016/j.jvcir.2026.104976) | ✓ |  | 1,230 |  |  | ✓ | ✓ |  |  |
| [Zhou et al. (2023); SRC-0530](https://doi.org/10.1016/j.csbj.2023.08.018) | ✓ |  | 100 |  |  | ✓ | ✓ |  |  |
| **Preoperative – MDT evaluation, staging, and risk stratification (14)** | | | | | | | | | |
| [Abdellaoui et al. (2026); SRC-0640](https://doi.org/10.3233/SHTI260168) |  |  | 36 |  |  | ✓ |  |  |  |
| [Belligoli et al. (2025); SRC-0196](https://doi.org/10.1007/978-3-031-95841-0_6) |  | ✓ | 50 | ✓ | ✓ | ✓ |  |  |  |
| [Buonaiuto et al. (2026); SRC-0688](https://doi.org/10.1200/CCI-25-00230) | ✓ |  | 844 | ✓ | ✓ | ✓ | ✓ |  |  |
| [Damani et al. (2026); SRC-0954](https://doi.org/10.1093/jamiaopen/ooag027) | ✓ |  | 45 | ✓ | ✓ |  |  |  | ✓ |
| [Datta et al. (2025); SRC-0142](https://doi.org/10.1016/j.imu.2025.101615) |  | ✓ | 37 |  |  | ✓ |  |  |  |
| [Delourme et al. (2024); SRC-0109](https://doi.org/10.1055/a-2528-4299) | ✓ |  | 30 |  |  | ✓ |  |  |  |
| [Dey et al. (2026); SRC-0979](https://doi.org/10.1038/s41467-025-66961-9) | ✓ | ✓ | – |  |  | ✓ |  |  |  |
| [Lajmi et al. (2026); SRC-0572](https://doi.org/10.1200/CCI-25-00244) |  |  | 26 | ✓ | ✓ | ✓ |  | ✓ |  |
| [Li et al. (2025); SRC-0070](https://doi.org/10.1200/CCI-24-00263) | ✓ |  | 100 |  |  | ✓ |  |  |  |
| [Nazlı et al. (2026); SRC-0558](https://doi.org/10.1186/s12911-026-03556-4) | ✓ |  | 286 | ✓ | ✓ | ✓ |  |  |  |
| [Palepu et al. (2025); SRC-0514](https://doi.org/10.1056/AIcs2500025) |  | ✓ | 60 | ✓ |  | ✓ |  |  |  |
| [Park et al. (2026); SRC-0826](https://doi.org/10.1245/s10434-026-20170-w) | ✓ |  | 62 | ✓ | ✓ | ✓ |  | ✓ | ✓ |
| [Spitzl et al. (2025); SRC-0019](https://doi.org/10.1016/j.ijmedinf.2025.106053) |  |  | 111 |  |  | ✓ |  |  |  |
| [Tariq et al. (2025); SRC-0081](https://doi.org/10.1200/CCI-25-00002) | ✓ |  | 162 |  |  | ✓ | ✓ |  |  |
| **Preoperative – Patient consultation and shared decision-making (20)** | | | | | | | | | |
| [Byrd et al. (2025); SRC-0051](https://doi.org/10.1016/j.clinimag.2025.110549) |  |  | 20 | ✓ | ✓ |  |  |  |  |
| [Coen et al. (2025); SRC-0202](https://doi.org/10.2196/65848) |  |  | 14 | ✓ | ✓ |  |  |  |  |
| [Fallah et al. (2025); SRC-0981](https://doi.org/10.1145/3717511.3747088) |  |  | 33 | ✓ |  | ✓ |  | ✓ |  |
| [Ferreira et al. (2026); CIT-0010](https://doi.org/10.1007/978-3-032-05559-0_27) | ✓ |  | – | ✓ |  | ✓ |  |  |  |
| [He et al. (2026); SRC-0757](https://doi.org/10.1016/j.pec.2026.109807) |  |  | 391 | ✓ |  | ✓ |  | ✓ |  |
| [Kim et al. (2025); SRC-0075](https://doi.org/10.1001/jamaoncol.2025.0694) | ✓ |  | 10,665 | ✓ |  |  |  |  |  |
| [Moll et al. (2024); SRC-0302](https://doi.org/10.1007/s00066-023-02190-7) | ✓ |  | 1 | ✓ | ✓ |  |  | ✓ | ✓ |
| [Montenegro et al. (2025); CIT-0008](https://doi.org/10.1109/EMBC58623.2025.11254016) | ✓ |  | 150 |  |  | ✓ |  |  |  |
| [Montenegro et al. (2025); SRC-1067](https://doi.org/10.1007/978-3-031-91838-4_19) | ✓ |  | 50 |  |  | ✓ |  |  |  |
| [Park et al. (2024); SRC-0156](https://doi.org/10.1002/cncr.35521) |  |  | 20 | ✓ | ✓ |  |  |  |  |
| [Petrou et al. (2025); SRC-0830](https://doi.org/10.1038/s44387-025-00036-4) |  | ✓ | 13 | ✓ | ✓ | ✓ |  | ✓ |  |
| [Piao et al. (2024); SRC-0344](https://doi.org/10.1177/20552076241284771) |  |  | 60 | ✓ | ✓ | ✓ |  |  |  |
| [Pisarcik et al. (2025); SRC-0050](https://doi.org/10.1016/j.acra.2025.05.065) |  |  | 40 | ✓ | ✓ | ✓ |  | ✓ |  |
| [Santos et al. (2026); SRC-0561](https://doi.org/10.1007/978-3-032-05559-0_19) | ✓ |  | 107 |  |  | ✓ |  |  |  |
| [Selvaraj et al. (2026); SRC-0002](https://doi.org/10.1016/j.pec.2025.109362) | ✓ |  | 247 | ✓ |  | ✓ |  |  |  |
| [Spuur et al. (2024); SRC-0068](https://doi.org/10.1177/15248399241285060) |  | ✓ | 12 | ✓ | ✓ | ✓ |  |  |  |
| [Sriram et al. (2026); SRC-0700](https://doi.org/10.1055/a-2794-9984) |  | ✓ | 60 | ✓ |  | ✓ |  |  |  |
| [Wang et al. (2026); SRC-0741](https://doi.org/10.3389/fpubh.2026.1845389) |  |  | 26 | ✓ |  | ✓ |  |  |  |
| [Weisman et al. (2025); SRC-0228](https://doi.org/10.2196/65670) |  |  | 15 | ✓ |  |  |  | ✓ |  |
| [Zabarsky Shasha et al. (2026); SRC-1010](https://doi.org/10.5858/arpa.2025-0072-OA) | ✓ |  | 40 | ✓ | ✓ |  |  |  |  |
| **Operative – Surgical approach selection (5)** | | | | | | | | | |
| [Dindelegan et al. (2026); SRC-0896](https://doi.org/10.3390/jcm15197533) | ✓ |  | 86 | ✓ |  | ✓ |  |  |  |
| [Griewing et al. (2024); SRC-0266](https://doi.org/10.1007/s00432-024-05964-3) |  | ✓ | 20 | ✓ | ✓ | ✓ |  |  |  |
| [Pan et al. (2026); SRC-0621](https://doi.org/10.1245/s10434-026-19176-1) |  | ✓ | 139 |  |  | ✓ |  |  |  |
| [Umihanic et al. (2025); SRC-0045](https://doi.org/10.3390/jcm14186460) | ✓ |  | 91 | ✓ |  | ✓ |  |  |  |
| [Zhang et al. (2026); SRC-0573](https://doi.org/10.1016/j.media.2026.103965) | ✓ | ✓ | 43 | ✓ |  | ✓ |  | ✓ | ✓ |
| **Operative – Margin assessment and intraoperative confirmation (4)** | | | | | | | | | |
| [Chao et al. (2025); SRC-0456](https://doi.org/10.1186/s13058-025-02064-z) | ✓ | ✓ | 132 | ✓ |  | ✓ | ✓ |  |  |
| [Andraș et al. (2026); SRC-0847](https://doi.org/10.21614/Chirurgia.3254) | ✓ |  | 29 |  |  |  |  |  |  |
| [Wang et al. (2026); SRC-0936](https://doi.org/10.1002/advs.75709) | ✓ |  | 26 | ✓ | ✓ | ✓ | ✓ |  |  |
| [Zhang et al. (2027); SRC-0648](https://doi.org/10.1016/j.bspc.2026.111384) | ✓ | ✓ | 129 | ✓ |  | ✓ | ✓ |  |  |
| **Operative – Axillary lymph node management (8)** | | | | | | | | | |
| [Angelico et al. (2025); SRC-0999](https://doi.org/10.32074/1591-951X-N1068) | ✓ |  | 90 | ✓ | ✓ |  |  |  |  |
| [Debsarkar et al. (2026); SRC-0684](https://doi.org/10.1016/j.compmedimag.2026.102704) | ✓ | ✓ | – |  |  | ✓ |  |  |  |
| [Jang et al. (2024); SRC-0417](https://doi.org/10.1109/ICDM59182.2024.00081) | ✓ | ✓ | 27 |  |  | ✓ |  |  |  |
| [Ling et al. (2025); CIT-0011](https://doi.org/10.1038/s41597-025-05586-5) | ✓ | ✓ | 1,350 |  |  | ✓ |  |  |  |
| [Pocevičiūtė et al. (2025); SRC-0152](https://doi.org/10.1016/j.compbiomed.2024.109327) | ✓ | ✓ | 62 |  |  | ✓ | ✓ |  |  |
| [Shah et al. (2026); SRC-0868](https://doi.org/10.1245/s10434-026-19482-8) | ✓ |  | 20 |  |  | ✓ |  |  |  |
| [Shen et al. (2026); SRC-0784](https://doi.org/10.21037/qims-2025-1485) | ✓ |  | 804 |  |  | ✓ |  |  |  |
| [Zheng et al. (2025); SRC-0026](https://doi.org/10.1016/j.bspc.2025.108017) | ✓ | ✓ | 1,108 |  |  | ✓ |  |  |  |
| **Operative – Reconstruction planning (7)** | | | | | | | | | |
| [Kim et al. (2024); SRC-0433](https://doi.org/10.1097/GOX.0000000000006202) |  |  | 396 | ✓ |  | ✓ |  | ✓ |  |
| [Lakhlani et al. (2025); SRC-0012](https://doi.org/10.1007/s00238-025-02274-w) | ✓ |  | 101 |  |  | ✓ |  |  |  |
| [Ozmen et al. (2026); SRC-0752](https://doi.org/10.1177/22925503261446323) |  |  | 10 | ✓ |  | ✓ |  |  |  |
| [Pinto et al. (2026); CIT-0001](https://doi.org/10.1007/978-3-032-05559-0_28) | ✓ |  | 1 |  |  | ✓ |  |  |  |
| [Saturno et al. (2023); SRC-0381](https://doi.org/10.1016/j.bjps.2023.09.030) |  | ✓ | 32 | ✓ | ✓ | ✓ |  |  |  |
| [Seth et al. (2024); SRC-0272](https://doi.org/10.3390/medicina60091500) | ✓ |  | 10 | ✓ |  | ✓ |  |  |  |
| [Zolfagharnasab et al. (2026); CIT-0006](https://doi.org/10.1007/978-3-032-05559-0_5) | ✓ |  | 36 |  |  | ✓ | ✓ |  |  |
| **Postoperative – Postoperative care and adjuvant therapy planning (22)** | | | | | | | | | |
| [Ah-thiane et al. (2025); SRC-0121](https://doi.org/10.1200/CCI-24-00230) | ✓ |  | 112 | ✓ | ✓ | ✓ |  |  |  |
| [Cheligeer et al. (2024); SRC-0252](https://doi.org/10.1186/s12911-024-02677-y) | ✓ |  | 351 |  |  | ✓ |  |  |  |
| [Dantone et al. (2026); SRC-0678](https://doi.org/10.3390/diagnostics16071023) | ✓ |  | 160 |  |  | ✓ | ✓ |  |  |
| Das et al. (2024); SRC-0375 | ✓ |  | 44 |  |  | ✓ |  |  |  |
| [Goh et al. (2025); SRC-0882](https://doi.org/10.1200/CCI-24-00243) | ✓ | ✓ | 50 | ✓ | ✓ | ✓ |  |  |  |
| [Hwang et al. (2026); SRC-0715](https://doi.org/10.1002/mp.70530) | ✓ |  | 19 |  |  | ✓ |  |  |  |
| [KARABUĞA et al. (2026); SRC-0738](https://doi.org/10.21873/cdp.10555) | ✓ |  | 411 | ✓ |  | ✓ |  |  |  |
| [Kim et al. (2025); SRC-0023](https://doi.org/10.1038/s41467-025-60763-9) |  | ✓ | 15 |  |  | ✓ |  |  |  |
| [Kim et al. (2025); SRC-0039](https://doi.org/10.1016/j.media.2025.103646) | ✓ | ✓ | 202 | ✓ | ✓ | ✓ | ✓ |  |  |
| [Li et al. (2025); SRC-1036](https://doi.org/10.1016/j.jpha.2024.101128) | ✓ | ✓ | 239 |  |  | ✓ |  |  |  |
| [Liu et al. (2025); SRC-0699](https://doi.org/10.1016/j.ijnss.2025.10.010) |  |  | – | ✓ | ✓ | ✓ |  |  |  |
| [Logan et al. (2025); SRC-0116](https://doi.org/10.3390/nu17071176) |  |  | 31 | ✓ |  | ✓ |  |  |  |
| [Nakano et al. (2026); SRC-0887](https://doi.org/10.1007/s10278-026-02344-w) | ✓ | ✓ | 369 |  |  | ✓ |  |  |  |
| [Oh et al. (2024); SRC-0248](https://doi.org/10.1038/s41467-024-53387-y) | ✓ |  | 717 |  |  | ✓ | ✓ |  |  |
| [Park et al. (2026); SRC-0570](https://doi.org/10.1200/CCI-25-00361) |  | ✓ | 98 | ✓ | ✓ | ✓ |  |  |  |
| Seah et al. (2026); SRC-0662 |  | ✓ | 21 | ✓ |  | ✓ |  |  |  |
| [Shamai et al. (2026); SRC-0478](https://doi.org/10.1016/S1470-2045(25)00727-2) | ✓ | ✓ | 2,407 |  |  | ✓ | ✓ |  |  |
| [Tsujimoto et al. (2026); SRC-0838](https://doi.org/10.1016/j.ejso.2026.111391) |  | ✓ | 100 |  |  | ✓ |  |  |  |
| [Wang et al. (2024); SRC-0328](https://doi.org/10.18653/v1/2024.clinicalnlp-1.48) | ✓ | ✓ | – |  |  | ✓ |  |  |  |
| [Witowski et al. (2026); SRC-0506](https://doi.org/10.1038/s41467-026-73088-y) | ✓ | ✓ | 3,502 |  |  | ✓ | ✓ |  |  |
| [Xiao et al. (2025); SRC-1008](https://doi.org/10.1177/00368504251399577) | ✓ |  | 72 |  |  | ✓ | ✓ |  |  |
| [Yao et al. (2024); SRC-0336](https://doi.org/10.18653/v1/2024.clinicalnlp-1.53) | ✓ | ✓ | 35 |  |  | ✓ |  |  |  |
| **Postoperative – Communication, symptom capture, and recovery support (9)** | | | | | | | | | |
| [Abi-Rafeh et al. (2024); SRC-0284](https://doi.org/10.1093/asj/sjae025) |  |  | 22 | ✓ |  | ✓ |  |  |  |
| [Boie et al. (2025); SRC-0166](https://doi.org/10.2196/68426) |  | ✓ | 104 | ✓ | ✓ |  |  |  |  |
| [Chen et al. (2026); SRC-0599](https://doi.org/10.1007/978-981-95-7299-1_9) | ✓ |  | 15 | ✓ | ✓ | ✓ |  | ✓ | ✓ |
| [Cheng et al. (2026); SRC-0680](https://doi.org/10.1080/01443615.2026.2695784) |  |  | 5 | ✓ | ✓ | ✓ |  |  |  |
| [Luo et al. (2024); SRC-0280](https://doi.org/10.1200/CCI.23.00258) | ✓ |  | 2,449 | ✓ | ✓ | ✓ | ✓ |  |  |
| [Thawinwisan et al. (2024); SRC-0278](https://doi.org/10.3233/SHTI240503) | ✓ |  | 121 |  |  |  |  |  |  |
| [Xu et al. (2024); SRC-0239](https://doi.org/10.1038/s41598-024-81052-3) |  | ✓ | 15 | ✓ | ✓ | ✓ |  |  |  |
| [Yu et al. (2024); SRC-0304](https://doi.org/10.1016/j.jbi.2024.104642) | ✓ |  | 126 |  |  | ✓ | ✓ |  |  |
| [Chen et al. (2024); SRC-0298](https://doi.org/10.1016/j.jbi.2024.104651) | ✓ | ✓ | 10 | ✓ | ✓ | ✓ |  | ✓ | ✓ |
| **Postoperative – Follow-up and long-term monitoring (12)** | | | | | | | | | |
| [Bernal-Utrera et al. (2026); SRC-0902](https://doi.org/10.1016/j.physio.2025.101838) |  |  | 14 | ✓ | ✓ | ✓ |  |  |  |
| [Burger et al. (2023); CIT-0012](https://doi.org/10.1186/s41747-023-00343-y) | ✓ |  | 31 |  |  |  |  |  |  |
| [Chang et al. (2026); SRC-0948](https://doi.org/10.1007/s10278-026-02252-z) | ✓ |  | 323 |  |  | ✓ |  |  |  |
| Chen et al. (2024); SRC-0376 | ✓ |  | 903 |  |  | ✓ |  |  |  |
| [Lee et al. (2024); SRC-0335](https://doi.org/10.1200/CCI.24.00107) | ✓ |  | 887 |  |  |  |  |  |  |
| [Kristjánsson et al. (2026); SRC-0969](https://doi.org/10.1016/j.esmorw.2026.100689) | ✓ |  | 141 | ✓ | ✓ | ✓ |  |  |  |
| [Lee et al. (2025); SRC-0170](https://doi.org/10.1007/s10549-025-07801-8) | ✓ |  | – |  |  |  |  |  |  |
| [Lilli et al. (2024); SRC-0334](https://doi.org/10.18653/v1/2024.clinicalnlp-1.13) | ✓ |  | 168 |  |  | ✓ |  |  |  |
| [Meretukov et al. (2025); SRC-0869](https://doi.org/10.3390/cancers17233836) | ✓ |  | 366 | ✓ | ✓ |  |  |  |  |
| [Sikha et al. (2026); SRC-0766](https://doi.org/10.1016/j.jbi.2026.105032) | ✓ |  | 222 |  |  | ✓ | ✓ |  |  |
| [Zazzetti et al. (2025); SRC-0928](https://doi.org/10.1200/CCI-25-00033) | ✓ |  | 209 | ✓ |  | ✓ |  |  |  |
| [Zhu et al. (2025); SRC-0022](https://doi.org/10.1038/s41746-025-01780-2) | ✓ |  | 200 |  |  | ✓ | ✓ |  |  |

---

## Practical notes for re-use

This repository can be reused in at least four ways:

1. **Audit the review decisions**  
   Follow a paper from raw retrieval to final inclusion using the stage-wise CSV logs.

2. **Reproduce corpus statistics and evidence analytics**  
   Use `title_screened_marked.csv` and `articles_categorized.csv` for the 1056-record retrieved-corpus distributions. Consult `export_fulltext_crosswalk.csv` for the linked study classifications. The study/method coding and index outputs provide the data underlying the 209-study figures; `complete_study_map.csv` and the two standalone sensitivity scripts reproduce the 60-record sample audit and complete-pool/model-scope results.

3. **Update the review with new papers**  
   Preserve the original export, screen new source records through the same stages, apply the full-text validity criteria, and document subsequent qualitative selection separately.

4. **Build task-specific subreviews**  
   Filter the comprehensive 426-record map by task, model family, evaluated model scope, clinical modality or phase; use the 209-study extraction for the fuller narrative summaries.

---

## Repository hierarchy

Paths below are relative to the repository root.

```text
.
├── README.md
├── figs
│   ├── algorithm_share_by_year.png
│   ├── clinical_workflow.png
│   ├── data_vs_train.png
│   ├── evidence_matrix.png
│   ├── framework.png
│   ├── genai.png
│   ├── general_stat.png
│   ├── graph.png
│   ├── prisma2020.png
│   ├── radar_phases.png
│   ├── repo_dist.png
│   ├── research-questions.png
│   ├── sankey.png
│   ├── search_query.png
│   ├── three_pies.png
│   ├── wordcloud.png
│   └── world_map.png
└── prisma
    ├── 01_articles_per_source
    │   ├── articles.csv
    │   ├── known_study_retrieval_check.csv
    │   └── publication_status_evidence.csv
    ├── 02_study_categorization
    │   ├── articles_categorized.csv
    │   └── export_fulltext_crosswalk.csv
    ├── 03_title_screening
    │   ├── articles_after_title_screening.csv
    │   ├── articles_rejected_by_title_screening.csv
    │   └── title_screened_marked.csv
    ├── 04_abstract_screening
    │   ├── abstract_screened_marked.csv
    │   ├── articles_after_abstract_screening.csv
    │   └── articles_rejected_by_abstract_screening.csv
    ├── 05_fulltext_screening
    │   ├── articles_after_fulltext_review.csv
    │   ├── articles_rejected_by_fulltext_review.csv
    │   ├── fulltext_review_marked.csv
    │   ├── retrieval_availability_summary.csv
    │   └── retrieval_unavailable_records.csv
    ├── 06_quality_appraisal_and_selection
    │   ├── articles_after_quality_appraisal.csv
    │   ├── articles_rejected_by_quality_appraisal.csv
    │   ├── qualitative_selection.csv
    │   ├── quality_appraisal.csv
    │   ├── quality_appraisal_evidence.csv
    │   └── validation
    │       └── decision_consistency_check.py
    ├── 07_candidate_papers
    │   ├── candidate_and_manual.bib
    │   ├── manual_search.csv
    │   └── systematic_search.csv
    ├── 08_summarized_texts
    │   ├── radar_plot.csv
    │   ├── Review-Instructions.md
    │   └── reviews_summarized.xlsx
    ├── 09_confirmed_prisma
    │   ├── confirmed_prisma.csv
    │   ├── supplementary_clinical_work.csv
    │   ├── supplementary_methodological_and_context.csv
    │   └── supplementary_related_work.csv
    ├── 10_prisma_flow
    │   ├── count_reconciliation.csv
    │   ├── exclusion_reasons_categorized.csv
    │   └── prisma2020.tex
    └── 11_study_coding
        ├── CODEBOOK.md
        ├── complete_indicator_evidence.csv
        ├── complete_map_and_scope_sensitivity.xlsx
        ├── complete_pool_correlations.csv
        ├── complete_pool_coverage.csv
        ├── complete_pool_indicator_comparison.csv
        ├── complete_pool_maturity_scores.csv
        ├── complete_pool_method_comparison.csv
        ├── complete_pool_rank_stability.csv
        ├── complete_pool_sensitivity.py
        ├── complete_study_map.csv
        ├── compute_index.py
        ├── eligible_vs_included.csv
        ├── included_study_statistics.csv
        ├── indicator_removal_sensitivity.csv
        ├── index_axis_correlations.csv
        ├── index_bootstrap_ci.csv
        ├── index_leave_one_out.csv
        ├── index_sample_size_sensitivity.csv
        ├── index_weight_perturbation.csv
        ├── method_coding.csv
        ├── phase_scores.csv
        ├── public_datasets.csv
        ├── selection_audit_evidence.csv
        ├── selection_audit_studies.csv
        ├── selection_indicator_comparison.csv
        ├── selection_sensitivity.py
        ├── selection_weighted_correlations.csv
        ├── selection_weighted_rank_stability.csv
        ├── selection_weighted_scores.csv
        ├── sensitivity_analyses.py
        ├── study_coding.csv
        ├── study_coding_evidence.csv
        ├── subdomain_indicators.csv
        ├── subdomain_scores.csv
        └── weight_sensitivity.csv
```

---

## Figure inventory

The figures in `figs/` are PNG exports of the current manuscript figures.

| File | Manuscript figure |
|---|---|
| `genai.png` | Fig. 1 – Positioning of GenAI within artificial intelligence |
| `framework.png` | Fig. 2 – Evidence-analytics framework and research questions |
| `clinical_workflow.png` | Fig. 3 – Breast surgical planning workflow |
| `prisma2020.png` | Fig. 4 – PRISMA 2020 flow diagram |
| `search_query.png`, `repo_dist.png`, `wordcloud.png`, `graph.png` | Fig. 5 – Search strategy and thematic structure |
| `general_stat.png`, `world_map.png`, `three_pies.png`, `data_vs_train.png`, `algorithm_share_by_year.png` | Fig. 6 – Descriptive analytics of the retrieved records |
| `sankey.png` | Fig. 7 – Sankey diagram of the included studies |
| `radar_phases.png` | Fig. 8 – Composite maturity profiles |
| `evidence_matrix.png` | Fig. 9 – Evidence matrix |
| `research-questions.png` | Fig. 10 – Answers to the research questions |

---

## Final note

For more info, please feel free to contact mohammad.h.zolfagharnasab@inesctec.pt or m.nasab@fe.up.pt

