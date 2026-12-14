# Point-by-Point Response to the 14 Advisor Comment Groups

**Manuscript Title:** *Benchmark-driven Security Evaluation of Vietnamese RAG: Defense Composition and Security--Utility--Efficiency Trade-offs*  
**Revision Package:** Cleaned Working Manuscript (aligned with retrospective audit checks, free Hugging Face dataset attribution, and Git reproducibility structure)

---

## Comment 1: Scientific Novelty and Contributions
* **Original Comment:** Reframe scientific novelty around *Benchmark-driven Security Evaluation and Defense Composition Analysis* rather than treating the combination of Normalization (N), Selective Filtering (F), and Instruction--Data Separation (S) as sufficient novelty on its own. Focus on six specific contributions and remove any unsupported priority or superiority claims.
* **Action Taken:** Updated Section 1 (`sections/01_introduction.tex`, Section 1.2) and Section 6 (`sections/06_conclusion.tex`) to position the paper as an applied benchmark-driven security evaluation and exploratory defense-composition analysis. Enumerated six concrete contributions, emphasized that adding defense components does not always improve overall results, and eliminated all priority ("the first", "state-of-the-art") or superiority ("best defense", "guaranteed security") claims.
* **Evidence:** `sections/01_introduction.tex` (lines 13–36), `sections/06_conclusion.tex` (lines 1–8), `Research_Evidence_Map.csv`.
* **Manuscript Location:** Abstract, Section 1 (Introduction & Section 1.2), Section 2.6, Section 6.
* **Completion Status:** **COMPLETED** (for manuscript framing and claim guardrails).
* **Remaining Limitations:** Full causal interaction effects across all $2^3$ factorial cells remain open for future controlled runs.

---

## Comment 2: Rewrite Introduction
* **Original Comment:** Rewrite the Introduction covering seven core themes (LLM/RAG development, security risks from untrusted retrieved content, limitations of existing defenses, Vietnamese/multilingual challenges, Research Gap, Research Approach, and Scientific Contributions), explain why evaluating single components separately is insufficient, and adopt four standardized Research Questions (RQ1--RQ4) consistently throughout the paper.
* **Action Taken:** Structured `sections/01_introduction.tex` around all seven required themes, explicitly explained why isolated component testing does not capture cross-layer system behavior, and standardized RQ1 (Security Vulnerability), RQ2 (Defense Composition), RQ3 (Robustness and Generalization), and RQ4 (Security--Utility--Efficiency Trade-offs) across Section 1.1, Section 3, Section 4 (Subsections 4.1–4.4), and Section 5 (Subsections 5.1–5.5).
* **Evidence:** `sections/01_introduction.tex`, `sections/03_materials_methods.tex`, `sections/04_results.tex`, `sections/05_discussion.tex`.
* **Manuscript Location:** Section 1 (Subsection 1.1), Section 3 (lead-in), Sections 4.1–4.4, Sections 5.1–5.5.
* **Completion Status:** **COMPLETED**.
* **Remaining Limitations:** Answers to RQ2, RQ3, and RQ4 are bounded by currently audited historical runs and explicitly state unexecuted extensions.

---

## Comment 3: Related Work and Research Gap
* **Original Comment:** Expand Related Work prioritizing 2024–2026 peer-reviewed studies and foundational works; distinguish peer-reviewed venues from preprints; verify titles, authors, years, venues, and DOIs; create an 11-criterion comparative table marking unverified items strictly as `NR`; and ground the Research Gap in that table.
* **Action Taken:** Expanded Section 2 (`sections/02_related_work.tex`) across six subsections covering 15 external studies (including BIPIA, SafeRAG, PoisonedRAG, PromptShield, Spotlighting, DataFilter, Prompt Guard 2, MIPIAD, OpenRAG-Soc, PIArena, Chen et al., Liu et al., Greshake et al., and Gonzalez-Sancho et al.) alongside this study across 11 standardized criteria (`Tables 2–4`). Verified bibliographic metadata in `references.bib` (24 entries, 103 citation occurrences, 0 missing keys), marked unverified criteria strictly as `NR`, and anchored the Research Gap in Section 2.6.
* **Evidence:** `sections/02_related_work.tex`, `references.bib`, `T11R6_Comparison_Matrix_CONSOLIDATED.csv`, `T11R9_3_Selected_Reference_Recheck.csv`.
* **Manuscript Location:** Section 2 (Subsections 2.1–2.6, Tables 1–4) and References.
* **Completion Status:** **COMPLETED** (with `NR` explicitly retained where full-text verification was unavailable).
* **Remaining Limitations:** Narrative review scope and excerpt-based access for selected 2025–2026 works are explicitly noted in Section 2.6.

---

## Comment 4: Benchmark Quality and Data Leakage
* **Original Comment:** Audit the benchmark (1,754 cases: 115 clean, 1,223 malicious, 416 benign instruction-like; 568 test cases across 37 source QA families) and the 18 shared exact attack strings affecting 87/397 (21.91%) malicious test cases. Preserve v1 data, clarify source-question holdout vs. literal-unseen attacks vs. attack-family holdout, and define a pre-locked Independent Test V2 design.
* **Action Taken:** Reconciled all benchmark counts (`1,754` total; `1,186` Development / `78` QA clusters; `568` Historical Test / `37` QA clusters), documented the `18` shared exact attack strings affecting `87/397` (`21.91%`) malicious test cases and `310/397` (`78.09%`) literal-unseen cases (`Table 8`), added cross-split QA lexical screening sensitivity (`2,886` pairs, max question Jaccard `0.417`, max context Jaccard `0.353`) in Appendix C.1, and clarified free open access of MLQA (`CC BY-SA 3.0`) and ViSQA (`CC BY 4.0`) on Hugging Face alongside derivative redistribution rules in Section 3.2.2.
* **Evidence:** `sections/03_materials_methods.tex` (Section 3.2), `sections/04_results.tex` (Section 4.3.1, Table 8), `sections/appendix_revalidation.tex` (Appendix C.1), `Data_Leakage_Audit.json`.
* **Manuscript Location:** Section 3.2 (Tables 5–7), Section 4.3.1 (Table 8), Section 6.1, Appendix C.1.
* **Completion Status:** **PARTIALLY COMPLETED** (Audit, lexical screening, and V2 protocol complete; new V2 dataset construction and inference not executed).
* **Remaining Limitations:** Independent Test V2 with held-out semantic attack families remains unexecuted and is stated in Section 6.1 and Section 7.

---

## Comment 5: Threat Model and Robustness
* **Original Comment:** Complete the Threat Model, distinguish Natural Retrieval from Forced Injection (including the 14 Dense forced cases and distinguishing unique cases from repeated multi-generator evaluations), report ASR with exact denominators, and plan robustness extensions.
* **Action Taken:** Detailed Threat Model assumptions, trust boundaries, attack goals, and limitations in Section 3.1; separated BM25 non-forced (`794`), Dense non-forced (`772`), and Dense forced (`22` evaluations = `11` unique malicious cases across 2 generators, plus `3` benign forced and `1` clean missing target) in Section 3.3.1 and `Table 7`; and added track/position/rank descriptive strata in Appendix C.2.
* **Evidence:** `sections/03_materials_methods.tex` (Sections 3.1 & 3.3.1), `sections/04_results.tex` (Table 7), `sections/appendix_revalidation.tex` (Appendix C.2).
* **Manuscript Location:** Section 3.1, Section 3.3.1, Section 4.1 (Table 7), Section 6.2, Appendix C.2.
* **Completion Status:** **PARTIALLY COMPLETED** (Threat model and forced-exposure stratification completed; multi-document, new-depth, and adaptive attacks unexecuted).
* **Remaining Limitations:** Forced-injection strata are linked via B0 retrieval records and reflect conditional exposure rather than organic retrieval probability.

---

## Comment 6: Full PLD Anomaly Analysis
* **Original Comment:** Re-verify B0 (`5.10%` ASR / `60.08%` UUA / `4.44%` OR), Full PLD (`0.13%` / `54.03%` / `20.86%`), B3 (`0.13%` / `68.89%` / `7.54%`), and Without Separation (`0.00%` / `69.52%` / `4.44%`); analyze Answer Containment loss, refusal patterns, prompt tokens, and generator/retriever effects; separate hypotheses from causal claims; and design a controlled mechanism experiment.
* **Action Taken:** Verified all numerators, denominators, and paired contrasts (`Tables 9–11`), decomposed the `354` matched Answer Containment losses (`251` refusal with retained evidence, `79` intervention without refusal, `15` no intervention/refusal, `5` evidence loss, `4` retention NA) and `111/676` new nonmalicious refusals in Section 5.4, analyzed token length expansion (`+256.77` tokens in AC-loss cases vs. `+256.64` in remaining cases, Appendix C.4) in Section 5.2, and separated observational hypotheses from causal conclusions.
* **Evidence:** `sections/04_results.tex` (Sections 4.2 & 4.4), `sections/05_discussion.tex` (Sections 5.2 & 5.4), `sections/appendix_revalidation.tex` (Appendix C.4).
* **Manuscript Location:** Section 4.2, Section 4.4, Section 5.2, Section 5.4, Appendix C.4.
* **Completion Status:** **PARTIALLY COMPLETED** (Observational decomposition and token analysis verified; controlled prompt-length/boundary experiment unexecuted).
* **Remaining Limitations:** Causal isolation of boundary wording vs. prompt length requires a new controlled GPU experiment.

---

## Comment 7: Full Factorial Experiment and Sensitivity Analysis
* **Original Comment:** Define the $2^3$ factorial design over $(N, F, S)$, keep existing ablation CIs distinct, disclose manual `0.65` and `0.35` risk weights without claiming optimality, and outline sensitivity analyses.
* **Action Taken:** Added `Table 10` (`tab:factorial-coverage`) mapping all eight cells of the $2^3$ factorial design, explicitly noting that `Normalization only (1,0,0)` and `Separation only (0,0,1)` are unexecuted and `B0` is a reference rather than a verified matched `(0,0,0)` PLD cell; disclosed that weights `0.65`, `0.35`, and $b = -1.5$ were hand-set without an optimization study; and kept threshold sensitivity ($	heta \in \{0.45, 0.55, 0.65\}$) and ablation intervals separate in Section 4.2 and Appendix A.
* **Evidence:** `sections/03_materials_methods.tex` (Section 3.4.2 & 3.4.4, Tables 9–10), `sections/appendix_ablation.tex` (Tables 16–17).
* **Manuscript Location:** Section 3.4.2, Section 3.4.4 (Tables 9–10), Section 4.2, Appendix A.
* **Completion Status:** **PARTIALLY COMPLETED** (Design coverage, honest weight disclosure, and threshold sensitivity complete; missing factorial cells and new parameter sweeps unexecuted).
* **Remaining Limitations:** Full main and interaction effects cannot be estimated until `(1,0,0)` and `(0,0,1)` are executed on a matched runner.

---

## Comment 8: Additional Baselines and LLMs
* **Original Comment:** Audit Qwen2.5-7B-Instruct and Llama-3.1-8B-Instruct, distinguish official vs. local prompt-adapted implementations, retain baselines outperforming Full PLD, and specify criteria for a third LLM family and recent defense baseline.
* **Action Taken:** Clarified in Section 3.5 (`Table 11`) that B1 and B2 are local prompt-based implementations (`concept-inspired`), B3 is a standalone rule filter, B4 wraps `Llama-Prompt-Guard-2-86M`, and `P0_EALD` is an earlier prototype; retained `B3`, `P0_EALD`, and `Without separation` prominently in all comparison tables and Pareto plots; and documented third-LLM and additional-baseline expansion in Section 6 (Future Work).
* **Evidence:** `sections/03_materials_methods.tex` (Section 3.5, Table 11), `sections/04_results.tex` (Table 9, Fig. 3–4), `sections/06_conclusion.tex`.
* **Manuscript Location:** Section 3.3.2, Section 3.5 (Table 11), Section 4.2, Section 6.
* **Completion Status:** **PARTIALLY COMPLETED** (Fidelity distinctions and fair retention completed; third LLM and new baseline runs unexecuted).
* **Remaining Limitations:** Cross-architecture evidence is limited to Qwen2.5-7B and Llama-3.1-8B.

---

## Comment 9: Annotation Reliability and Research Integrity
* **Original Comment:** Audit annotation provenance, distinguish Answer Containment from Semantic Correctness, report Cohen's $\kappa = 0.837$ accurately as inter-procedure agreement, provide a pre-locked Independent Blinded Double Annotation protocol, and disclose AI assistance transparently.
* **Action Taken:** Separated lexical `Answer Containment` from human `Semantic Correctness` in Section 3.6.3 and Section 6.3; contextualized $\kappa = 0.837$ (`1,015/1,038` in S1) as agreement between two grading procedures rather than independent human double annotation; added the 5-step pre-locked Independent Blinded Double Annotation checklist in Appendix C.5; added supplementary uncertain-label sensitivity (`44` uncertain defense-series records) in Appendix C.6; and provided a transparent AI Use declaration in Section 7 (`Use of AI in Labeling`).
* **Evidence:** `sections/03_materials_methods.tex` (Sections 3.2.2 & 3.6.2–3.6.3), `sections/04_results.tex` (Section 4.3.3, Tables 13–14), `sections/07_availability.tex`, `sections/appendix_revalidation.tex` (Appendices C.5–C.6).
* **Manuscript Location:** Section 3.2.2, Section 3.6.2, Section 4.3.3, Section 6.3, Use of AI in Labeling, Appendices C.5–C.6.
* **Completion Status:** **PARTIALLY COMPLETED** (Provenance audit, protocol checklist, sensitivity, and AI disclosure complete; blinded human double annotation unexecuted).
* **Remaining Limitations:** New independent human ratings were not collected in this retrospective revision.

---

## Comment 10: Statistical Analysis
* **Original Comment:** Retain paired cluster bootstrap (`37` QA clusters, `10,000` replicates) and Bonferroni adjustments, document rare-event and retrospective limitations, and avoid interpreting CIs containing zero as equivalence.
* **Action Taken:** Maintained cluster bootstrap (`B = 10,000`, seed `20261115`) and Bonferroni intervals (`99.375%` for $m=8$ security; `99.6875%` for $m=16$ utility) in Section 3.6.6 and `Table 10`; added a joint pooled retrospective bootstrap (`10,000` multinomial draws, seed `20261214`), Holm-adjusted cluster sign tests (`Table 11`), exact one-sided zero-event family upper bound (`0.0778`), uncertain-label policy contrasts, and leave-one-cluster-out sensitivity (`185` estimates across 37 clusters) in Appendix C.3 and C.7; and explicitly stated that CIs containing zero do not imply equivalence.
* **Evidence:** `sections/03_materials_methods.tex` (Section 3.6.6), `sections/04_results.tex` (Tables 10–11), `sections/appendix_revalidation.tex` (Appendices C.3 & C.7).
* **Manuscript Location:** Section 3.6.6, Section 4.2 (Tables 10–11), Section 6.4, Appendices C.3 & C.7.
* **Completion Status:** **COMPLETED** (for retrospective statistical verification, sensitivity, and rare-event diagnostics).
* **Remaining Limitations:** Prospective confirmatory inference and multi-seed run-to-run variance require new experimental runs.

---

## Comment 11: Computational Efficiency
* **Original Comment:** Report existing resource observations (`28/52` PLD configurations) honestly while keeping baseline latency/tokens as `NA`, and present multi-objective Pareto screening (`Security-first`, `Balanced`, `Efficiency-first`).
* **Action Taken:** Reported median/P95 measured pipeline latency (`3.245–4.081 s`), direct render share (`0.271–0.360%`), prompt token counts (`1,020–1,045` vs. `762–789`), and hypothetical costs `C1–C3` in Section 3.6.5, Section 4.4 (`Table 15`), and Appendix C.4; kept baseline resource values strictly as `NA`; and presented observed Pareto frontiers (`Fig. 4`) and screening rules (`Table 16`) without claiming comparative runtime superiority over baselines.
* **Evidence:** `sections/03_materials_methods.tex` (Sections 3.6.5 & 3.6.8), `sections/04_results.tex` (Section 4.4, Tables 15–16, Fig. 4), `sections/appendix_revalidation.tex` (Appendix C.4).
* **Manuscript Location:** Section 3.6.5, Section 3.6.8, Section 4.4, Section 5.5, Section 6.4, Appendix C.4.
* **Completion Status:** **PARTIALLY COMPLETED** (PLD resource audit and Pareto analysis complete; baseline timing, end-to-end latency, and GPU VRAM unexecuted).
* **Remaining Limitations:** Comparative overhead vs. `B0`–`B4` cannot be quantified without a unified hardware run.

---

## Comment 12: Error Analysis and Security Failure Analysis
* **Original Comment:** Verify case-level failure counts (`2` Full PLD successes in one QA family, `354` AC losses, `251` refusals with retained evidence, `111` new nonmalicious refusals), organize failures across seven categories allowing overlap, and include safe illustrative examples.
* **Action Taken:** Verified all transition counts in Section 5.4 (`354` AC losses decomposed into `251 + 5 + 79 + 15 + 4`; `162` AC gains; `111/676` new refusals), structured the 7-category failure taxonomy with explicit overlap caveats (`Table 17`), and summarized findings from a targeted review of 19 illustrative cases across 11 source QA families without exposing exploitable attack payloads.
* **Evidence:** `sections/05_discussion.tex` (Section 5.4, Table 17), `T11R2` & `T11R3` review logs.
* **Manuscript Location:** Section 5.4 (Table 17).
* **Completion Status:** **COMPLETED** (within existing case-level records).
* **Remaining Limitations:** Selected illustrative cases motivate semantic evaluation proxies rather than estimating population prevalence.

---

## Comment 13: Research Reproducibility
* **Original Comment:** Audit checksums, provenance, and dataset licenses (MLQA & ViSQA), prepare a clean Git repository structure, and write an accurate Data and Code Availability statement without internal notes.
* **Action Taken:** Verified SHA-256 checksums across all historical archives and audit manifests, documented free Hugging Face availability and upstream licenses (`MLQA` under `CC BY-SA 3.0`; `ViSQA` under `CC BY 4.0`), transparently disclosed the unrecovered original GPU runner alongside reproducible verification scripts, and updated Section 7 (`sections/07_availability.tex`) and the Git repository package (`vietnamese-rag-ipi-benchmark/`).
* **Evidence:** `sections/03_materials_methods.tex` (Section 3.2.2), `sections/06_conclusion.tex` (Section 6.5), `sections/07_availability.tex`, `SHA256SUMS.txt`.
* **Manuscript Location:** Section 3.2.2, Section 3.6.7, Section 6.5, Data and Code Availability.
* **Completion Status:** **COMPLETED** (for provenance audit, Hugging Face license documentation, and Git repository packaging).
* **Remaining Limitations:** Public repository URL must be activated by pushing the packaged repository to GitHub; original GPU runner remains unrecovered.

---

## Comment 14: Journal Paper Structure & LaTeX Quality
* **Original Comment:** Organize the manuscript into standard journal sections, use clear CEFR A2–B1 academic English, eliminate all internal jargon (`Work4`, `Work5`, `Work8`, `Work11`, `T14`, `T24`, `W4`, `W5`, `K1--K6`), and pass a clean LaTeX/BibTeX compilation audit.
* **Action Taken:** Audited all `.tex` files in `T11_R9_3_Corrected_DRAFT`, removed every remaining internal identifier and personal name from `03_materials_methods.tex`, `04_results.tex`, `07_availability.tex`, and `appendix_revalidation.tex`, added scalable font configuration (`lmodern`), and compiled `main_preview.tex` via `pdflatex` + `bibtex` with zero compilation errors, zero undefined citations/references, and zero overfull boxes.
* **Evidence:** `Journal_T11R9_3_Cleaned_LaTeX.zip`, `Journal_T11R9_3_Cleaned_Preview.pdf`, `main_preview.log`.
* **Manuscript Location:** Entire manuscript (`main_preview.tex`, `sections/*.tex`, `references.bib`).
* **Completion Status:** **COMPLETED** (pending final author names/affiliations and target journal style template upon submission).
* **Remaining Limitations:** Author metadata and target venue class file are intentionally left neutral for anonymous review.
