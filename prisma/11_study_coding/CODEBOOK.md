# Study-level coding and composite maturity index

This folder contains the source-grounded coding of the **209 included studies** in `../09_confirmed_prisma/confirmed_prisma.csv` and the composite maturity index. The core comprises 202 database and seven manual-search studies. Primary workflow assignments are 142 preoperative, 24 operative and 43 postoperative; secondary assignments contribute fractionally to subdomain and phase scores.

The source study table is [confirmed_prisma.csv](../09_confirmed_prisma/confirmed_prisma.csv); its field definitions are in the [extraction guide](../08_summarized_texts/Review-Instructions.md).

The repository provides coded data, scoring definitions, weights and computed outputs. The complete quality-passing evidence map covers **426 records**, comprising the 209-study detailed synthesis and 217 other quality-passing records. The complete map and model-scope sensitivities supplement the detailed synthesis and the retained 60-record sampling audit; they do not change screening, appraisal or selection decisions.

## Files

| File | Content |
|---|---|
| `study_coding.csv` | One row per included study: citation key, title, primary and optional secondary workflow subdomain, 17 binary evidence indicators and evaluated sample size in the original 22-column schema |
| `study_coding_evidence.csv` | Supporting indicator evidence, evaluated sample units and denominator basis, public sources, source versions and page or section locations |
| `method_coding.csv` | One row per included study: data modalities (`;`-separated), training paradigm, and model family used in the Sankey analysis |
| `public_datasets.csv` | 98 canonical public datasets, benchmarks and guideline/text assets in the original six columns: dataset, modality, use_case, studies, link and phase |
| `subdomain_indicators.csv` | Weighted indicator proportions per subdomain (Eq. 1 of the manuscript) and the derived terms |
| `subdomain_scores.csv` | Six dimension scores (1–5) per subdomain (Eq. 2 of the manuscript) |
| `weight_sensitivity.csv` | Spearman correlation between the a priori weights and equal weights within each dimension |
| `indicator_removal_sensitivity.csv` | Rank agreement and leading subdomain after removing each of the 21 weighted terms in turn and renormalizing the remaining weights within its dimension |
| `index_weight_perturbation.csv` | Rank stability of every dimension under 10,000 random weight perturbations and a Dirichlet stress test |
| `index_bootstrap_ci.csv` | 95% bootstrap intervals (2,000 resamples of the included studies) of all 66 subdomain scores |
| `index_leave_one_out.csv` | Largest change of every subdomain score when a single study is removed, with the most influential study |
| `index_axis_correlations.csv` | Spearman correlations between maturity dimensions describing the relationships among maturity dimensions, with bootstrap and weight-perturbation stability |
| `compute_index.py` | Standalone computation of the subdomain indicator proportions, the six dimension scores, the equal-weight check and single-term removal from `study_coding.csv` and `public_datasets.csv` |
| `sensitivity_analyses.py` | Standalone reproduction of the weight perturbation, study bootstrap, leave-one-study-out and dimension-association stability analyses of the 209-study index |
| `included_study_statistics.csv` | Counts and percentages for the 209-study core, including primary phase, methods, modalities, evidence indicators and missing evaluated denominators |
| `phase_scores.csv` | Weighted phase-level profiles using fractional secondary-domain assignments |
| `index_sample_size_sensitivity.csv` | Upper-bound clinical-validation sensitivity to the 14 unestablished exact evaluated denominators |
| `eligible_vs_included.csv` | 417 quality-passing and 202 included database records compared using their original abstract-level categorization; these abstract-level categories are distinct from full-text included-study coding |
| `selection_audit_studies.csv` | Random sample of 60 non-selected quality-passing studies, in the same 22-column coding schema as the included studies |
| `selection_audit_evidence.csv` | Page-level support for all 1,020 sampled indicator ratings, evaluation denominators, workflow assignments and canonical public resources |
| `selection_indicator_comparison.csv` | All 17 indicators in the 209-study synthesis and sampled non-selected studies, with exact finite-population intervals and estimated 426-record pool proportions |
| `selection_weighted_correlations.csv` | Four dimension correlations under seven sample-weighted specifications, with bootstrap intervals |
| `selection_weighted_rank_stability.csv` | Rank agreement and leading subdomains for all six dimensions under seven specifications |
| `selection_weighted_scores.csv` | All 66 subdomain scores under seven sample-weighted specifications, with bootstrap intervals |
| `selection_sensitivity.py` | Standalone reproduction of the indicator comparison and weighted sensitivity from the public CSVs, using Python and NumPy |
| `complete_study_map.csv` | All 426 quality-passing records, with selection status, citation metadata, workflow and method assignments, 17 indicators, evaluated sample information, public resources, scope classification and source evidence |
| `complete_indicator_evidence.csv` | 7,242 record-linked evidence rows supporting all 17 indicators for each of the 426 records |
| `complete_pool_coverage.csv` | Primary phase counts for the detailed synthesis, complete pool and model-scope subsets |
| `complete_pool_indicator_comparison.csv` | All 17 indicators and clinical multimodality across the seven analysis cohorts |
| `complete_pool_method_comparison.csv` | Model family, training, clinical modality and scope-category counts across analysis cohorts |
| `complete_pool_maturity_scores.csv` | All 66 subdomain scores in seven cohorts and four specifications, with intervals and contributing-record counts |
| `complete_pool_rank_stability.csv` | Dimension rankings, leading subdomains, runner-up gaps and rank agreement with the 209-study baseline |
| `complete_pool_correlations.csv` | Four dimension correlations across the seven cohorts and four specifications, with two resource-inventory interval treatments |
| `complete_pool_sensitivity.py` | Standalone reproduction of the complete-map and model-scope results from `complete_study_map.csv` using Python and NumPy |
| `complete_map_and_scope_sensitivity.xlsx` | Companion workbook for the complete evidence map and its cohort, indicator, ranking and association summaries |

## Workflow subdomains

| Code | Subdomain | Phase |
|---|---|---|
| ID | Initial diagnosis and lesion characterization | Preoperative |
| TPA | Tumor and patient assessment | Preoperative |
| MDT | MDT evaluation, staging, and risk stratification | Preoperative |
| SDM | Patient consultation and shared decision-making | Preoperative |
| SAS | Surgical approach selection | Operative |
| MAR | Margin assessment and intraoperative confirmation | Operative |
| AXL | Axillary lymph node management | Operative |
| REC | Reconstruction planning | Operative |
| POC | Postoperative care and adjuvant therapy planning | Postoperative |
| COM | Communication, symptom capture, and recovery support | Postoperative |
| FUP | Follow-up and long-term monitoring | Postoperative |

A study is assigned to a secondary subdomain only when its contribution clearly spans two decisions; it then contributes half of its weight to each.

## Evidence indicators (binary, one per study)

| Column | Coded as 1 when the study … | Dimension |
|---|---|---|
| `patient_facing` | produces an output or interaction intended directly for patients, including information, explanation or decision support | Patient-centeredness (0.45) |
| `patient_endpoint` | measures a patient-reported or communication/experience endpoint, such as readability, empathy, comprehension, decisional quality or anxiety; readability proxies remain distinguished from observed patient benefit | Patient-centeredness (0.30) |
| `personalized` | produces patient/case-specific recommendations, risk estimates, explanations or anatomical plans; a generic class label, field extraction or segmentation mask alone is insufficient | Patient-centeredness (0.25) |
| `source_controlled` | constrains output with retrieved or explicitly supplied source/guideline content or an output schema; naming a guideline in a generic prompt alone is insufficient | Grounding and faithfulness (0.35) |
| `extraction` | addresses an extractive or structuring task grounded in a source document | Grounding and faithfulness (0.25) |
| `faithfulness_audited` | audits factual faithfulness with clinical experts | Grounding and faithfulness (0.20) |
| `open_generation` | relies on open-ended generation (enters the score as 1 − x, "bounded generation") | Grounding and faithfulness (0.20) |
| `public_data` | uses a released task-relevant dataset, benchmark or source corpus under documented open or controlled institutional research access; general pretraining assets, an unreleased author-curated collection or a public prediction tool alone do not qualify | Data availability (0.65) |
| `specialized` | develops a domain-specialized model or pipeline rather than generic one-shot prompting | Technical maturity (0.30) |
| `benchmarking` | benchmarks against comparators or human baselines | Technical maturity (0.25) |
| `external_validation` | tests a fixed model on an independently held-out external, temporal or site cohort; a random internal split or separately retrained models on several datasets does not qualify by itself | Technical maturity (0.25); Clinical validation (0.20) |
| `workflow_proximity` | evaluates a recognizable clinical work product or patient-case decision task, such as report/stage extraction, acquisition/reconstruction, clinical planning contours or reader assistance; a standalone archival prediction/segmentation benchmark alone is insufficient | Workflow integration (0.55) |
| `integrated_pipeline` | integrates several steps into one pipeline | Workflow integration (0.25) |
| `deployed` | reports actual live, pilot, implementation or trial use of the system, including educational and simulation applications; retrospective benchmarking or a proposed interface alone is insufficient | Workflow integration (0.20) |
| `real_clinical` | evaluates actual acquired patient data, including released clinical images; synthetic cases or simulated images alone do not qualify, while public benchmark status does not disqualify real clinical data | Clinical validation (0.25) |
| `human_eval` | evaluates model outputs through clinicians/patients or direct agreement with a clinician reference decision; historical pathology labels alone do not establish this feature | Clinical validation (0.20) |
| `prospective` | prospectively evaluates outputs, readers, patients or an intervention; prospective collection of the source cohort alone is insufficient | Clinical validation (0.15) |
| `sample_size` | evaluated patients when established; otherwise the evaluated cases, specimens, images, questions or other explicitly named unit. Record the evaluated denominator, not the training/pretraining cohort; leave the numeric cell blank when an exact denominator is unestablished | Clinical validation (0.20, as min{1, log10(n)/4}) |

A binary zero means the feature was not established for the evaluated breast-specific contribution; it is not a methodological rejection. Per-indicator evidence, source versions and page or section locations are recorded in [study_coding_evidence.csv](study_coding_evidence.csv). The same definitions apply across all included studies. Source versions and task-specific metrics must be matched; mixed-domain totals and pretraining cohorts cannot substitute for a breast-specific evaluated denominator.

**Resource access.** A named institutional release may require a standard application, licence or data-use agreement, as for UK Biobank, THYME2 and the IKNL synthetic NCR dataset. Such research access is distinguished from unrestricted open access in the supporting evidence. An unpublished author-curated collection offered only on request does not establish a released resource. The [IKNL release and access terms](https://iknl.nl/en/ncr/synthetic-dataset) document standardized research access to its synthetic breast cancer dataset; the underlying real NCR patient data remain restricted.

**Missing evaluated sample sizes.** The 209 studies include 195 established numeric evaluated denominators and 14 unestablished exact denominators. Their `sample_size` cells remain blank, with the reason, available sample information and evaluated units retained in `study_coding_evidence.csv`. A blank contributes zero to the demonstrated sample-size component of the primary index, without being interpreted as zero participants. The upper-bound sensitivity is documented in `index_sample_size_sensitivity.csv`; no numeric sample is invented. Even reported n values use heterogeneous units and must not be summed as patients.

**Derived terms.** Evidence volume is `ln(1+W_s)/ln(1+max W)` (Technical maturity, 0.20), where `W_s` is the total study weight of the subdomain. Dataset breadth is the number of distinct canonical public assets linked to that subdomain divided by the largest such count (Data availability, 0.35). The 98 released assets, used by 93 included studies, include distinct derived datasets, benchmarks and modalities sharing source cohorts. True aliases/access portals are consolidated and overlap is documented; breadth measures resource availability, not the number of independent cohorts or replications.

Dimension scores use the stated weights: `S_d(s) = 1 + 4 * sum_i w_i * x_i(s)`. The final coding records 14 prospective evaluations and seven deployment/pilot uses. Those seven include educational and simulation applications; the count does not imply seven routine clinical services.

## Model scope

The model scope covered content-generating language, image, structured-data and scene models, including autoregressive language models, GANs, diffusion models, variational autoencoders, neural image priors and neural rendering. It also covered pretrained language and vision–language models, and reusable self-supervised or masked-representation foundation encoders, used for breast-specific extraction, prediction or segmentation. Promptable foundation models such as SAM were included for image- and prompt-conditioned mask generation. A qualifying component had to be implemented and empirically evaluated, including substantive breast-specific comparisons with generative methods. Conventional task-specific classification or segmentation using standard supervised pretraining or ImageNet transfer alone was outside this model scope. Model architecture, pretraining objective and the evaluated breast-specific component determined inclusion.

## Method coding categories

* **Training paradigm**: Inference-only / prompting; Supervised training / fine-tuning; Self-supervised pretraining; Weakly-supervised learning; Others (semi-/unsupervised; federated).
* **Model family**: Large Language Model (LLM); Vision-Language-Model (VLM); Foundational model; RAG & Agentic Systems; Diffusions/GANs; 3D modeling & XR.
* **Data modality**: Clinical / guideline text; Clinical variables; Mammogram; Ultrasound; MRI; CT; X-ray; Histopathology / Pathology; Genomics/Transcriptomics; Exterior breast (RGB).

Clinical/guideline text means report, dialogue or source-document content actually used by the model. Structured covariates such as age, stage and laboratory fields are coded separately as **Clinical variables**; genuinely textualized clinical case fields processed as report/context text retain that input distinction in the extraction. A generic class-name prompt does not create an extra clinical text modality. The final core has **34 studies with multiple clinical data modalities**; 106 use clinical/guideline text and 12 use structured clinical variables (nonexclusive).

## Review counts and linked decisions

The active quality pool is **484 = 426 passing + 58 excluded**. Qualitative selection retains **209** and does not select **217** of the 426 passing records. The 439-record qualitative audit includes 426 active decisions and thirteen earlier-stage dispositions: three duplicate/version consolidations, eight scope corrections and two publication-status exclusions. The complete identified-record partition is **1,846 = 779 duplicate removals + 275 title exclusions + 182 abstract exclusions + 126 full-text exclusions + 58 quality exclusions + 217 qualitative nonselections + 209 included**.

Retrieved-corpus figures use the 1,056 database records entering title screening. Abstract-level labels are retained for the database-pool selection comparison and remain distinct from full-text included-study coding.

Methodological decisions are in [quality_appraisal.csv](../06_quality_appraisal_and_selection/quality_appraisal.csv), with source support in [quality_appraisal_evidence.csv](../06_quality_appraisal_and_selection/quality_appraisal_evidence.csv). Synthesis decisions are in [qualitative_selection.csv](../06_quality_appraisal_and_selection/qualitative_selection.csv).

## Selection sensitivity

The appendix comparison uses a simple random sample without replacement of 60 of the 217 quality-passing studies not selected for the synthesis. The sampling frame was sorted by source record identifier, DOI and title before applying Python `random.Random(20261027).sample`. Rows in `selection_audit_studies.csv` retain the random draw order. The 17 binary definitions above were applied to the complete texts, with supporting pages or sections in `selection_audit_evidence.csv`. A zero denotes a feature not established for the evaluated breast-specific contribution. The audit and sensitivity leave the 209 included studies and the original maturity scores unchanged.

Each included study receives weight 1 and each sampled non-selected study receives weight 217/60, giving a total estimated pool weight of 426. Secondary workflow assignments split each study's weight equally. Indicator intervals are pointwise 95% exact intervals obtained by inverting the hypergeometric distribution for the 217-record non-selected population. Estimated pool intervals combine those population-count limits with the fixed 209-study counts.

The primary weighted specification retains the original resource-breadth term. Additional specifications use the observed union of public resources, calibration to the known non-selected primary-subdomain totals, indicator-only scores, primary assignments only for the sampled records, and maximum sample-size terms for the 21 sampled records without an established single evaluation denominator. The observed resource union is a distinct-resource count in the assessed records, rather than an extrapolated count for the whole pool. Indicator-only scores omit the resource-breadth, evidence-volume and evaluated-sample-size terms and renormalize the remaining weights within each dimension.

Score, rank and correlation intervals use 10,000 finite-population-rescaled bootstrap replicates, with NumPy seed 2026102703 and the 209 included ratings fixed. Multinomial sample multiplicities `m` are converted to replicate weights `(217/60) × [1 + c × (m − 1)]`, where `c = sqrt[(1 − 60/217) × 60/59]`. Calibration is repeated within each replicate. Intervals quantify sampling uncertainty conditional on the coded evidence and each stated score specification.

The synthesis has more external-validation evidence than the sample-estimated quality-passing pool (35.9% versus 22.7%) and less public task data (44.5% versus 62.6%). Public task data are recorded for 48 of the 60 sampled records (80.0%; exact non-selected-population interval 69.6%–88.0%). Across the seven specifications, data–technical correlations range from 0.45 to 0.75 and patient–data correlations from −0.46 to −0.31. Grounding has the lowest primary rank agreement (0.54); data-availability rank agreement is 0.67. In the indicator-only specification, the respective headline correlations are 0.45 (95% interval 0.04 to 0.69) and −0.38 (−0.51 to 0.05). These sampling estimates remain identifiable alongside the complete-pool counts below.

To reproduce all four output CSVs without changing the source files:

```sh
python prisma/11_study_coding/selection_sensitivity.py /tmp/selection-sensitivity
```

## Complete quality-passing map and model-scope sensitivity

### Evidence map and analysis cohorts

`complete_study_map.csv` contains one row for every quality-passing record: **426 = 209 selected + 217 non-selected**. The 209 included-study indicator ratings and workflow assignments are retained. The remaining records extend the source-grounded full-text extraction, including the 60-record audit. `complete_indicator_evidence.csv` provides 17 evidence rows per record. The earlier audit evidence is retained with its detailed source versions, evaluation-denominator, public-resource and workflow-assignment entries. Author and year metadata are provided for all 426 records; publication venue is recorded where established in the existing citation material. A blank venue is not an inferred publication status.

Primary phase counts in the complete pool are **315 preoperative, 40 operative and 71 postoperative**, compared with 142, 24 and 43 in the detailed synthesis. The complete map contains **254 records using public task resources (59.6%), 96 reporting external or temporal validation (22.5%), 21 prospective evaluations (4.9%) and 10 deployment or pilot uses (2.3%)**. The 51 studies combining clinical modalities are distinguished from separate single-modality experiments. The inventory comprises 207 named resources, including derived assets that may share source cohorts; it is not a count of independent patient cohorts.

The scope field describes the implemented, evaluated breast-specific contribution:

| Code | Evaluated contribution | Full pool | Detailed synthesis |
|---|---|---:|---:|
| G | Content-generating language, image, structured-output or neural-rendering component, including substantive generative comparisons or generation within an evaluated pipeline | 301 | 148 |
| M | Mask-generating foundation-model application without additional established content generation | 27 | 8 |
| E | Representation, embedding, classification, regression or registration application without evaluated content generation | 97 | 52 |
| A | Adjacent application without an established qualifying generative component for the restricted analysis | 1 | 1 |

Autoregressive structured answers qualify as generation; generative pretraining or frozen generative-model features alone do not. The strict analysis uses G. A separate **G+M** analysis retains prompt-conditioned mask generation, yielding 328 full-pool and 156 selected records. These analytical subsets do not alter the original scope decisions or the 209-study selection.

Seven cohorts are reported: the detailed synthesis (209), complete pool (426), selected G (148), complete-pool G (301), selected G+M (156), complete-pool G+M (328), and the overlap-family-weighted complete pool. The last retains all 426 records and gives each of five linked evaluation families total weight one, yielding total evidence weight 420. The families are CIT-0007/CIT-0010, CIT-0009/SRC-1067, SRC-0383/SRC-0266, SRC-0595/SRC-0991/SRC-0950 and SRC-1041/SRC-0334. Dataset reuse alone does not establish such a family; 420 is not an asserted count of independent patient cohorts.

### Scoring and intervals

Every record contributes total weight one, divided equally across its assigned subdomains. Evidence volume and canonical resource breadth are recomputed within each cohort. Four score specifications are provided: the original weights; indicator-only scores excluding breadth, evidence volume and sample size; external validation assigned only to clinical validation; and both changes together. Remaining within-dimension weights are renormalized. The 86 unestablished evaluated denominators in the full map (14 selected and 72 non-selected) remain blank; heterogeneous evaluated units are not pooled as patients.

Intervals use 2,000 whole-record bootstrap resamples per cohort, with NumPy seed 2026110201 plus the cohort index in the order listed above. All of a record's workflow assignments are resampled together. The overlap analysis resamples linked families as clusters. Primary `ci_low` and `ci_high` values recompute resource inventories within each resample. The `*_fixed_inventory` alternatives hold the observed inventory of that same analysis cohort fixed. Neither changes the cohort-specific point estimate to the original-209 fixed-breadth counterfactual used in the sampling audit. Replicates without an estimable subdomain score are omitted from the corresponding interval, and the valid count is recorded. Intervals describe resampling stability conditional on the coded evidence and index specification.

These whole-record intervals and cohort-specific point scores answer a different question from the 60-record audit, which keeps the 209 ratings fixed and estimates the remaining finite population. Exact complete-pool indicator proportions replace sampling estimates when describing the observed 426 records. The retained sampling audit continues to provide its calibration, primary-assignment, fixed-original-breadth and missing-denominator specifications.

### Results and reproduction

Under the original specification, the complete pool retains the six leading subdomains of the detailed synthesis. Rank correlations with the 209-study profiles are 0.98 for patient-centeredness, 0.80 for grounding, 0.75 for data availability, 0.93 for technical maturity, 0.97 for workflow integration and 0.85 for clinical validation. Preoperative coverage remains dominant and operative planning remains the smallest phase in all scope variants.

Model restriction changes the grounding and workflow leaders. In the complete-pool G analysis, follow-up leads grounding and MDT/staging leads workflow integration. With G+M, surgical approach selection leads workflow integration by 0.015 points. Tumor/patient assessment remains technically strongest; its data-availability lead in G is only 0.004 points over initial diagnosis. The data–technical correlation is 0.61 in the detailed synthesis, 0.58 in the complete pool and 0.32 in complete-pool G. The corresponding patient–data estimates are −0.57, −0.27 and −0.13. All score specifications, intervals, runner-up gaps and rank orders are provided in the output CSVs.

To reproduce the six complete-pool result CSVs and a JSON result bundle in a separate directory:

```sh
python prisma/11_study_coding/complete_pool_sensitivity.py /tmp/complete-pool-sensitivity
```

The script reads `complete_study_map.csv`; Python 3 and NumPy are required. Source CSVs, the 209-study coding and all review decisions are read only during reproduction.
