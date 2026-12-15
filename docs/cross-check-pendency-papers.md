# Cross-check: two IP Australia papers on patent pendency, against the evidence atlas

**Date:** 15 December 2026 ([ADR 0059](adr/0059-cross-check-of-the-pendency-papers.md)). **Whose request:** the
owner's ("cross analyse the claims/assertions made in these documents with those made in the evidence atlas ... test
the strength of the new data and analysis against the data and analysis already within the repo"). **What was
checked:** the two Markdown copies in `scratch-folder/`, against the atlas's 231 observations and, where the lenses
can measure the same quantity, against the register data, recomputed by `analysis/audit/pendency_papers.py` (outputs
in `analysis/audit/output/pendency/`). **Status:** a record of evidence, nothing adopted; the papers' findings and
these checks are all observational.

---

## 1. In brief

**The papers' building blocks hold on open data; their central finding about lapses does not survive a like-for-like
comparison.**

- **What holds.** The papers' three-way split of the time to acceptance can be rebuilt from IP RAPID's events for
  181,012 granted first filings of 2004 to 2016, and its parts add up for 99.87% of them. The office's time in active
  examination ("scrutiny") is a median 15 days and a mean 22, as the papers say ("on the order of three weeks"). The
  grant rate of 2004 to 2016 filings runs 54.33% to 68.46% a year, as the CII paper says ("54-68%"). The
  pharmaceutical cohort files more widely and is fast-tracked less than the device cohort, and most of both are
  directed to request examination, as the pharmaceuticals paper says. Longer pendency goes with more divisionals in
  both sectors, as it says.
- **What does not.** Both papers find that a patent whose applicant took longer is more likely to lapse, about twice
  as much for computer-implemented inventions (CIIs). On open data this is reproduced when time is counted **from
  grant**, the pharmaceuticals paper's stated clock: a hazard ratio of 1.038 a year of applicant-side delay (1.019 to
  1.057), 1.106 in the computer fields (1.024 to 1.194). But when patents are compared **at the same age**, as the
  atlas compares them (renewal fees and the remaining term both depend on age), it reverses: 0.939 (0.922 to 0.955),
  and in the computer fields 0.954 (0.884 to 1.029), not detected. The headline rests on the clock.
- **Why it matters for the atlas.** This plausibly explains the one standing disagreement between the atlas and IP
  Australia's research: M40 found that asking for examination early goes with patents ending sooner, against the
  commissioned study by the same authors (OQ28). On this sample, M40's contrast is 1.133 at the same age (1.078 to
  1.191) and 0.956 from grant (0.908 to 1.007): the direction follows the clock.
- **Three of the papers' figures do not reproduce, and one interpretation is weaker than stated.** "About 20%" of the
  CII sample still in force at the end (the register: 48.97% at the end of 2022, the pharmaceuticals paper's censoring
  date; 28.17% even in October 2026); the device cohort's size (the paper's rule gives 37,824 granted, the paper's
  models about 21,453); and the device cohort is not only devices (149 of the 469 patents in these years with an
  extension of term, a right only for pharmaceutical substances, fall in it). Divisional "lag" tracks pendency nearly
  one year for one because 64.52% of divisionals are filed in the three months after the parent's acceptance is
  advertised, the last window the law allows; the paper reads the same association as applicants "stretching out
  their evergreening window".
- **Most of the papers' findings are outside the atlas's reach** (commercialisation through virtual patent marks and
  the FDA's Orange Book, citation types, firm size from US inventor records, CII classification): 15 of the 36 claims
  below are not testable here. Where the two overlap, the papers add measures the corpus lacks, and the corpus adds a
  check on the clock that the papers do not report.

**Recommendation:** treat the papers' lapse findings as unsettled until the authors report them at the same patent
age; take their descriptive figures as sound; and ask IP Australia for the tables, which the copies lack (section 8).

---

## 2. The papers, and how they were checked

| | ERP 23: *Patent pendency in computer-implemented inventions* | ERP 19: *Patent pendency in pharmaceuticals and medical devices* |
|---|---|---|
| Authors | Higham (Motu) and de Rassenfosse (EPFL) | The same on the title page; the suggested reference adds Richardson |
| Data | Australian patents 2004 to 2016 (the abstract says granted, footnote 9 says filed); PATSTAT, PatCit (US in-text citations to 2020), IPRoduct (virtual patent marks), USPTO firm and inventor identifiers; IP Australia's CII classifier (not public) | First Australian filings 2004 to 2016, censored at the end of 2022; IPGOD 2022, PATSTAT, IPRoduct (devices), the FDA's Orange Book (medicines), a text classifier trained on the TGA's register (device risk) |
| Design | Cox models of lapse; logistic models of commercialisation and citations; time to first citation (log-normal); interactions with firm size, origin, continuations, physical integration, complexity, cycle speed | The same outcome models by sector, plus divisional count (Poisson) and lag (OLS); a device risk split |
| Strength the authors give | "should not be interpreted as being causal" | Associations ("associated with", "consistent with") |
| What the copies lack | Every regression table and figure value (only the significance stars survive); parts of the executive summary and data section | Every table; parts of the introduction, summary statistics and results |

**How.** (1) Every claim with a number or a direction was listed: 19 from ERP 23, 17 from ERP 19. (2) Each was
matched to the atlas's observations by topic (examination, lapses and years in force, origin, divisionals,
extensions of term, citations, fields). (3) Where the lenses hold the same quantity, it was recomputed on the papers'
definitions as far as the text states them, by `analysis/audit/pendency_papers.py`:

- **The split.** For each granted standard patent filed in Australia in 2004 to 2016, divisionals left out (the papers
  keep each family's first Australian filing; a divisional is never the first): *applicant-side* is filing to the
  request for examination plus each examination report to the applicant's response; *backlog* is the request to the
  first report; *scrutiny* is each response to the office's next report or to acceptance. IP RAPID records all these
  events (`exam_first_report`, `exam_further_report`, `exam_response_to_examination_report` and their expedited forms).
- **Sectors** as ERP 19 defines them: pharmaceuticals any A61P class, medical devices any A61 class and none in A61P or
  A61D, from IP RAPID's classification marks (IPC; it holds CPC marks for only 4 of these granted patents, and A61P
  means the same in both). **CIIs** have no public flag: WIPO's fields 6 (computer technology) and 7 (IT methods for
  management) stand in, a rough proxy for IP Australia's classifier.
- **Lapses.** Renewal is a yearly decision, so the hazard of a granted patent being let go is modelled at each
  renewal anniversary after its grant (a yearly proportional hazards model, which gives hazard ratios as a Cox model
  does), with the filing year, field, filer, route, expedited examination, number of reports, family reach and M40's
  unprompted request held, and errors clustered by the filer. The baseline is counted two ways: by **years from
  grant** (ERP 19: "the survival time from grant until the applicant's failure to pay renewal fees"; ERP 23 does not
  say) and by **the patent's age**, each patent at risk only after its grant (the atlas's clock, ADR 0041).

**Verdicts**, on the audit's scale (`docs/audit-ip-australia.md`, section 2):

| Verdict | Meaning here |
|---|---|
| **Corroborated** | The lenses reproduce the paper's figure, rebuilt on its definitions, within the audit's tolerance |
| **Consistent** | The atlas or the lenses point the same way on a related measure |
| **Qualified** | It agrees in part, but the open data show a caveat the paper does not state |
| **Disputed** | The lenses cannot reproduce a figure for what reads as the same quantity |
| **Contradicted** | The same quantity disagrees beyond tolerance with no difference of definition to explain it (none found) |
| **Not testable** | Nothing in the atlas or the lenses measures it |

**One word means different things.** The papers' "lapse" is a *granted* patent let go for unpaid renewal fees, which
the atlas and IP RAPID call **ceased**; the atlas's "lapse" is an *application* that ended before grant (U9; the
glossary). Every "lapse" below is the papers' sense.

---

## 3. What the open data confirm

### 3.1 The split of pendency, and its sizes

Granted first filings of 2004 to 2016 with every part known (`decomposition.csv`), in days:

| Group | Patents | Applicant-side, median (middle half) | Backlog | Scrutiny | Total, filing to acceptance |
|---|---|---|---|---|---|
| All | 181,012 | 746 (364 to 1,046) | 316 (200 to 434) | 15 (5 to 29); mean 22.3 | 1,078 (734 to 1,413) |
| Computer fields | 10,052 | 631 (283 to 1,029) | 328 | 18; mean 23.3 | 1,039 |
| Pharmaceuticals (A61P) | 18,591 | 915 (602 to 1,116) | 301 | 14; mean 21.1 | 1,219 |
| Medical devices | 37,148 | 887 (559 to 1,133) | 291 | 16; mean 24.1 | 1,187 |

- The parts add up to the total within 7 days for 99.87% of patents, and 74.38% had a single examination report.
- **Scrutiny is short, as both papers say:** a median of 15 days, three in four under 30. **Corroborated.** It follows
  that a ratio "per year of scrutiny", as ERP 23's figures give ("effect size is that per year of delay"), describes a
  change about 16 times the average; ERP 19 converts its scrutiny estimates to weeks, which reads more safely.
- **The applicant controls most of the wait:** 746 of 1,078 days at the median. The filing-to-request step (516 days)
  is the one U33 tracks by cohort (652 days for FY2005, 309 for FY2015, 44 for FY2013, when applicants asked early to
  stay under the law before Raising the Bar). **Consistent** with U11, U12 and U33.
- **Directions are the norm, not the exception:** 62.61% of examined first filings were directed to request
  examination (70.18% in pharmaceuticals, 69.93% in devices). ERP 23 treats a direction as "exogenous variation in
  the timing of examination initiation"; it is the usual path. ERP 19's "frequent directions" is **consistent**.

### 3.2 The papers' descriptive figures

| Claim | Paper | The register (`descriptives.csv`, `cohorts.csv`) | Verdict |
|---|---|---|---|
| The grant rate for patents filed 2004 to 2016 "hovered between 54-68%" | ERP 23, footnote 9 | 54.33% to 68.46% a year (all standard applications); 54.29% to 69.13% (first filings) | **Corroborated** |
| Scrutiny "on the order of three weeks" | ERP 23 §3.3.1; ERP 19 §4.2 | Median 15 days, mean 22.3 | **Corroborated** |
| Pharmaceutical patents have broader geographic scope | ERP 19 §4.1 | A median of 10 offices, against 6 for devices (B4: organic fine chemistry 11) | **Consistent** |
| They are less likely to be expedited | ERP 19 §4.1 | 1.93% of examined, against 2.71% for devices | **Consistent** |
| They are "much more likely to be university-assigned" | ERP 19 §4.1 | 7.71% have a founding applicant named as a university, against 6.12% for devices | **Qualified**: the same direction, a gap of 1.6 points on a name match (PATSTAT's sector flag may find more) |
| Extensions of term are "very rare" | ERP 19 §3.1 | 0.25% of granted first filings (469); 1.47% of pharmaceutical ones; U37: 1,450 in all years (0.24%) | **Consistent** |
| About 90% of Australian patents have a US equivalent | ERP 23 §4.2 | 76.11% of granted first filings have a family member granted in the US: a floor for "filed" | **Not testable** (a floor only) |

### 3.3 Divisionals rise with pendency

ERP 19 models the number of divisionals on the three parts. With direct children only (`divisionals.csv`; the paper
counts every later Australian filing in the family), the open data agree in direction for every part in both sectors,
with somewhat smaller sizes. Incidence rate ratios per year:

| | Applicant-side | Backlog | Scrutiny |
|---|---|---|---|
| Devices, ERP 19 | 1.324 | 1.574 | 2.269 |
| Devices, the register | 1.188 (1.160 to 1.217) | 1.413 (1.319 to 1.513) | 1.425 (1.169 to 1.738) |
| Pharmaceuticals, ERP 19 | 1.200 | 1.373 | about 0.6% a week |
| Pharmaceuticals, the register | 1.157 (1.111 to 1.205) | 1.153 (1.037 to 1.283) | 1.565 (1.185 to 2.065) |

**Consistent.** It also fills the lead B15 and M26 left open ("a divisional keeps claims pending longer ... needs the
dates of each divisional's parent and its examination"): the dates are in IP RAPID, and section 4.3 uses them.

### 3.4 Domestic patents and lapses

ERP 23: "domestic patents typically have a lower lapse risk". M3: Australian organisations' patents are less likely
to end in a given year than overseas organisations' at the same reach, field, route and cohort (0.773 and 0.701, both
halves), and B8: 75.6% against 66.5% in force at ten years among those filed in five or more offices. **Consistent**
for organisations; Australian individuals' patents end sooner (B8: 60.3% in force at ten years), which a pooled
"domestic" would mix in. ERP 23 also finds domestic patents less often built on by their own applicants; the atlas
finds them less cited by anyone (M4: about 27% to 30% fewer citing families at the same reach, field, route and year).
**Consistent** on the wider measure.

---

## 4. Where the open data qualify or dispute the papers

### 4.1 The lapse finding depends on when the clock starts

ERP 23's lead result: "Applicant-side delay is consistently associated with higher patent lapse risk, with effects
substantially stronger for CIIs" (about twice as strong). ERP 19 reports lapse results "in several cases" pointing the
same way. Hazard ratios per year of each part, with the controls in section 2 (`hazards.csv`; above 1: more likely to
be let go at an anniversary):

| Group | Part | From grant (ERP 19's clock) | At the same age (the atlas's clock) |
|---|---|---|---|
| All (181,007 patents, 117,080 let go) | Applicant-side | **1.038** (1.019 to 1.057) | **0.939** (0.922 to 0.955) |
| | Backlog | 0.971 (0.943 to 0.999) | 0.880 (0.856 to 0.905) |
| | Scrutiny | 0.956 (0.875 to 1.044) | 0.900 (0.823 to 0.984) |
| Computer fields (10,052) | Applicant-side | **1.106** (1.024 to 1.194) | 0.954 (0.884 to 1.029) |
| Other fields (170,955) | Applicant-side | **1.034** (1.017 to 1.052) | 0.938 (0.921 to 0.954) |
| Pharmaceuticals (18,590) | Applicant-side | 1.014 (0.978 to 1.051) | 0.925 (0.892 to 0.958) |
| | Backlog | 0.982 (0.917 to 1.051) | 0.890 (0.833 to 0.952) |
| Medical devices (37,148) | Applicant-side | 1.034 (0.997 to 1.073) | 0.928 (0.893 to 0.963) |
| | Backlog | 1.024 (0.965 to 1.087) | 0.924 (0.870 to 0.981) |

- **From grant, the open data repeat ERP 23:** more applicant-side delay goes with more lapses, and the computer fields'
  ratio is stronger than the rest's (on the log scale about three times). Backlog and scrutiny show little, as ERP 23
  says.
- **At the same age, it reverses.** A patent's renewal fee rises with its age (U111) and its remaining term shrinks, so
  two patents one year after grant differ in age by their pendency: counting from grant compares a young patent's
  early, cheap renewal with an older patent's later, dearer one. Compared at the same age, a year more applicant-side
  delay goes with about 6% fewer patents let go in a year; in the computer fields no difference is detected.
- **So the papers' reading, that an applicant's delay signals a less valuable patent, is not supported** once age is
  allowed for. Their own explanation for CIIs ("time-sensitivity/obsolescence") fits an age effect: a patent granted
  older in a fast field is closer to obsolescence at each renewal. Neither clock gives a cause: at the same age, the
  likely selection runs the other way (applicants who wait can drop weak applications before grant, M40's reading).
- **ERP 19's device result** (backlog with a higher lapse hazard among low-risk devices, 1.185) cannot be tested by
  risk tier. For devices as a whole, backlog is not detected from grant (1.024) and goes with fewer lapses at the same
  age (0.924).
- **Verdict: Qualified.** Reproduced on the paper's clock; reversed at the same age.

**It reconciles M40 with IP Australia's commissioned study.** M40 found that an early, unprompted request for
examination goes with a patent more likely to end (1.276 and 1.383), the opposite of the study's finding (C3, OQ28).
On this sample (by year of filing, not M40's date of patent), the same contrast is 1.133 (1.078 to 1.191) at the same
age, as M40 finds, and 0.956 (0.908 to 1.007) from grant, the study's direction. With the length of applicant-side
delay held, it is not detected at the same age (1.041, 0.987 to 1.099): M40's contrast is carried by how long the
applicant waited. ERP 19, by the same team, states its clock (time from grant), which is what OQ28 asked of the
earlier study.

### 4.2 Raising the Bar sits inside the papers' window

Both papers hold the filing year. But within the FY2012 and FY2013 cohorts a short applicant-side delay marks
applicants who asked for examination before 15 April 2013 to stay under the old law (U33: a median 44 days to the
request for FY2013; M25: the rush of filings before the reforms and the lower level after). A year's fixed effect takes out the level, not this
reason for being quick. Not tested here; a caveat for any reading of applicant delay as a strategy.

### 4.3 Divisionals are filed at the deadline

ERP 19 finds that each year of applicant-side delay (+1.035 years for devices, +0.852 for pharmaceuticals) and backlog
(+1.542, +0.978) lengthens the span from a family's first filing to its last divisional, and reads it as applicants
using delay "to stretch out their evergreening window". The register (`divisional_timing.csv`):

- **64.52% of divisionals are filed in the three months after their parent's acceptance is advertised** (71.39% for
  devices, 67.08% for pharmaceuticals; 34.03% earlier, 1.45% later; a median 69 days after). The law allows a
  divisional while the parent is pending or within three months of that advertisement, so most are filed in the last
  window open.
- **The span therefore follows the parent's pendency nearly year for year:** 0.943 years per year of total pendency
  alone (0.934 to 0.952); by part, applicant-side 0.963 for devices and 0.964 for pharmaceuticals, backlog 1.028 and
  0.953 (the paper's 1.542 for devices' backlog is larger).
- **Verdict: Qualified.** The association holds, but a filing deadline produces it whatever the strategy; the
  "evergreening window" reading needs evidence the span cannot give (what the divisionals claim, or filings made well
  before the deadline).

### 4.4 The device cohort contains medicines, and is larger than the paper's models

- ERP 19's rule puts in the device cohort A61K patents with no A61P mark, which it describes as "dental filling
  compounds, cosmetics, and other preparations". In these years 149 of the 469 granted first filings with an extension
  of term fall in it (277 in the pharmaceutical cohort). An extension is available only for a pharmaceutical
  substance, so these 149 claim a pharmaceutical substance, in a cohort meant for devices. **Qualified.**
- The rule gives 37,824 granted devices (28,737 on the main class alone); the paper's risk models use about 21,453
  (18,961 low-risk and 2,492 high-risk). The step between is not in the copy. **Qualified** (sample construction to
  confirm with the authors).

### 4.5 Three figures that do not reproduce or do not agree

- **"About 20% of the patents in our sample are still active at the end the observation period"** (ERP 23 §3.2.1). Of
  granted first filings of 2004 to 2016, 70.56% were in force at the end of 2018, 60.97% at the end of 2020, 48.97% at
  the end of 2022 (ERP 19's censoring date) and 28.17% on 22 October 2026. **Disputed** (the end date is not given;
  at none of these is it near 20%).
- **The same odds ratio for two results:** ERP 19 gives 1.345 (p < 0.01) for applicant-side delay with an Orange Book
  listing (pharmaceuticals) and 1.345 (p < 0.01) for it with commercialisation of low-risk devices. It may be a
  coincidence or a slip; the tables would settle it. **Not testable** here.
- **The two papers disagree on citation timing.** ERP 23: for non-CIIs, "applicant-side delays are associated with
  slower X/Y citations" (competitors "wait and see"). ERP 19, for pharmaceuticals (a non-CII field): applicant-side
  delay goes with *earlier* first citations (time ratio 0.772) and earlier first X/Y citations (0.820). Different
  samples can differ, but the pooled non-CII finding does not describe pharmaceuticals. **Not testable** here.

### 4.6 What the papers' "third parties" are

ERP 23's inter-firm follow-on counts only citations from **Australian** firms (its table 2, note b), which it sorts
into large and small from USPTO records. It is follow-on by Australian firms, not by competitors in general. The atlas's citation observations (U94, B12, M4) count citing families worldwide. Not a
disagreement; a reason not to set the two side by side.

---

## 5. Claim by claim

**ERP 23, computer-implemented inventions**

| # | Claim | Atlas | Register check | Verdict |
|---|---|---|---|---|
| 23.1 | Grant rate 54% to 68% for 2004 to 2016 filings | (U9, B6 give rates by filer) | 54.33% to 68.46% | Corroborated |
| 23.2 | Scrutiny "on the order of three weeks" | U33 (request to acceptance) | Median 15 days, mean 22.3 | Corroborated |
| 23.3 | About 20% of the sample active at the end | U36 (years in force) | 48.97% (end 2022), 28.17% (October 2026) | Disputed |
| 23.4 | US equivalents are 90% of Australian patents | U93 | 76.11% granted in the US (a floor) | Not testable |
| 23.5 | Applicant-side delay goes with higher lapse risk, about twice as strong for CIIs | M40, M5, B13 | 1.038 from grant (computer fields 1.106); 0.939 at the same age (computer fields 0.954) | Qualified |
| 23.6 | Backlog and scrutiny show little relation to lapse | M40 | From grant 0.971 and 0.956 | Consistent |
| 23.7 | Applicant-side delay and backlog go with more intra-firm follow-on | (no self-citations in the lenses) | | Not testable |
| 23.8 | Commercialisation (virtual marks) unrelated to pendency; each adverse report about 10% less | | | Not testable |
| 23.9 | Larger firms lapse less and commercialise more; firm size moderates delay | B22, B24, M9 (firm size and filing only) | | Not testable |
| 23.10 | Domestic patents have lower lapse risk | M3, B8 | | Consistent (organisations) |
| 23.11 | Domestic patents are less often commercialised and built on by their own firms | U94, B12, M4 (all citations) | | Consistent (wider measure) |
| 23.12 | Parent patents (with a continuing application) lapse less, commercialise more | B15, M26 (divisionals rise; no outcome) | | Not testable (in the atlas) |
| 23.13 | Total pendency raises citation incidence, through blocking X/Y citations | | | Not testable |
| 23.14 | Scrutiny speeds competitive follow-on to CIIs, from small firms | | | Not testable |
| 23.15 | For non-CIIs, applicant delay slows X/Y citations ("wait and see") | | | Not testable; ERP 19 differs (4.5) |
| 23.16 | Patents citing only CII prior art do worse; physical integration, complexity, cycle speed moderate | | | Not testable |
| 23.17 | Policy: earlier directions to request examination | M40 | Directions are the usual path (62.61%); the private-value case rests on 23.5 | Qualified |
| 23.18 | Australian CII patents face more eligibility objections than at the USPTO (Falk et al.) | | | Not testable |
| 23.19 | Backlog is "generally exogenous"; a direction is "exogenous variation" | U33, U28, M25 | Backlog varies by cohort; directions are the norm; Raising the Bar in the window | Qualified |

**ERP 19, pharmaceuticals and medical devices**

| # | Claim | Atlas | Register check | Verdict |
|---|---|---|---|---|
| 19.1 | Sector rule (A61P; A61 without A61P or A61D); device risk models about 21,453 | U14 (fields) | 37,824 granted devices (28,737 on the main class) | Qualified |
| 19.2 | The device cohort holds A61K preparations without A61P | U37 | 149 of 469 extensions of term fall in it | Qualified |
| 19.3 | Extensions of term are very rare | U37 | 0.25% (pharmaceuticals 1.47%) | Consistent |
| 19.4 | Extension restores up to five years | U37 (median 24.09 years, longest 25.01) | | Consistent |
| 19.5 | Pharmaceuticals much more often university-assigned | U84 (institutions' patents) | 7.71% against 6.12% (name match) | Qualified |
| 19.6 | Pharmaceuticals have broader geographic scope | B4, U93 | Median 10 offices against 6 | Consistent |
| 19.7 | Pharmaceuticals less often expedited | U34, B13 | 1.93% against 2.71% | Consistent |
| 19.8 | Directions to request examination are frequent | M40 | 70.18% and 69.93% directed | Consistent |
| 19.9 | Pharmaceuticals about three times as likely to get competitive citations | U94 | On any citation within five years: 91.57% against 93.79% | Not testable (citation type) |
| 19.10 | Applicant delay: 34.5% higher odds of an Orange Book listing | | | Not testable |
| 19.11 | Applicant delay: higher odds of device commercialisation, 1.345 low-risk, 2.160 high-risk | | | Not testable |
| 19.12 | Pendency's link with lapse is heterogeneous, in places a higher hazard; backlog 1.185 for low-risk devices | M40 | Devices: backlog 1.024 from grant, 0.924 at the same age | Qualified |
| 19.13 | Each part raises the divisional count | B15, M26 | Same direction in both sectors | Consistent |
| 19.14 | Applicant delay and backlog lengthen the divisional span ("evergreening window") | B15, M26 | 64.52% filed in the three months after acceptance is advertised; span 0.943 years per year | Qualified |
| 19.15 | Longer pendency goes with more and earlier third-party citations; no deterrence | | | Not testable |
| 19.16 | Scrutiny with competitive citations (2.070) and earlier ones (0.266) in pharmaceuticals | | | Not testable |
| 19.17 | Policy: pendency settings affect the scope for evergreening through divisionals | B15, M26 (divisionals doubled within the same organisations) | | Consistent with the premise; the mechanism qualified (19.14) |

**Tally** (36 claims): corroborated 2, consistent 10 (one on its premise only), qualified 8, disputed 1, contradicted 0,
not testable 15. None of the atlas's observations is overturned by the papers.

---

## 6. What this means for the atlas's observations

| Observation | What the papers and this check add |
|---|---|
| **M40** (early requests, patents ending sooner) | Not changed. The disagreement with the commissioned study is now plausibly explained by the clock (4.1): the same contrast is 1.133 at the same age and 0.956 from grant on this sample. A candidate addition to M40's page, at the owner's decision |
| **M5, B13** (expedited examination) | Not changed. Neither paper tests expedited examination as a signal; both hold it |
| **M3, B8** (Australian organisations' patents last longer) | Supported: ERP 23 finds domestic patents lapse less with different controls (firm size, continuations) |
| **B15, M26** (divisionals doubled) | Their open lead (does a divisional go with longer pendency?) is answered in part: the count rises with each part of pendency, and most divisionals are filed at the parent's last window (4.3) |
| **U33, U11, U12** (examination times) | Supported and extended: the split by part (3.1) is new to the atlas |
| **U37** (extensions of term) | Supported; and the extensions show where the device cohort leaks (4.4) |
| **M4, U94, B12** (citations) | No overlap of measure: the papers' citations are typed, and ERP 23's third parties are Australian firms |

No atlas page changes in this pass: a change would need new Stage 3 observations in notebook 3, which ADR 0053's
precedent leaves to the owner.

---

## 7. The strength of the new evidence, against the repository's

| | The two papers | The atlas and lenses |
|---|---|---|
| Outcomes | Wider: lapses, commercialisation (virtual marks, the Orange Book), typed citations and their timing, divisionals, own follow-on | Years in force and ends, grants, reach, untyped citations within five years; no commercialisation |
| Who files | Firm size from US inventor counts; university from PATSTAT | Filer origin and type; firm size only for Australian firms with an ABN |
| Classification | IP Australia's CII classifier; a TGA-trained device risk classifier | WIPO fields and IPC marks; no CII or risk flag |
| Clock for lapses | From grant (ERP 19; ERP 23 unstated) | The patent's age with entry at grant (ADR 0041), shown here to reverse the papers' lead |
| Transparency | Models and tables in the PDFs, lost in these copies; classifiers and some linkages not public | Every number from open data, rebuilt by a script in the repository |
| What it shows that the other does not | How delay relates to commercial use and to follow-on by others | That the lapse finding turns on the clock; that divisionals cluster at the deadline; that the device cohort holds medicines |

**On balance:** the papers' data are richer and their descriptive building blocks are sound; their lapse inference is
the weakest part and conflicts with the atlas for a reason that can be named; their commercialisation and citation
findings are untested here and should be read with their own caveats (virtual marks are rare for Australian firms, by
ERP 23's own footnote 10; citations are a noisy proxy).

---

## 8. For the owner

1. **Ask IP Australia (an addition to OQ28, proposed as OQ37):** for both papers' tables, which these copies lack;
   whether ERP 23's lapse models count time from grant, as ERP 19's do; whether the authors would report the lapse
   models at the same patent age; how the device cohort went from about 37,800 to about 21,450; and the end date
   behind ERP 23's "about 20%" still in force. Recommended: yes, with OQ28 in the same request.
2. **Add two Stage 3 observations?** (proposed as OQ38) (a) the three parts of pendency against years in force under
   both clocks, revisiting M40 (and M5); (b) divisionals against their parent's pendency and acceptance date,
   revisiting B15 and M26. Both would rerun this script's queries inside notebook 3, with atlas pages. Recommended:
   yes, (a) first.
3. **Adopt nothing yet.** The papers' policy readings (earlier directions; pendency settings and evergreening) rest on
   findings this check qualifies.

---

## 9. Limits

- **The copies are lossy.** Every regression table is missing, so only the coefficients written in the text are
  checked; a claim's significance is taken from the text.
- **The CII proxy is crude.** WIPO fields 6 and 7 hold 6.5% of the 2004 to 2016 applications (19,557 of 299,845); IP
  Australia's classifier, trained on examiners' labels, is wider and different.
- **The controls approximate the papers'.** Firm size, priority-to-filing time, provisional and university flags, pure
  software and the method-of-manufacture objection are not held; reach stands in for geographic scope.
- **Divisionals:** direct children only; the papers count every later Australian filing in the family.
- **University** is a name match ("universit") on founding applicants.
- **Neither clock is a cause.** The point is that the sign of the papers' main lapse association depends on a choice
  the papers do not discuss; which clock suits a question about value is the patent's age, since renewal fees and the
  remaining term depend on it.

**Reproduce:** `cd analysis && uv run python -m audit.pendency_papers` (about three minutes once `python -m eda.build`
has built the lenses). The yearly hazard model is fitted by Fisher scoring in chunks and
gives statsmodels' estimates and intervals to the fourth decimal (checked on the pharmaceutical group; ADR 0059).
