# 0059: Two IP Australia papers on patent pendency checked against the atlas: the building blocks hold, the lapse finding turns on the clock

**Date:** 2026-12-15. **Whose:** the owner's (the ask: "cross analyse the claims/assertions made in these documents
with those made in the evidence atlas ... test the strength of the new data and analysis against the data and analysis
already within the repo"); Claude's (the method and the choices below), which the owner can overturn.

**Context.** The owner added two Markdown copies of IP Australia's Economic Research Papers to `scratch-folder/`:
ERP 23, *Patent pendency in computer-implemented inventions*, and ERP 19, *Patent pendency in pharmaceuticals and
medical devices* (Higham and de Rassenfosse; ERP 19's suggested reference adds Richardson). Both split the time to
acceptance into an applicant-side part, the office's backlog and its time in active examination ("scrutiny"), and
relate each to lapses, commercialisation, citations and (ERP 19) divisionals. The copies are converted from PDF and
have lost every regression table. Their authors also wrote the commissioned study that M40 disputes in part (ADR
0053, OQ28).

**Decision.** A cross-check, not new observations: `docs/cross-check-pendency-papers.md` lists the papers' 36 claims
with a number or a direction, matches each to the atlas's observations, and recomputes on the lenses those the register
can measure, by `analysis/audit/pendency_papers.py` (outputs in `analysis/audit/output/pendency/`). Verdicts use the
audit's scale (`docs/audit-ip-australia.md`, section 2): corroborated 2, consistent 10, qualified 8, disputed 1,
contradicted 0, not testable 15. No notebook or atlas page changes; whether to add the two candidate observations is
OQ38.

**Choices.**

1. **The split rebuilt from IP RAPID's events**, not taken from the papers: applicant-side is filing to the request
   plus each report to its response; backlog is the request to the first report; scrutiny is each response to the
   next report or to acceptance (`exam_*` events, expedited forms included; `event_effective_date`, since
   `event_declared_date` is empty). The parts add up to filing-to-acceptance within 7 days for 99.87% of 181,012
   granted first filings of 2004 to 2016, which is the check that the rebuild is the papers' quantity.
2. **First filings** are standard patents filed in Australia in 2004 to 2016 that are not divisionals (a divisional is
   never a family's first Australian filing). Priority claims abroad are not used: the papers' "first Australian
   filing" is a family's first in Australia.
3. **Sectors by ERP 19's rule on IPC marks** (pharmaceuticals any A61P; devices any A61 and none in A61P or A61D).
   IP RAPID holds CPC marks for only 4 of these granted patents; A61P is the same in both schemes.
4. **CIIs by WIPO's fields 6 and 7**, a stand-in for IP Australia's classifier, which is not public. It holds 6.5% of
   the applications and is named as crude in the report's limits.
5. **A yearly (discrete-time) hazard model, not a Cox model.** Renewal is decided at each anniversary, so each granted
   patent contributes one row per anniversary it reaches after grant, with a complementary log-log link (its ratios
   read as Cox hazard ratios). A Cox model with errors clustered by filer would not finish on 181,007 patents in this
   container. Fitted by Fisher scoring in 200,000-row chunks, with a sandwich variance clustered by the filer party
   and the usual small-sample factor; levels of a held factor with no events (anniversaries before the first renewal
   fee) are dropped, as they make the information matrix singular. On the pharmaceutical group it gives statsmodels'
   estimates and intervals to the fourth decimal, and the same on shuffled rows.
6. **Two clocks**, because ERP 19 states its clock ("survival time from grant") and the atlas's differs (patent age
   with entry at grant, ADR 0041). The baseline is a fixed effect for each year from grant (capped at 15) or for each
   anniversary of the date of patent. Everything else is held the same: filing year, WIPO field, filer, route,
   expedited examination, number of reports, family reach, and M40's unprompted request. The report gives both and
   names the patent's age as the clock that suits a question about value, since fees and the remaining term depend on
   it; neither gives a cause.
7. **Divisionals: direct children only**, from IP RAPID's `divisional_parent` links, with timing measured against the
   parent's advertised acceptance. The papers count every later Australian filing in the family; the report says so.
8. **University by name** ("universit" in a founding applicant's name), a floor beside PATSTAT's sector flag.
9. **Nothing adopted.** The finding that the papers' lapse result reverses at the same age, and that this plausibly
   explains M40's disagreement with the commissioned study, is a record of evidence for the owner (OQ37, OQ38), not a
   change to M40.

**Consequences.** The papers' descriptive building blocks are corroborated or consistent (the split, scrutiny's three
weeks, the grant rate, the sectors' differences, divisionals rising with pendency). Their lead lapse finding is
reproduced only from grant (1.038 a year of applicant-side delay; 1.106 in the computer fields) and reverses at the
same patent age (0.939; 0.954, not detected). One figure is disputed (about 20% still in force: 48.97% at ERP 19's
censoring date). Two interpretations are qualified by what the register shows: divisionals filed at the parent's
last window (64.52%), and a device cohort that holds 149 patents with an extension of term. The papers add outcomes the
corpus lacks (commercialisation, typed citations, firm size); the corpus adds the check on the clock.

**Not changed.** M40, M5, B13, B15, M26 and every other observation; the atlas; the request to IP Australia (OQ37 is
a proposal). `scratch-folder/` is left as the owner uploaded it.
