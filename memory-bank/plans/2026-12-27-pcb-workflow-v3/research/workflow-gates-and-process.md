# Workflow gates and process evidence

Research question: what does primary evidence say about enforcing engineering checklists through gates — why rules without gates fail, checklist compliance, fail-stop / ticket / WIP-limit workflows, independent review, machine-enforced rules vs prose, and calibrating starting thresholds from measured data? Task context: an agent-run PCB design workflow (EasyEDA Pro, ESP32-S31 minimal board) where the 2026-12-27 feedback found that principles without a measurable gate were the systemic failure. Sources below are primary standards, peer-reviewed studies, official government/agency documents, and vendor research where peer-reviewed evidence is absent. Unmarked statements are directly sourced; **`[INFERENCE]`** marks an extrapolation to the PCB agent workflow. URLs are inline and collected again at the end.

## 0. Bottom line

1. **Rule not in gate = no rule is supported by compliance data.** In high-stakes checklists, documented compliance overstates observed compliance by large margins (100% documented vs 3.5% observed; [BMJ Open Quality 2021](https://bmjopenquality.bmj.com/content/10/4/e001593)), completion is often ~half ([systematic review 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11971763)), compliance decays within months without reinforcement ([BMJ Q&S 2010](https://qualitysafety.bmj.com/content/19/4/327.full)), and outcomes improve only when items are actually completed ([Ann Surg 2012](https://pubmed.ncbi.nlm.nih.gov/22123159/)). A checklist's existence is not the active ingredient; execution is.
2. **Gates work only when they are concrete, evidence-based, and cheap enough not to be bypassed.** Heavyweight external approvals harm delivery without lowering failure rates ([DORA 2019](https://dora.dev/capabilities/streamlining-change-approval/)); gates with vague criteria fail ([Cooper 1996](https://www.sciencedirect.com/science/article/pii/S0019850196000624)); gates that are rigid for novel work can hurt learning ([Sethi & Iqbal 2008](https://web.archive.org/web/20220928071423/https://journals.sagepub.com/doi/10.1509/jmkg.72.1.118)). Effective gates are **small, binary, automated where possible, and paired with independent review**.
3. **Machine-enforced checks beat prose at repository scale.** Google caps static-analysis checks at 10% effective false positives or disables them ([CACM 2018](https://cacm.acm.org/magazines/2018/4/226371-lessons-from-building-static-analysis-tools-at-google/fulltext)); coding standards whose rationale is "no use to set rules if they cannot be enforced" show the same logic ([ICSM 2009](https://web-backend.simula.no/sites/default/files/publications/Simula.SE.331.pdf)); a 2026 agent study reports prompt-stated rules had near-zero effect at repo scale while a deterministic CI gate blocked 100% of benchmarked violations ([ACL GroundLM 2026](https://aclanthology.org/2026.groundlm-1.76.pdf)).
4. **Generator and checker must be independent.** Aviation hardware standards require independence for high-assurance verification ([FAA AC 20-152A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-152A.pdf)); NASA IV&V defines technical independence as personnel not involved in development ([NASA IV&V](https://www.nasa.gov/ivv-overview)); independent second readers catch defects missed by first readers (8.89% of screen-detected cancers found by second reader only; [Radiology 2018](https://pubs.rsna.org/doi/full/10.1148/radiol.2018171010)). For LLM self-review the evidence is consistent: self-correction without external feedback degrades performance ([ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/8b4add8b0aa8749d80a34ca5d941c355-Paper-Conference.pdf)).
5. **Thresholds must be calibrated from measured data, not invented.** Distinguish specification limits from control limits ([NIST](https://itl.nist.gov/div898/handbook/toolaids/pff/pmc.pdf)); establish control limits only after ~25 subgroups of 4 (or ~30–100 readings; [NIST](https://itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm), [AIAG-VDA SPC](https://vda-qmc.de/wp-content/uploads/2026/01/AIAG-VDA-SPC-Yellow-Volume.pdf)); at n=25 a nonparametric range only covers 95% of the population with 35.8% confidence, and 90% confidence on the 95th percentile needs n=45 ([NIST](https://itl.nist.gov/div898/handbook/prc/section2/prc264.htm), [National Academies](https://nationalacademies.org/read/13390/chapter/19)). Treat all invented PCB limits as provisional until measured.

---

## 1. Why rules without gates fail

### 1.1 Compliance erodes, and self-reported compliance is not evidence

| Study / source | Finding |
|---|---|
| Anaesthesia safety-policy cohort, 717 records ([BMJ Q&S 2010](https://qualitysafety.bmj.com/content/19/4/327.full)) | Compliance started at best 86% (never 100%), began falling within 6 months, and returned almost to baseline within a year. A trigger of erosion was lack of continued compliance by a senior staff member. "Rules and procedures constitute fragile safety barriers." |
| Surgical safety checklist audit ([BMJ Open Quality 2021](https://bmjopenquality.bmj.com/content/10/4/e001593)) | Observed baseline compliance was **3.5%** while documented compliance was **100%**. After improvement work it reached 63%. The authors state SSC audits based on documentation may be misleading. |
| Global WHO SSC meta-analysis, 13 studies, 17,867 participants ([PMC 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11971763)) | Pooled compliance 73% (95% CI 62–85%); pooled **complete** adherence 51% (95% CI 37–66%). |
| Systematic review of SSC compliance ([PMC 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3963558)) | Initiation often >90%, but completion low: Fourcade found 90.2% use vs 61% completion; Levy found EMR compliance 100% while only 4 of 172 checklists completed >7 of 13 required items. |
| Review of 13 compliance studies ([Int Surg 2016](https://doi.org/10.9738/intsurg-d-15-00105.1)) | Initiation >90% in 8 studies while completion ranged 28.4%–85%; Sparks found 85% completion but only 54% accuracy by direct observation; observed compliance ranged 2%–99%; "tick and flick" attitude. |
| NASA cockpit observation study, 60 flights ([NASA NTRS 2010](https://ntrs.nasa.gov/api/citations/20110011145/downloads/20110011145.pdf)) | 194 checklist deviations (mean 3.2 per flight): flow-check performed as read-do (48), responding without looking (43), item omitted/incorrect/incomplete (42), poor timing (31), from memory (17), not initiated (13). Causes: time pressure, expectation bias ("looking without seeing"), interruptions, sequence deviation. |
| FAA aviation-maintenance report ([FAA 2022](https://www.faa.gov/sites/faa.gov/files/data_research/research/med_humanfacs/oamtechreports/Procedural_Noncompliance_in_Aviation_Maintenance.pdf)) | "Practical drift" / normalization of deviance was among the top three human-error challenges; management often overlooks non-approved procedures when operations run smoothly. |

**Implication for the PCB workflow `[INFERENCE]`:** a checklist item ticked by the generator ("checked decoupling", "checked keepout") is the weakest form of evidence — equivalent to the 100% documented / 3.5% observed gap. Gate evidence must be a machine readback, calculated geometry, or a named independent observation, not a self-asserted checkbox.

### 1.2 The benefit is carried by completion, not by the artifact

- WHO 19-item checklist across 8 hospitals: inpatient complications fell **11.0% → 7.0%** (P<0.001), death **1.5% → 0.8%** (P=0.003) ([Haynes et al., NEJM 2009](https://www.nejm.org/doi/full/10.1056/NEJMsa0810119)).
- Dutch cohort, 2012: adjusted mortality OR 0.85 (95% CI 0.73–0.98); association was concentrated in **full completion** (OR 0.44, 95% CI 0.28–0.70), while partial (OR 1.09) and non-compliance (OR 1.16) showed no benefit ([Ann Surg 2012](https://pubmed.ncbi.nlm.nih.gov/22123159/)).
- SURPASS six-hospital study: complications fell **27.3 → 16.7 per 100 patients**; patients with checklist completion above the median had **7.1 vs 18.8** complications per 100 ([de Vries et al., NEJM 2010](https://www.nejm.org/doi/full/10.1056/NEJMsa0911535)).

### 1.3 A formal process or review layer by itself does not predict performance

- Cooper's benchmarking study of 161 business units: "the mere existence of a formal product development process had absolutely no effect on performance"; the weakest process ingredient was **tough go/kill decisions** (49.0/100), and 88% of projects had a deficient initial screen ([Cooper 1996](https://www.sciencedirect.com/science/article/pii/S0019850196000624)).
- Stage-Gate gates are meant to check quality of execution and deliverables, and failed answers send the project back for rework; gate criteria are "must meet" and "should meet" ([Cooper 2010](https://onlinelibrary.wiley.com/doi/full/10.1002/9781444316568.wiem05014); [Cooper 1996](https://www.sciencedirect.com/science/article/pii/S0019850196000624)). But rigid gate criteria can increase project inflexibility and failure to learn for novel products ([Sethi & Iqbal 2008](https://web.archive.org/web/20220928071423/https://journals.sagepub.com/doi/10.1509/jmkg.72.1.118)), and in a software-industry sample Stage-Gate principles were negatively associated with speed and cost performance ([J Bus Res 2020](https://www.sciencedirect.com/science/article/pii/S0148296318302273)).
- DORA 2019: heavyweight approvals by external reviewers / change approval boards had a **negative impact** on delivery performance; no evidence formal external reviews reduced change fail rates. Change approval was best implemented by **peer review during development + automation** to detect/prevent bad changes early ([DORA](https://dora.dev/capabilities/streamlining-change-approval/)).

**Implication `[INFERENCE]`:** add gates as *checks with fail conditions*, not as approval meetings. A gate that can be satisfied by narrative or by an author's "done" tick is equivalent to the mere-existence-of-process case. The gate's value is the measurement it forces.

---

## 2. Checklist design and hard stops vs warnings

- WHO checklist: 19 items at three junctures ([Haynes 2009](https://www.nejm.org/doi/full/10.1056/NEJMsa0810119)). Aviation guidance: a check-list (flow-then-verify) need only contain **critical items and representative items**; after prototype development, the checklist must be analysed and tested for feasibility and practicality ([Barshi, NASA TM 2016](https://humansystems.arc.nasa.gov/publications/Barshi_Procedure_Checklist_Design_NASA_TM_2016.pdf); [DOT/FAA Designing Flightdeck Procedures 2022](https://rosap.ntl.bts.gov/view/dot/63205/dot_63205_DS1.pdf)). Challenge-response wording must make the required action unambiguous ([UK CAA CAP 708](https://www.caa.co.uk/publication/download/12938)).
- Independent confirmation by a second crew member is standard for critical settings; the FAA requires concurrency for shared settings and independent confirmation of FMS entries ([FAA AC 120-71B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-71B.pdf)).
- **Hard stops beat soft warnings for process outcomes, but create workarounds.** A systematic review of 32 studies found 79% improved health outcomes, 88% improved process outcomes; hard stops were superior to soft stops in 3 of 4 direct comparisons; 11 studies reported unintended consequences (avoidance of hard-stopped workflow, alert frequency, delay to care) ([JAMIA 2018](https://academic.oup.com/jamia/article/25/11/1556/5101436)). One randomized hard-stop study was terminated early after delays to treatment despite very high adherence ([JAMA Intern Med 2010](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/226004)).
- **Too many interruptive warnings train people to ignore them.** AHRQ: clinicians override the vast majority of CPOE warnings, even critical ones ([AHRQ PSNet](https://psnet.ahrq.gov/primer/alert-fatigue)). When DDI alert burden rose 6×, acceptance of the most severe alerts fell from **100% to 8.4%**; disabling the least severe alerts halved burden and raised Tier 1 acceptance ([JGIM 2018](https://link.springer.com/article/10.1007/s11606-018-4415-9)). Role-tailoring and risk tiering are the few tested mitigations ([JAMIA 2019](https://academic.oup.com/jamia/article/26/10/1141/5519579)).

**Implication `[INFERENCE]`:**
- Each gate item = **≤1 line, critical item only, binary observable, object named, method named, fail condition named**. Keep each gate to roughly 5–9 items (aviation/WHO scale) and push detail into the machine check behind it.
- Reserve **hard stops** (fail-stop the ticket chain) for safety/release-critical rules (title-block intrusion, 1-pin nets, keepout intrusion, pour net ≠ GND, DRC errors, diff-pair skew, missing protection). Use **warnings with required acknowledgement** only for lower-risk/layout-quality issues, to avoid warning blindness.
- Provide an explicit, auditable **waiver path** with a named approver ≠ author, rationale, compensating control, and expiry; otherwise hard-stopped work will route around the gate (documented workaround failure mode).

---

## 3. Fail-stop, ticket dependencies and WIP limits

### 3.1 Stop-the-line (Andon) and fail-stop

Toyota's Andon / Jidoka principle: any member can stop the line when they see a quality threat; the alert halts production so a solution can be found; the next stage must never receive poor quality ([Toyota Production System](https://global.toyota/en/company/vision-and-philosophy/production-system); [Toyota UK Andon](https://mag.toyota.co.uk/andon-toyota-production-system); [Toyota UK approach to quality](https://cdn.toyotauk.com/toyotauk/public/documents/our-approach-to-quality.pdf)). The system emphasis is immediate problem containment and countermeasure at the point of detection, not inspection at the end.

`[INFERENCE]` For the PCB workflow this maps directly: on a failed gate, the current ticket stays open, the next ticket does not start, and a root-cause/corrective action is recorded. "DRC clean but geometry lint fails" must remain a stopped line, not a deliverable.

### 3.2 WIP limits / one ticket at a time

- An empirical study of Kanban teams found lower WIP correlated with shorter lead time (consistent with theory), but WIP also correlated with productivity in a direction inconsistent with claims that low WIP raises productivity; the authors concluded that indicating an optimal WIP limit is difficult because changing WIP gave contrasting results across performance variables ([ESEM 2018](https://dl.acm.org/doi/10.1145/3239235.3239238)).
- A structured synthesis of Kanban case evidence reports cycle time reduced from almost 100 days to just over 60 days in a field case, while noting limited rigorous evidence ([Springer 2018](https://link.springer.com/article/10.1186/s40411-018-0057-1)).
- DORA treats limiting WIP and working in small batches as core capabilities; smaller changes are easier to reason about, test, and recover from ([DORA WIP limits](https://dora.dev/capabilities/wip-limits), [DORA small batches](https://dora.dev/capabilities/working-in-small-batches), [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf)).

**Implication `[INFERENCE]`:**
- Set **WIP = 1 per dependent ticket chain** (e.g., S1→S6, T1→T8) and record per-ticket prerequisite evidence. Small tickets + one at a time are what make fail-stop practical; a huge single "do the layout" pass produces large batches and defeats the gate.
- Keep ticket size small enough that a fail is cheap to rework. Calibrate WIP/step granularity from the first measured boards (cycle time per ticket, rework count), rather than assuming 1 is optimal in all cases.
- Do not add a separate "approval board" layer; the gate is the artifact check. If independent human/agent review is needed, make it a single peer check within the ticket, per DORA's peer-review + automation model.

---

## 4. Independent review

### 4.1 Standards and rationale for independence

- FAA AC 20-152A (recognising RTCA DO-254 / EUROCAE ED-80): "For DAL A and B development, validation activities should be performed with independence" ([FAA AC 20-152A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-152A.pdf)); FAA Order 8110.105A requires satisfying verification processes with independence for complex electronic hardware ([FAA Order 8110.105A](https://www.faa.gov/documentLibrary/media/Order/FAA_Order_8110_105A.pdf)).
- NASA IV&V defines independence as technical (not involved in development), managerial (separate organisation), and financial; the different perspective is explicitly to detect subtle errors overlooked by developers ([NASA IV&V Overview](https://www.nasa.gov/ivv-overview); [NASA-STD-8739.8 Rev B](https://standards.nasa.gov/system/files/tmp/NASA-STD-87398%20REV%20B.pdf); [NASA SWE-141](https://swehb.nasa.gov/display/SWEHBVC/SWE-141+-+Software+Independent+Verification+and+Validation)). NASA also reports concrete project benefits from IV&V beyond developer-performed V&V ([NASA LLIS lesson 6656](https://llis.nasa.gov/lesson/6656)).
- Hardware/IC design already has formal review gates: JPL ASIC PDR/chip sign-off review before place-and-route ([JPL ASIC review process](https://parts.jpl.nasa.gov/asic/Sect.1.5.html)); tape-out review forms requiring DRC/LVS results ([TSRI tape-out review](https://www.tsri.org.tw/CommonUtilServlet?file=chipserviced1s1a1englishd1s1a1ex_trform_FC_EN.pdf&type=2.84); [docs-ee tapeout flow](https://docs-ee.readthedocs.io/en/latest/design/tapeout.html)).

### 4.2 Empirical evidence that a second independent reader finds different errors

- Screening mammography: blinded double reading detected **8.89% of cancers (627/7055) by the second reader only**; double-reading programme sensitivity was 83% vs 76% for non-blinded/consensus reading ([Radiology 2018](https://pubs.rsna.org/doi/full/10.1148/radiol.2018171010); [PubMed 2015](https://pubmed.ncbi.nlm.nih.gov/25573788)). A 2026 cohort found double reading sensitivity 78.8% vs 68.9% single reading, specificity 96.5% vs 95.5%, recall 4.2% vs 5.0% ([Breast Journal 2026](https://onlinelibrary.wiley.com/doi/10.1155/tbj/7438115)). Double reading costs about 15% more ([Eur Radiol 2016](http://link.springer.com/10.1007/s00330-015-4175-4)).
- Human self-review evidence is mixed (proofreading self-generation effects are weak/non-significant; [Burgoyne et al. 2022](https://englelab.gatech.edu/articles/2022/Burgoyne%20et%20al.%20(2022)%20Revisiting%20the%20self-generation%20effect%20in%20proofreading.pdf)), so the case for independence rests on formal standards plus the second-reader evidence above rather than on a universal "authors are blind" claim. Self-assessment overconfidence is well documented in professionals ([Springer 2023 review](https://link.springer.com/article/10.1186/s41235-023-00511-z)).

### 4.3 AI-agent review evidence (2024–2026)

- LLMs cannot reliably self-correct reasoning without external feedback; performance sometimes degrades after self-correction ([Huang et al., ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/8b4add8b0aa8749d80a34ca5d941c355-Paper-Conference.pdf)); a critical survey finds self-correction works well mainly where reliable external feedback exists ([TACL 2024](https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00713/125177/When-Can-LLMs-Actually-Correct-Their-Own-Mistakes)); self-verification can worsen reasoning/planning output ([arXiv 2402.08115](https://arxiv.org/html/2402.08115)).
- A 2026 controlled study (900 review sessions, 30 artifacts, 150 planted errors) found: same-model fresh-context review vs same-context self-review differed by only 1.5 pp F1 (28.6% vs 27.1%, n.s.); a top cross-model reviewer was not significantly better than fresh-session same-model review in F1 (32.3% vs 28.6%) but found partly different errors (Jaccard 41.2%); one fresh-session + one cross-model review together matched 56.7% of planted errors vs 42.7% for two fresh same-model reviews; a lightweight cross-model reviewer gave no gain ([Cross-Model Review 2026](https://arxiv.org/html/2610.01471)).
- A 2026 agent review-loop study found same-context self-review scored a draft higher than fresh equal-tier review when criteria leaked the defect signal, but the gap disappeared with defect-agnostic criteria (28 tasks/study, p=0.903) ([IEEE review-loop 2026](https://ieeexplore.ieee.org/document/11840354)).
- LLM reviewers can be miscalibrated in both directions: a 2026 study reports systematic **overcorrection** — rejecting correct implementations — worsened by prompts requiring explanations/corrections ([Automated Software Engineering 2026](https://link.springer.com/article/10.1007/s10515-026-00638-5)).

**Implication `[INFERENCE]`:** the blind review should be **fresh-context, at minimum a separate agent/session, ideally a different model; given only requirements + artifact + evidence; with criteria written before work and containing no leak of "where the bug is"; and with reviewer accuracy measured on seeded defects/decoys.** Use two reviewers (or reviewer + cross-model) for final release gates where the 2026 evidence shows complementary detection. Never let the generator's narrative explain away a failed item; author cannot approve own waiver.

---

## 5. Machine-enforced rules vs prose

- Coding-standard evidence: MISRA's emphasis on automatic checking exists because "it is of little use to set rules if they cannot be properly enforced"; static analyses have raw false-positive rates reported at 30–100% (Kremenek et al.), and many rules lack evidence of fault reduction ([ICSM 2009](https://web-backend.simula.no/sites/default/files/publications/Simula.SE.331.pdf)). Rules must therefore be **both enforced and validated**.
- Google: static-analysis checks run in code review; an issue is an "effective false positive" if developers did not act positively. For review checks, tools may have at most **10% effective false positives**; above that ratio the analyzer is disabled until improved. Warnings presented at review/compile time with a "Please fix" action get fixed; noisy checks create warning blindness ([CACM 2018](https://cacm.acm.org/magazines/2018/4/226371-lessons-from-building-static-analysis-tools-at-google/fulltext)). Google's presubmit tooling runs tests/linters automatically rather than relying on authors ([Software Engineering at Google ch. 9](https://abseil.io/resources/swe-book/html/ch09.html)); designated reviewers are required per directory ([Google Cloud change approach](https://docs.cloud.google.com/docs/cloud-approach-to-change)).
- Custom checks enforced at commit time replaced limited-success regex + manual review for architecture conformance ([TCU 2013](https://dl.acm.org/doi/10.1145/2508075.2508433)); a conformance-checking service field experiment evaluated whether violations were corrected earlier ([2016](https://dl.acm.org/doi/10.1145/2993412.3003391)).
- Agent-scale evidence: 2026 GYROCOMPASS paper (208-case labeled benchmark, 104 violations/104 decoys) — giving architectural rules as prompt text had close to no effect once a task spans a repository (security prompt worth 19 points on self-contained tasks worth 1.6 at repo scale); LLM self-reflection dropped architectural conformance 67% → 50%; a deterministic CI gate blocked 100% of (benchmarked) violations across models; detector reached 88.5% recall at 5.8% false-positive rate vs 57.7% recall / 42.3% FP for a naive pattern baseline; on the 54-case core 100% recall / 0 FP ([ACL GroundLM 2026](https://aclanthology.org/2026.groundlm-1.76.pdf)). Caveat: single 2026 paper, benchmark-specific.
- EDA/PLM practice codifies formal review gates: IPC-2221 says layout generation should include a **formal design review by affected disciplines including fabrication, assembly and testing** ([IPC-2221A](http://www-eng.lbl.gov/~shuman/NEXT/CURRENT_DESIGN/TP/MATERIALS/IPC-2221A(L).pdf)); IPC-2231A is a DFX process framework for design review ([IPC-2231A preview](https://webstore.ansi.org/preview-pages/IPC/preview_IPC-2231A.pdf)); GSFC-STD-8001A requires PCB master-drawing approval before design/procurement for risk classes A/B and a design review of the complete circuit board assembly before assembly ([GSFC-STD-8001A](https://standards.nasa.gov/system/files/tmp/GSFC-STD-8001A_Approved.pdf)); ECSS-Q-ST-70-12C has a design review + manufacturing readiness review for formal authorisation to manufacture ([ECSS-Q-ST-70-12C Rev 1](https://ecss.nl/wp-content/uploads/2024/10/ECSS-Q-ST-70-12C-Rev.1_DIR1%2830October2024%29.pdf)); NASA NPR 7123.1D defines CDR **entrance and success criteria** ([NPR 7123.1D App G](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=AppendixG)); NASA-HDBK-4008 expects independent verification against a checklist + traceability matrix, typically at least two reviews ([NASA-HDBK-4008](https://standards.nasa.gov/system/files/tmp/NASA-HDBK4008%20w%20-Change%202.pdf)).
- ISO 9001 distinguishes **correction** (fix the instance) from **corrective action** (eliminate the cause to prevent recurrence); action cannot be taken without finding the cause, and effectiveness must be reviewed after the action has had time to fail ([ISO/TC 176 APG on nonconformity](https://committee.iso.org/files/live/sites/tc176/files/documents/ISO%209001%20Auditing%20Practices%20Group%20docs/Auditing%20General/APG-ReviewNonconformity2015.pdf)). ISO design-control guidance asks whether reviews occur at planned stages, are systematic, involve affected functions, and record results/actions ([ISO/TC 176 APG Design & Development](https://committee.iso.org/files/live/sites/tc176/files/documents/ISO%209001%20Auditing%20Practices%20Group%20docs/Auditing%20to%20ISO%209001%202015/APG-Design%26Development2015.pdf)).

**Implication `[INFERENCE]` — enforcement ladder for every rule:**
- **E1 — executable hard stop** (DRC/ERC, geometry query/script, netlist assertion, automated gate script). Cannot be overridden by narrative; runs in the gate/CI and blocks completion. Use for every numeric rule that can be computed.
- **E2 — executable warning with recorded acknowledgement** (e.g., readability/vision check, button ergonomics). Acknowledgement requires evidence reference; dismissals are logged.
- **E3 — review item** with explicit evidence artifact and blind reviewer (judgment items: five-zone readability, one-handed access).
- **E4 — prose only**: not permitted for any safety/critical rule; allowed only for style preferences.
- **Repeated mistake escalates to E1.** Each escape gets a root-cause note + a new machine check, and the check is verified for effectiveness over the next N boards before closure (ISO 9001 10.2). Rule 6 in the feedback ("repeat mistake must become a machine check before deleting old reminders") is directly supported by the enforcement evidence; what is missing is the **effectiveness check** and the **false-positive budget**.

---

## 6. Calibrating starting values from measured data

All thresholds in the 2026-12-27 feedback ("3 mm", "5–10 mm", "≤30 mm", "0.5/0.3 mm", "≤0.25 mm") are explicitly labelled starting values. The following calibration framework turns them into measured, versioned numbers.

### 6.1 Specification limits vs control limits

- **Specification limits** come from the drawing/customer/datasheet; **control limits** come from the process's own measured variation. Control limits show what the process does when nothing changes; spec limits show what the part must meet. First establish stability, then capability; an in-control process that is out of spec is incapable — change the design/process, do not move the limits ([NIST/SEMATECH e-Handbook §6](https://itl.nist.gov/div898/handbook/toolaids/pff/pmc.pdf); [NIST process capability §6.3.2](https://itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm)).
- Electronics has a dedicated SPC standard: IPC-9191 (harmonized with ISO 11462-1) defines an SPC system including definition of process targets/limits, **measurement-system evaluation (Gage R&R)**, data recording, and corrective action; it deliberately does not prescribe Cpk targets ([IPC-9191 preview](https://en-standard.eu/publicdoc/ipc_previews/IPC-9191.pdf); [IPC-9191 summary](https://pcbsync.com/ipc-9191)).
- Measurement capability first: if the measurement method (e.g., geometry query API, Gerber parse, pad-to-pin calculation) is wrong, no threshold is meaningful; validate it against known-good/known-bad fixtures, analogous to tool assessment in DO-254 and the decoy benchmark in the 2026 agent gate study.

### 6.2 How much data before trusting a limit

- **Shewhart control chart:** rule of thumb is at least **25 samples of size 4** in statistical control before concluding a state of control ([NIST §6.3.2](https://itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm)); for check-standard measurements at least **100** historical values to establish an accepted value; k=2 yields ~5% false alarms, k=3 ~1% ([NIST](https://itl.nist.gov/div898/handbook/mpc/section2/mpc221.htm)). Standard 3σ limits correspond to α≈0.0027 (~0.27% false alarms per point for a stable normal process) ([NIST e-Handbook](https://itl.nist.gov/div898/handbook/toolaids/pff/pmc.pdf)).
- **Tolerance intervals / small-sample reality:** with N=25, the interval from the sample min/max covers 90% of the population with only **0.729** confidence and 95% coverage with only **0.358** confidence ([NIST §7.2.6.4](https://itl.nist.gov/div898/handbook/prc/section2/prc264.htm)). A distribution-free 90%-confidence upper bound for the 95th percentile needs **n=45** ([National Academies, App. H](https://nationalacademies.org/read/13390/chapter/19)). Normal-theory tolerance intervals trade distribution assumptions for smaller n ([NIST §7.2.6.3](https://itl.nist.gov/div898/handbook/prc/section2/prc263.htm)).
- **Automotive/manufacturing calibration model — AIAG PPAP Element 11:** initial process study from a significant production run uses **≥25 subgroups / ≥100 readings** (often 25 subgroups of 5, n=125), and reports **Ppk**, not Cpk, because long-term stability is not yet proven: Ppk ≥ **1.67** acceptable, 1.33–1.67 conditional with customer agreement, <1.33 not acceptable; ongoing stable production uses **Cpk ≥ 1.33** ([PPAP capability summary](https://qmbench.com/guides/ppap-capability-requirements); [AIAG-VDA SPC Yellow Volume](https://vda-qmc.de/wp-content/uploads/2026/01/AIAG-VDA-SPC-Yellow-Volume.pdf) — n=125, k=25 subgroups of 5; small samples should adjust targets for confidence). As a public-standard analogy, this is the closest thing to a "provisional study → released monitoring" lifecycle.
- **False-positive budget:** Google disables review checks above 10% effective false positives ([CACM 2018](https://cacm.acm.org/magazines/2018/4/226371-lessons-from-building-static-analysis-tools-at-google/fulltext)); clinical alerts show high override rates once burdens rise ([JGIM 2018](https://link.springer.com/article/10.1007/s11606-018-4415-9)).

### 6.3 Proposed calibration protocol for this PCB workflow `[INFERENCE]`

**Threshold classes** — every rule table entry carries one:
- **H (hard constraint, sourced):** datasheet/fab/standard minimum or dimension (e.g., S31 antenna keepout, JLC minimum width/clearance, strapping pin states). Source + page/section required. Never relaxed to fit a design.
- **P (provisional design choice):** invented starting values (cap distance 3 mm, stitch spacing 5–10 mm, button spacing 30 mm, skew 0.25 mm, trunk 0.5/0.3 mm). Tagged `provisional`, with owner, measurement method, and review trigger.
- **M (measured/calibrated):** set or confirmed from the project's own measurement ledger after sufficient n. Changes are versioned with date and evidence.

**Step-by-step:**
1. **Gate A declares** the table: `rule_id, statement, method (API/script/DRC/vision), threshold, class (H/P/M), source/ rationale, evidence artifact, fail action, enforcement level (E1–E3), gate/ticket`. No method = no rule. No threshold = no rule.
2. **Measure before enforcing ** and record raw values, not just pass/fail**. Each gate's evidence JSON/CSV stores each measured quantity (e.g., every cap pad-to-target-pin distance, every stitching-via nearest-neighbor distance, every net minimum width, every diff-pair segment skew). Build the ledger from the first board.
3. **Pilot phase (first 1–3 boards):** P thresholds are treated as *targets to test*, not validated process limits. Record observed median and spread; never relax an H constraint based on a failed P or H check. If a P threshold is routinely exceeded by sound designs, raise a threshold-change ticket with evidence; if it is routinely met with huge margin, consider tightening.
4. **Minimum n before statistical claims:** with fewer than ~10 independent observations, report values descriptively only — do not claim a distribution. For within-board placement distances there are many pad-level observations, but the independent design unit is the **board**; distinguish "design-rule reality across placements" from "process capability across boards/builds". Use ~25–30 observations (boards or boards×sites as appropriate) before computing control limits; 100+ before capability claims. Cite the actual n next to every threshold decision.
5. **Establish limits only after stability:** plot metric vs board/time; check for trends/outliers; compute center line and 3σ control limits (or median/MAD for non-normal/skewed data); then compare to the spec/target. If out-of-spec, change the design/process rather than the limit ([NIST e-Handbook](https://itl.nist.gov/div898/handbook/toolaids/pff/pmc.pdf)).
6. **Track each check's effective false-positive rate:** every E1/E2 check logs how often its findings are fixed vs dismissed/waived. If dismissals exceed 10% over a window, refine or disable the check (Google's rule) rather than letting it train silent ignoring. Override/waiver reasons are logged and reviewed.
7. **Calibrate the checks and reviewers themselves:** before trusting a geometry query, feed it a fixture with a planted violation (e.g., copper in keepout, stub on a one-pin net) and verify recall; for blind review, run seeded-defect artifacts and measure catch rate and false rejections (2026 studies used planted defects and decoys). For E1 evidence on the first boards, run both machine check and independent manual check and compare — that measures the checker's escape rate.
8. **Re-calibrate on change:** new fab/finish, stackup/impedance recipe, module, or EDA version resets the process baseline; treat affected M limits as P until re-measured. H constraints are re-read from the current datasheet, not carried over from memory.
9. **Corrective action loop:** every escape (a defect found after its gate) gets a cause note, a new or strengthened E1 check where computable, and an **effectiveness check** over a defined next-N period before closing (ISO 9001 10.2), not same-day closure.

**Minimum evidence file per board `[INFERENCE]`:** `gate_results.json` with rule_id, measured_values[], n, method, threshold, class, verdict, evidence_path (Gerber/layer, readback, screenshot), reviewer id/model/session, waiver (if any). This is what makes the *next* board's Gate A calibrated rather than re-guessed.

---

## 7. Mapping to the proposed Gates A–D and tickets S1–S6 / T1–T8 `[INFERENCE]`

1. **Gate A (before start):** adopt the rule-table schema above. Requirements: (a) every principle has a row; (b) every row has a verified method — for API names not yet checked, mark blocked and test the query on a scratch design before writing the rule; (c) H vs P class explicit; (d) enforcement level explicit; (e) no E4 rows for critical rules; (f) the blind-reviewer protocol and waiver policy are defined.
2. **Ticket chain:** WIP=1 per stage; each ticket's Done = evidence entry for its rules; fail = stop, no next ticket, root-cause note; no unrecorded layout edits between T8 and delivery. Prerequisite evidence (Gate B before PCB, Gate C before routing) is checked by existence of artifacts, not narrative.
3. **Gate B / C / D:** keep each gate's checklist to critical items with binary observable checks. Move every computable item into the lint script (E1): 1-pin nets, expected-net diff, strapping netlist readback, title-block intrusion, label overlap count, keepout intrusion, pour net, stitching count/max spacing, min width, diff-pair skew, via counts, 90° corners, airwire count. Manual/vision items (five-zone readability in 10 s, one-handed button access) are E3 blind review against a defined criterion, with the reviewer seeing only requirements + artifacts.
4. **DRC + lint = gate, DRC alone ≠ gate.** Reports show DRC plus geometry lint, with itemized counts and raw values; missing data = fail (T8).
5. **Blind review:** fresh agent/session (different model if available), no generator rationale, criteria written before work; for release gate, two reviews or fresh + cross-model, because the 2026 evidence shows complementary error sets. Reviewer identity/model logged; seeded-defect calibration before relying on it.
6. **Fail-stop & waiver:** hard stop for E1 fails; waiver requires author ≠ approver, reason, compensating control, expiry; a rejected gate returns to the failing ticket and re-runs T8.
7. **Calibration ledger:** carry measured values across boards (subject to the user's data boundary) so thresholds transition P→M with recorded n; keep a per-check FP/dismissal log; publish threshold changes in the workflow doc as user-visible rules only after evidence.
8. **Remove stale prose as primary control:** once a rule is E1, keep at most a one-line reference to the check; do not keep a competing narrative rule that can be satisfied by assertion. Keep prose only for rationale and for E2/E3 judgment items.

---

## 8. Limitations and cautions

- Most checklist evidence is from healthcare and aviation, not PCB design; transfer is `[INFERENCE]` even where mechanisms (observation vs documentation, decay, completion-dependent benefit) are strong.
- AI-agent review/gate papers (2026) are recent and in some cases preprints/small-sample benchmarks; treat specific percentages as directionally useful, not universal constants. One 2026 study found fresh-context self-review and cross-model review not significantly different in F1 alone; the gain was in combining partly independent reviewers, and reviewer capability mattered.
- DORA is survey-based software research, not hardware; its strongest specific finding for gates is the negative association of heavyweight external approvals and the positive recommendation of peer review + automation.
- Some standards details (AIAG PPAP 4th ed., ISO 7870-2) are cited through published summaries because the standards are paywalled; ISO 9001 APG documents and NIST handbook are primary/free.
- Stage-Gate evidence is mixed: positive in some NPD contexts, negative for speed/cost in software, and rigid gates can hurt novel products. This supports small, criterion-based, risk-tiered gates rather than eliminating gates.
- `[INFERENCE]` A one-ticket-at-a-time policy can lengthen cycle time if tickets are oversized or blocked; size tickets for low rework cost and measure cycle time/blocker frequency before enforcing WIP=1 everywhere.
- Starting thresholds in the feedback are not validated; the note's calibration protocol is a proposed process, not a measured result.

---

## References (all URLs cited above)

### Checklists, compliance, process
- Haynes et al., NEJM 2009 — https://www.nejm.org/doi/full/10.1056/NEJMsa0810119
- de Vries et al., NEJM 2010 (SURPASS) — https://www.nejm.org/doi/full/10.1056/NEJMsa0911535
- Ann Surg 2012 cohort — https://pubmed.ncbi.nlm.nih.gov/22123159/
- BMJ Quality & Safety 2010, natural lifespan of a safety policy — https://qualitysafety.bmj.com/content/19/4/327.full
- BMJ Open Quality 2021, audits may be misleading — https://bmjopenquality.bmj.com/content/10/4/e001593
- WHO SSC systematic review/meta-analysis 2025 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11971763
- Surgical checklists systematic review (PMC3963558) — https://pmc.ncbi.nlm.nih.gov/articles/PMC3963558
- Int Surg 2016 compliance review — https://doi.org/10.9738/intsurg-d-15-00105.1
- NASA NTRS 2010, Checklists and Monitoring in the Cockpit — https://ntrs.nasa.gov/api/citations/20110011145/downloads/20110011145.pdf
- FAA 2022, Procedural Noncompliance in Aviation Maintenance — https://www.faa.gov/sites/faa.gov/files/data_research/research/med_humanfacs/oamtechreports/Procedural_Noncompliance_in_Aviation_Maintenance.pdf
- NASA TM 2016, Procedure/Checklist Design (Barshi) — https://humansystems.arc.nasa.gov/publications/Barshi_Procedure_Checklist_Design_NASA_TM_2016.pdf
- DOT/FAA 2022, Designing Flightdeck Procedures — https://rosap.ntl.bts.gov/view/dot/63205/dot_63205_DS1.pdf
- UK CAA CAP 708 — https://www.caa.co.uk/publication/download/12938
- FAA AC 120-71B — https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-71B.pdf

### Stage-gate, process and gates
- Cooper 1996, Overhauling the new product process — https://www.sciencedirect.com/science/article/pii/S0019850196000624
- Cooper 2010, Stage-Gate idea to launch — https://onlinelibrary.wiley.com/doi/full/10.1002/9781444316568.wiem05014
- Sethi & Iqbal 2008 — https://web.archive.org/web/20220928071423/https://journals.sagepub.com/doi/10.1509/jmkg.72.1.118
- J Bus Res 2020, Agile/Stage-Gate in software — https://www.sciencedirect.com/science/article/pii/S0148296318302273
- DORA 2019 report — https://dora.dev/research/2019/dora-report
- DORA streamlining change approval — https://dora.dev/capabilities/streamlining-change-approval/
- DORA WIP limits — https://dora.dev/capabilities/wip-limits
- DORA working in small batches — https://dora.dev/capabilities/working-in-small-batches
- DORA 2024 report — https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf
- Toyota Production System — https://global.toyota/en/company/vision-and-philosophy/production-system
- Toyota UK Andon — https://mag.toyota.co.uk/andon-toyota-production-system
- Toyota UK approach to quality — https://cdn.toyotauk.com/toyotauk/public/documents/our-approach-to-quality.pdf
- ESEM 2018, empirical study of WIP in Kanban teams — https://dl.acm.org/doi/10.1145/3239235.3239238
- Kanban structured synthesis 2018 — https://link.springer.com/article/10.1186/s40411-018-0057-1
- ISO/TC 176 APG, nonconformity/corrective action — https://committee.iso.org/files/live/sites/tc176/files/documents/ISO%209001%20Auditing%20Practices%20Group%20docs/Auditing%20General/APG-ReviewNonconformity2015.pdf
- ISO/TC 176 APG, design and development — https://committee.iso.org/files/live/sites/tc176/files/documents/ISO%209001%20Auditing%20Practices%20Group%20docs/Auditing%20to%20ISO%209001%202015/APG-Design%26Development2015.pdf

### Independent review
- FAA AC 20-152A — https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-152A.pdf
- FAA Order 8110.105A — https://www.faa.gov/documentLibrary/media/Order/FAA_Order_8110_105A.pdf
- NASA IV&V overview — https://www.nasa.gov/ivv-overview
- NASA-STD-8739.8 Rev B — https://standards.nasa.gov/system/files/tmp/NASA-STD-87398%20REV%20B.pdf
- NASA SWE-141 — https://swehb.nasa.gov/display/SWEHBVC/SWE-141+-+Software+Independent+Verification+and+Validation
- NASA LLIS lesson 6656 — https://llis.nasa.gov/lesson/6656
- NASA IV&V cost case study — https://ntrs.nasa.gov/api/citations/19980027712/downloads/19980027712.pdf
- Radiology 2018 CO-OPS double reading — https://pubs.rsna.org/doi/full/10.1148/radiol.2018171010
- Breast Journal 2026 double reading — https://onlinelibrary.wiley.com/doi/10.1155/tbj/7438115
- PubMed 2015 blinded double reading — https://pubmed.ncbi.nlm.nih.gov/25573788
- Eur Radiol 2016 cost-consequence — http://link.springer.com/10.1007/s00330-015-4175-4
- Burgoyne et al. 2022 proofreading — https://englelab.gatech.edu/articles/2022/Burgoyne%20et%20al.%20(2022)%20Revisiting%20the%20self-generation%20effect%20in%20proofreading.pdf
- Springer 2023 self-assessment review — https://link.springer.com/article/10.1186/s41235-023-00511-z
- JPL ASIC review process — https://parts.jpl.nasa.gov/asic/Sect.1.5.html
- docs-ee tapeout flow — https://docs-ee.readthedocs.io/en/latest/design/tapeout.html
- TSRI tape-out review form — https://www.tsri.org.tw/CommonUtilServlet?file=chipserviced1s1a1englishd1s1a1ex_trform_FC_EN.pdf&type=2.84

### AI agent review
- Huang et al., ICLR 2024 — https://proceedings.iclr.cc/paper_files/paper/2024/file/8b4add8b0aa8749d80a34ca5d941c355-Paper-Conference.pdf
- TACL 2024 self-correction survey — https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00713/125177/When-Can-LLMs-Actually-Correct-Their-Own-Mistakes
- Self-verification limitations (arXiv 2402.08115) — https://arxiv.org/html/2402.08115
- Cross-model review (arXiv 2610.01471) — https://arxiv.org/html/2610.01471
- IEEE review-loop 2026 — https://ieeexplore.ieee.org/document/11840354
- GYROCOMPASS, ACL GroundLM 2026 — https://aclanthology.org/2026.groundlm-1.76.pdf
- LLM code reviewers overcorrection, ASE 2026 — https://link.springer.com/article/10.1007/s10515-026-00638-5

### Machine enforcement, EDA/PLM, hard stops
- Google CACM 2018 static analysis — https://cacm.acm.org/magazines/2018/4/226371-lessons-from-building-static-analysis-tools-at-google/fulltext
- ICSM 2009 coding standards value — https://web-backend.simula.no/sites/default/files/publications/Simula.SE.331.pdf
- TCU 2013 commit-time checks — https://dl.acm.org/doi/10.1145/2508075.2508433
- Architectural conformance checking 2016 — https://dl.acm.org/doi/10.1145/2993412.3003391
- Software Engineering at Google ch. 9 — https://abseil.io/resources/swe-book/html/ch09.html
- Google Cloud change approach — https://docs.cloud.google.com/docs/cloud-approach-to-change
- IPC-2221A — http://www-eng.lbl.gov/~shuman/NEXT/CURRENT_DESIGN/TP/MATERIALS/IPC-2221A(L).pdf
- IPC-2231A preview — https://webstore.ansi.org/preview-pages/IPC/preview_IPC-2231A.pdf
- GSFC-STD-8001A — https://standards.nasa.gov/system/files/tmp/GSFC-STD-8001A_Approved.pdf
- ECSS-Q-ST-70-12C Rev 1 — https://ecss.nl/wp-content/uploads/2024/10/ECSS-Q-ST-70-12C-Rev.1_DIR1%2830October2024%29.pdf
- NASA NPR 7123.1D App G — https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=AppendixG
- NASA-HDBK-4008 — https://standards.nasa.gov/system/files/tmp/NASA-HDBK4008%20w%20-Change%202.pdf
- JAMIA 2018 hard-stop systematic review — https://academic.oup.com/jamia/article/25/11/1556/5101436
- JAMA Intern Med 2010 hard stop unintended effects — https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/226004
- AHRQ PSNet alert fatigue — https://psnet.ahrq.gov/primer/alert-fatigue
- JGIM 2018 DDI alert burden — https://link.springer.com/article/10.1007/s11606-018-4415-9
- JAMIA 2019 alert design review — https://academic.oup.com/jamia/article/26/10/1141/5519579

### Calibration / statistics / SPC
- NIST/SEMATECH e-Handbook (PMC) — https://itl.nist.gov/div898/handbook/toolaids/pff/pmc.pdf
- NIST Shewhart variables control charts — https://itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm
- NIST check-standard control chart — https://itl.nist.gov/div898/handbook/mpc/section2/mpc221.htm
- NIST tolerance intervals (min/max) — https://itl.nist.gov/div898/handbook/prc/section2/prc264.htm
- NIST tolerance intervals (normal) — https://itl.nist.gov/div898/handbook/prc/section2/prc263.htm
- National Academies, statistical tolerance bounds — https://nationalacademies.org/read/13390/chapter/19
- IPC-9191 preview — https://en-standard.eu/publicdoc/ipc_previews/IPC-9191.pdf
- IPC-9191 summary — https://pcbsync.com/ipc-9191
- AIAG-VDA SPC Yellow Volume — https://vda-qmc.de/wp-content/uploads/2026/01/AIAG-VDA-SPC-Yellow-Volume.pdf
- PPAP capability summary — https://qmbench.com/guides/ppap-capability-requirements
- PSP review-rate study — https://sites.pitt.edu/~ckemerer/PSP_Data.pdf
