# README — Article Review CSV Guide

The `reviews_summarized.xlsx` workbook organizes the 209 included studies in the original topic sheets. The same 209 rows in the original eleven-column extraction template are in `../09_confirmed_prisma/confirmed_prisma.csv`. The `Related work` sheet compares 17 reviews using 12 columns: Title, BibTex, Year, Domain, Scope, PR, OP, PO, GA, WM, DA and ES. Its comparison criteria and coverage levels match manuscript Table 1. The goal is consistent, concise extraction that readers can compare, filter and analyze.

The study-sheet headers `Full-text file`, `Bibtex` and `Training  Approach` correspond to CSV columns `path_to_fulltext`, `bibtex_to_cite` and `Training Approach`. Full-text cells contain public article links rather than local file paths.

## General Instructions

- Fill **one row per article**.
- Use the exact column names in the CSV.
- Keep entries **concise but specific**.
- When information is not available in the paper, write `NA`.
- Do **not** invent missing details.
- Use consistent terminology across papers whenever possible.
- For metrics, datasets, and model names, prefer the wording used in the paper.

## CSV Columns and What to Write

| Column name | What to include | Guidance / expected format |
|---|---|---|
| `title` | Full title of the paper | Copy the official paper title exactly as written. |
| `path_to_fulltext` | Public link to the evaluated article | Use a DOI, publisher or public repository URL. Preserve the evaluated version, especially where accepted-manuscript or author-version numerical results differ from the final article. |
| `bibtex_to_cite` | Citation key | Use the study key from `../07_candidate_papers/candidate_and_manual.bib`; enter the key only, not raw citation markup. |
| `Summary of the paper (highlighting novelty & goals)` | A short summary of the paper | Write a short paragraph covering: **(1)** the problem addressed, **(2)** the main goal, **(3)** what is novel or different from prior work, and **(4)** the main takeaway. Avoid copying the abstract word-for-word. |
| `Datasets names (also is public or private)` | All datasets used in the study | List each dataset and label it as `public` or `private`. Example: `BraTS (public); Internal hospital cohort (private)`. If both training and external validation datasets are used, include both. |
| `Baseline model/architecture` | The main model, backbone, comparator, or baseline used | Record the architecture or model family used in the study, such as `U-Net`, `ResNet-50`, `Type of ViT`, `3D CNN`, `Random Forest`, or `GPT 4.5` or etc. If the paper compares multiple baselines, list the all but key ones first. |
| `Training Approach` | How the model was trained | Include the learning setup and any important strategy, such as `supervised learning`, `semi-supervised learning`, `self-supervised pretraining`, `fine-tuning`, `reinforcement learning`, `prompt engineering / inference-only`, `federated learning`, or `weak supervision`. |
| `Medical Phase (pre/post)` | The clinical timing of the data or task | Record the clinical phase consistently: preoperative, operative/treatment or postoperative. The original header is retained; detailed primary and secondary workflow assignments are in stage 11. |
| `Medical Modality` | The medical data source or acquisition modality | Examples: `MRI`, `CT`, `X-ray`, `RGB image`, `Ultrasound`, `Histopathology`, `Genetics`, or `Multi-modal (with stating the ones)`. |
| `Model input modality` | What the model directly receives as input | Examples: `image-only`, `text-only`, `image+text`. These can also include `tabular clinical data`, `time series`, `video`, `multi-modal image + tabular` in case the study include those. This is about the model input, not the broader medical modality only. |
| `Evaluation Metric & corresponding value` | The reported evaluation metrics and their values | Report the principal breast-specific result with its metric, evaluated unit and split. Example: `External test, 100 patients: AUC=0.95`. Keep pooled multicancer, development, synthetic-case and final-publication results distinct. |

## Recommended Writing Rules

### 1. Summary field
The summary should focus on:
- the clinical or technical problem,
- the study objective,
- the novelty,
- and the main result or conclusion.

A strong summary usually answers:
- What problem does the paper solve?
- Why is it important?
- What is new compared with previous work?
- What did the authors show?

### 2. Dataset field
For dataset reporting:
- include datasets used for training, validation, testing and external validation, with their separate sample units and counts,
- mark **public**, **private** or access not reported according to the source; missing access information does not establish that data are private,
- mention if the dataset is from a single center, multi-center, or in-house when relevant.

Suggested format:

```text
Dataset A (public); Dataset B (private); External test cohort (private)
```

### 3. Model / baseline field
If the paper proposes a new method, include:
- the proposed model,
- and optionally the strongest baseline(s) used for comparison.

Suggested format:

```text
Proposed: Swin-UNet; Baselines: U-Net, nnU-Net, ResNet-50
```

### 4. Training approach field
Capture the main training strategy, not low-level hyperparameters unless essential.

Examples:
- `Supervised learning with 5-fold cross-validation`
- `Transfer learning from ImageNet`
- `Self-supervised pretraining followed by fine-tuning`
- `Federated learning across 3 hospitals`
- `Weakly supervised classification`

### 5. Medical phase field
Use this field consistently:
- preoperative = assessment and planning before surgery
- operative/treatment = approach, margins, axillary management or reconstruction
- postoperative = adjuvant care, recovery or follow-up
- both / `NA` = cross-phase or not clearly specified; detailed mapping is recorded separately in stage 11

### 6. Evaluation metrics field
Please preserve the metric names used by the authors and provide values in a compact format.

Suggested format:

```text
Accuracy=0.89; AUC=0.93; F1=0.84
```

For segmentation or detection studies, examples include:

```text
Dice=0.87; IoU=0.79; Sensitivity=0.91
```

If the paper reports results for multiple datasets, you may write:

```text
Internal: AUC=0.94; External: AUC=0.90
```

## Missing or Ambiguous Information

If the paper does not clearly state a required item:
- use `NA`,
- do not guess,
- and keep the rest of the row complete.

If a paper uses unusual terminology, map it to the closest standard wording while staying faithful to the paper.

The current coding has **195 established evaluated denominators and 14 unestablished exact denominators**. Missing numeric sample sizes remain blank in `../11_study_coding/study_coding.csv`; available sample information, units and supporting sources are in `study_coding_evidence.csv`. A missing denominator is not zero participants. Training/pretraining cohorts and repeated ratings do not replace evaluated patient counts.

The complete public-resource inventory contains **98 assets used by 93 studies**. The manuscript table illustrates **38 resources**, each with a distinct representative study. Derived resources can share a source cohort. Source versions and breast-specific metrics remain explicit in the extraction cells.

## Roles and Recommendations

Extraction was divided among four authors by model-family sheet: `LLM` and `RAG-Agentic`; `VLM` and `Diffusions`; `Foundation models`; and `Mixed`.

If a paper uses unusual terminology, map it to the closest standard wording while staying faithful to the paper.
