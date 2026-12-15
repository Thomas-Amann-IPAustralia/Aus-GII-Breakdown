"""Two IP Australia research papers on patent pendency, checked against the lenses (cross-check of 15 December 2026).

    uv run python -m audit.pendency_papers        # a few minutes, once the lens tables are built (`eda.build`)

The papers (Higham and de Rassenfosse, December 2026, IP Australia Economic Research Papers 19 and 23; copies in
`scratch-folder/`) split each granted standard patent's time from filing to acceptance into three parts and relate
them to lapses, commercialisation, divisionals and citations:

- **applicant-side**: filing to the request for examination, plus each examination report to the applicant's response;
- **backlog**: the request for examination to the first examination report;
- **scrutiny**: the office's time in active examination, each response to the next report or to acceptance.

IP RAPID records every one of these events, so the split can be rebuilt from open data. This writes, to
`analysis/audit/output/pendency/`:

- `decomposition.csv`: each part's quartiles and mean in days, for every group the papers study;
- `descriptives.csv`: the papers' descriptive claims that the lenses can test (grant rates, the sector cohorts, the
  share still in force, US equivalents, university filers, reach, expedited and directed examination, extensions of
  term, citations);
- `hazards.csv`: the hazard of a granted patent being let go at a renewal anniversary, per year of each part, with
  the baseline counted two ways: by the patent's age, each patent at risk only after its grant (the atlas's clock,
  ADR 0041), and by years since grant (the pharmaceuticals paper's clock, "the survival time from grant"). Renewal is
  a yearly decision, so the model is yearly (complementary log-log, which gives hazard ratios as a Cox model does);
  Cox models with errors clustered by filer were too slow at this size;
- `divisionals.csv`: when divisionals are filed against their parent's acceptance, and the papers' two divisional
  models (count and lag) on the same parts.

`docs/cross-check-pendency-papers.md` quotes it. Groups: computer fields (WIPO fields 6 and 7, a rough proxy for the
CII paper's classifier, which is not public), pharmaceuticals (any A61P class, as the paper) and medical devices (any
A61 class, none in A61P or A61D, as the paper).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from eda.data import connect, resolve, sql

OUT = Path(__file__).resolve().parent / "output" / "pendency"
YEARS = (2004, 2016)  # both papers' filing years

REPORTS = "'exam_first_report', 'exam_further_report', 'exam_expedited_first_report', 'exam_expedited_further_report'"
RESPONSES = "'exam_response_to_examination_report', 'exam_expedited_response_to_examination_report'"

# the filer's party, by filer_group's rule (as notebook 3, cell 101-rights), to cluster by filer
FILER_PARTY = """filer_party AS (
    SELECT application_number,
           coalesce(arg_min_null(party_id, (since, party_id)) FILTER (country_code = 'au'),
                    arg_min_null(party_id, (since, party_id)) FILTER (country_code IS NOT NULL)) AS filer_party,
           bool_or(upper(party_name) LIKE '%UNIVERSIT%') AS university
    FROM (
        SELECT application_number, party_id, party_name, country_code, effective_from_date AS since
        FROM {iprapid/party}
        WHERE ip_right_type = 'patent' AND party_role_category IN ('applicant', 'owner') AND is_founding
    )
    GROUP BY 1
)"""

# one row per standard patent application filed in Australia in 2004 to 2016, divisionals left out (the papers keep
# the first Australian filing in each family; a divisional is never the first)
BASE = f"""
base AS (
    SELECT application_number, application_date, date_of_patent, exam_requested_date, accepted_date, registered_date,
           retired_date, main_class, in_force, years_in_force, exam_expedited, filer_group, founding_australian,
           coalesce(main_area, 'unknown') AS field, coalesce(filing_route, 'unknown') AS route,
           year(application_date) AS filed, family_offices, family_granted_us, family_citations_5y
    FROM {{lens/rights}}
    WHERE patent_type = 'standard' AND NOT divisional AND year(application_date) BETWEEN {YEARS[0]} AND {YEARS[1]}
),
sector AS (
    SELECT application_number,
           bool_or(left(classification, 4) = 'A61P') AS any_a61p,
           bool_or(left(classification, 3) = 'A61' AND left(classification, 4) NOT IN ('A61P', 'A61D')) AS any_a61,
           bool_or(classification_system = 'cpc_mark') AS has_cpc,
           bool_or(classification_system = 'cpc_mark' AND left(classification, 4) = 'A61P') AS cpc_a61p,
           bool_or(classification_system = 'cpc_mark' AND left(classification, 3) = 'A61'
                   AND left(classification, 4) NOT IN ('A61P', 'A61D')) AS cpc_a61
    FROM {{iprapid/classification}}
    WHERE ip_right_type = 'patent' AND application_number IN (SELECT application_number FROM base)
    GROUP BY 1
),
ev AS (
    SELECT application_number, event_type, event_effective_date AS d
    FROM {{iprapid/events}}
    WHERE ip_right_type = 'patent' AND application_number IN (SELECT application_number FROM base)
      AND event_type IN ({REPORTS}, {RESPONSES}, 'exam_direction_to_request_exam',
                         'request_for_postponement_of_acceptance', 'published_applications_accepted',
                         'published_extension_of_term_of_standard_patent_extension_granted')
),
flags AS (
    SELECT application_number,
           min(d) FILTER (event_type IN ({REPORTS})) AS first_report,
           count(*) FILTER (event_type IN ({REPORTS})) AS reports,
           min(d) FILTER (event_type = 'exam_direction_to_request_exam') AS direction,
           bool_or(event_type = 'request_for_postponement_of_acceptance') AS postponed,
           min(d) FILTER (event_type = 'published_applications_accepted') AS advertised,
           bool_or(event_type LIKE '%extension_granted') AS extended
    FROM ev GROUP BY 1
),
-- examination as turns: after a report the applicant's clock runs, after a response the office's, to acceptance
turns AS (
    SELECT b.application_number, e.d, (e.event_type IN ({RESPONSES}))::INT AS response,
           lead(e.d) OVER (PARTITION BY b.application_number ORDER BY e.d, (e.event_type IN ({RESPONSES}))) AS nxt,
           b.accepted_date
    FROM base b JOIN ev e USING (application_number)
    WHERE b.accepted_date IS NOT NULL AND e.event_type IN ({REPORTS}, {RESPONSES}) AND e.d <= b.accepted_date
),
split AS (
    SELECT application_number,
           sum(date_diff('day', d, coalesce(nxt, accepted_date))) FILTER (response = 0) AS applicant_exam,
           coalesce(sum(date_diff('day', d, coalesce(nxt, accepted_date))) FILTER (response = 1), 0) AS scrutiny
    FROM turns GROUP BY 1
),
pat AS (
    SELECT b.*, coalesce(s.any_a61p, FALSE) AS pharma,
           coalesce(s.any_a61 AND NOT s.any_a61p, FALSE) AS device,
           b.field IN ('6_computer_technology', '7_it_methods_for_management') AS computer,
           coalesce(s.has_cpc, FALSE) AS has_cpc, coalesce(s.cpc_a61p, FALSE) AS cpc_pharma,
           coalesce(s.cpc_a61 AND NOT s.cpc_a61p, FALSE) AS cpc_device,
           f.first_report, coalesce(f.reports, 0) AS reports, f.direction IS NOT NULL AS directed,
           (f.direction IS NULL OR b.exam_requested_date < f.direction) AS unprompted,
           coalesce(f.postponed, FALSE) AS postponed, f.advertised, coalesce(f.extended, FALSE) AS extended,
           greatest(date_diff('day', b.application_date, b.exam_requested_date), 0) AS pre_exam,
           greatest(date_diff('day', b.exam_requested_date, f.first_report), 0) AS backlog,
           x.applicant_exam, x.scrutiny,
           date_diff('day', b.application_date, b.accepted_date) AS total,
           coalesce(p.university, FALSE) AS university, p.filer_party
    FROM base b LEFT JOIN sector s USING (application_number) LEFT JOIN flags f USING (application_number)
         LEFT JOIN split x USING (application_number) LEFT JOIN filer_party p USING (application_number)
)"""

GROUPS = {
    "all": "TRUE",
    "computer fields": "computer",
    "other fields": "NOT computer",
    "pharmaceuticals (A61P)": "pharma",
    "medical devices (A61, not A61P or A61D)": "device",
}
# granted patents whose examination can be split: requested, first report before acceptance, every part known
SPLIT = (
    "registered_date IS NOT NULL AND accepted_date IS NOT NULL AND exam_requested_date IS NOT NULL"
    " AND first_report IS NOT NULL AND first_report <= accepted_date AND applicant_exam IS NOT NULL"
)


_CON = None


def q(select: str, max_rows: int | None = 250_000) -> pd.DataFrame:
    """`select` against `pat` (one row per application, built once and kept for the session)."""
    global _CON
    if _CON is None:
        _CON = connect()
        _CON.execute("SET memory_limit = '6GB'")  # the models later in the run need the rest
        _CON.execute(resolve(f"CREATE TEMP TABLE pat AS WITH {FILER_PARTY}, {BASE} SELECT * FROM pat"))
    return sql(select, max_rows=max_rows, con=_CON)


def _close() -> None:
    """Free DuckDB's memory (up to 10 GB) before the models, which need it; `q` rebuilds `pat` if called again."""
    global _CON
    if _CON is not None:
        _CON.close()
        _CON = None


def decomposition() -> pd.DataFrame:
    rows = []
    for name, where in GROUPS.items():
        d = q(f"""
            SELECT count(*) AS patents,
                   {
            ", ".join(
                f"quantile_cont({c}, 0.25) AS {c}_q1, median({c}) AS {c}_median, "
                f"quantile_cont({c}, 0.75) AS {c}_q3, avg({c}) AS {c}_mean"
                for c in ("pre_exam", "applicant", "backlog", "scrutiny", "total")
            )
        },
                   avg((abs(total - pre_exam - backlog - applicant_exam - scrutiny) <= 7)::INT) AS parts_add_up,
                   avg((reports = 1)::INT) AS one_report
            FROM (SELECT *, pre_exam + applicant_exam AS applicant FROM pat WHERE {SPLIT} AND {where})
        """)
        rows.append(d.iloc[0].rename(name))
    return pd.DataFrame(rows)


def descriptives() -> pd.DataFrame:
    out = {}
    # CII paper, footnote 9: "the average grant rate ... for patents filed between 2004 and 2016 has hovered between
    # 54-68%"; every standard application by its year of filing, divisionals in and out
    g = sql(f"""
        SELECT year(application_date) AS filed, avg((registered_date IS NOT NULL)::INT) AS granted_all,
               avg((registered_date IS NOT NULL)::INT) FILTER (NOT divisional) AS granted_first,
               avg((registered_date IS NOT NULL)::INT) FILTER (NOT divisional AND exam_requested_date IS NOT NULL)
                   AS granted_examined
        FROM {{lens/rights}}
        WHERE patent_type = 'standard' AND year(application_date) BETWEEN {YEARS[0]} AND {YEARS[1]}
        GROUP BY 1 ORDER BY 1
    """)
    for c in ("granted_all", "granted_first", "granted_examined"):
        out[f"grant rate by year of filing, {c}: lowest"] = g[c].min()
        out[f"grant rate by year of filing, {c}: highest"] = g[c].max()
    # CII paper: "about 20% of the patents in our sample are still active at the end the observation period"
    for end in ("2018-12-31", "2020-12-31", "2022-12-31"):
        out[f"granted first filings in force at {end}"] = q(f"""
            SELECT avg((retired_date IS NULL OR retired_date > DATE '{end}')::INT) FROM pat
            WHERE registered_date IS NOT NULL AND registered_date <= DATE '{end}'
        """).iloc[0, 0]
    for name, where in GROUPS.items():
        d = q(f"""
            SELECT count(*) AS applications, count(*) FILTER (registered_date IS NOT NULL) AS granted,
                   avg((registered_date IS NOT NULL)::INT) AS grant_rate,
                   avg(family_granted_us::INT) FILTER (registered_date IS NOT NULL) AS granted_us_share,
                   avg(university::INT) AS university_share,
                   median(family_offices) AS offices_median,
                   avg(exam_expedited::INT) FILTER (exam_requested_date IS NOT NULL) AS expedited_share,
                   avg(directed::INT) FILTER (exam_requested_date IS NOT NULL) AS directed_share,
                   avg(unprompted::INT) FILTER (registered_date IS NOT NULL) AS unprompted_share,
                   avg(postponed::INT) FILTER (accepted_date IS NOT NULL) AS postponed_share,
                   avg(extended::INT) FILTER (registered_date IS NOT NULL) AS extended_share,
                   count(*) FILTER (extended) AS extended,
                   avg((family_citations_5y > 0)::INT) AS cited_5y_share,
                   median(family_citations_5y) AS citations_5y_median,
                   avg((founding_australian)::INT) AS australian_share
            FROM pat WHERE {where}
        """)
        for c, v in d.iloc[0].items():
            out[f"{name}: {c}"] = v
    return pd.Series(out, name="value").to_frame()


def _anniversaries(d: pd.DataFrame) -> pd.DataFrame:
    """One row per patent and renewal anniversary at which it could be let go after its grant.

    A patent's renewal fee falls due at each anniversary of its date of patent, and an unpaid one ends it on the
    record six to seven months later, at the end of the grace period. So a patent is at risk at anniversary k from
    the first anniversary whose grace period ends after its grant, to the anniversary it was let go at (`floor(age)`),
    or, if still in force, the last one whose grace period has ended. An end at 19.5 years or later is the term
    running out, not a lapse. Text columns become category codes first, to keep the repeated rows small."""
    d = d.copy()
    for c in d.columns:
        if d[c].dtype == object or str(d[c].dtype) in ("string", "str"):
            d[c] = d[c].astype("category")
    first = np.maximum(np.ceil(d.entry.to_numpy() - 0.5), 1).astype(int)
    age = d.age.to_numpy()
    last = np.where(d.ended.to_numpy() == 1, np.floor(age), np.floor(age - 0.6)).astype(int)
    last = np.minimum(last, 19)
    n = np.maximum(last - first + 1, 0)
    rows = d.iloc[np.repeat(np.arange(len(d)), n)].reset_index(drop=True)
    starts = np.repeat(first, n)
    offsets = np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n)
    rows["k"] = starts + offsets
    rows["event"] = ((rows.ended.to_numpy() == 1) & (rows.k.to_numpy() == np.repeat(last, n))).astype(float)
    rows["since_grant"] = np.minimum(np.floor(rows.k.to_numpy() + 0.5 - rows.entry.to_numpy()), 15).astype(int)
    return rows


def _design(p: pd.DataFrame, signals: list[str], factors: list[str]) -> np.ndarray:
    """The signals as they are, then a constant, then one column per level of each factor but its first."""
    cols = [p[s].to_numpy(float) for s in signals] + [np.ones(len(p))]
    for f in factors:
        codes, levels = pd.factorize(p[f].astype(str), sort=True)
        for j in range(1, len(levels)):
            col = (codes == j).astype(float)
            if 0 < col.sum() < len(col):
                cols.append(col)
    return np.column_stack(cols)


def _cloglog(p: pd.DataFrame, clock: str, signals: list[str], controls: list[str]) -> pd.DataFrame:
    """A yearly (discrete-time) proportional hazards model: complementary log-log, with a fixed effect for each year
    of `clock`, so exp(coefficient) is a hazard ratio as a Cox model's is. Fitted by Fisher scoring in chunks (the
    design has over a million rows); errors clustered by the filer, with the usual small-sample factor. It gives
    statsmodels' estimates (checked on the pharmaceuticals group, where statsmodels fits in memory)."""
    # a level with no endings (the anniversaries before the first renewal fee falls due, a field with none in a small
    # group) pushes its fixed effect to minus infinity and tells nothing about the rest: its rows are left out
    for _ in range(3):
        for f in controls + [clock]:
            has = p.groupby(p[f].astype(str), observed=True).event.transform("sum") > 0
            p = p[has.to_numpy()]
    x = _design(p, signals, controls + [clock])
    y = p.event.to_numpy(float)
    groups = pd.factorize(p.cluster.astype(str))[0]
    beta = np.zeros(x.shape[1])
    beta[len(signals)] = np.log(-np.log(1 - y.mean()))  # start at the overall rate
    chunks = [slice(i, i + 200_000) for i in range(0, len(y), 200_000)]

    def parts(b):
        info, grad, scores = np.zeros((len(b), len(b))), np.zeros(len(b)), []
        for c in chunks:
            xc = x[c]
            mu = np.exp(np.clip(xc @ b, -30, 5))
            prob = -np.expm1(-mu)
            s = np.where(y[c] == 1, mu * np.exp(-mu) / prob, 0.0) - (1 - y[c]) * mu  # d loglik / d eta
            w = mu**2 * np.exp(-mu) / prob  # Fisher information per row
            info += xc.T @ (xc * w[:, None])
            grad += xc.T @ s
            scores.append(xc * s[:, None])
        return info, grad, scores

    for _ in range(50):
        info, grad, _scores = parts(beta)
        step = np.linalg.solve(info, grad)
        beta += step
        if np.max(np.abs(step)) < 1e-8:
            break
    info, grad, scores = parts(beta)
    meat = np.zeros_like(info)
    g_sum = np.zeros((groups.max() + 1, len(beta)))
    start = 0
    for sc in scores:
        np.add.at(g_sum, groups[start : start + len(sc)], sc)
        start += len(sc)
    meat = g_sum.T @ g_sum
    n_g, n, k = groups.max() + 1, len(y), len(beta)
    bread = np.linalg.inv(info)
    cov = bread @ meat @ bread * (n_g / (n_g - 1)) * ((n - 1) / (n - k))
    se = np.sqrt(np.diag(cov))[: len(signals)]
    b = beta[: len(signals)]
    return pd.DataFrame(
        {"hazard_ratio": np.exp(b), "low": np.exp(b - 1.96 * se), "high": np.exp(b + 1.96 * se)}, index=signals
    )


CONTROLS = ["filed", "field", "filer", "route", "expedited", "reports", "reach"]
PARTS = ["applicant", "backlog", "scrutiny"]  # the three parts of pendency, in years
SIGNALS = [*PARTS, "unprompted"]  # M40's measure held with them
CLOCKS = {
    "k": "years from the date of patent (the atlas's clock: patents compared at the same age)",
    "since_grant": "years from grant (the pharmaceuticals paper's clock)",
}


def hazards() -> pd.DataFrame:
    d = q(f"""
        SELECT years_in_force AS age, greatest(date_diff('day', date_of_patent, registered_date) / 365.25, 0) AS entry,
               (NOT in_force AND years_in_force < 19.5)::INT AS ended,
               (pre_exam + applicant_exam) / 365.25 AS applicant, backlog / 365.25 AS backlog,
               scrutiny / 365.25 AS scrutiny, computer, pharma, device,
               filed, field, coalesce(filer_group, 'unknown') AS filer, route, unprompted::INT AS unprompted,
               coalesce(exam_expedited, FALSE)::INT AS expedited,
               CASE WHEN reports <= 1 THEN '1' WHEN reports = 2 THEN '2' ELSE '3+' END AS reports,
               CASE WHEN family_offices = 1 THEN '1' WHEN family_offices <= 4 THEN '2-4' WHEN family_offices >= 5
                    THEN '5+' ELSE 'unknown' END AS reach,
               coalesce(filer_party, application_number) AS cluster, application_number AS patent
        FROM pat
        WHERE {SPLIT} AND years_in_force >= 0 AND in_force IS NOT NULL
          AND (in_force OR retired_date >= registered_date)
    """)
    _close()
    p = _anniversaries(d)
    del d
    rows = []
    for name, mask in {
        "all": np.ones(len(p), bool),
        "computer fields": p.computer.to_numpy(bool),
        "other fields": ~p.computer.to_numpy(bool),
        "pharmaceuticals (A61P)": p.pharma.to_numpy(bool),
        "medical devices (A61, not A61P or A61D)": p.device.to_numpy(bool),
    }.items():
        sub = p[mask]
        for clock, label in CLOCKS.items():
            r = _cloglog(sub, clock, SIGNALS, CONTROLS)
            # patent_years counts every anniversary after grant, those before the first renewal fee included (no
            # patent can end at them, so the fit leaves them out)
            for signal, v in r.iterrows():
                rows.append({"group": name, "clock": label, "per": signal, "patents": sub.patent.nunique(),
                             "patent_years": len(sub), "ended": int(sub.event.sum()), **v.to_dict()})  # fmt: skip
        print(name, flush=True)
    for clock, label in CLOCKS.items():  # M40's contrast on this sample, before the parts are held
        r = _cloglog(p, clock, ["unprompted"], CONTROLS)
        rows.append({"group": "all", "clock": label, "per": "unprompted, the parts not held",
                     "patents": p.patent.nunique(), "patent_years": len(p), "ended": int(p.event.sum()),
                     **r.iloc[0].to_dict()})  # fmt: skip
    return pd.DataFrame(rows)


def divisionals() -> tuple[pd.DataFrame, pd.DataFrame]:
    # each direct child's filing against its parent's advertised acceptance: the law allows a divisional while the
    # parent is pending or within three months of that advertisement
    timing = q(f"""
        WITH child AS (
            SELECT l.linked_application_number AS application_number, r.application_date AS child_filed
            FROM {{iprapid/links}} l JOIN {{lens/rights}} r
                 ON r.ip_right_type = 'patent' AND r.application_number = l.application_number
            WHERE l.ip_right_type = 'patent' AND l.link_type = 'divisional_parent'
        )
        SELECT CASE WHEN device THEN 'medical devices' WHEN pharma THEN 'pharmaceuticals' ELSE 'other' END AS sector,
               count(*) AS children,
               avg((date_diff('day', advertised, child_filed) BETWEEN 0 AND 92)::INT) AS within_window_share,
               avg((child_filed < advertised)::INT) AS before_advertised_share,
               avg((date_diff('day', advertised, child_filed) > 92)::INT) AS after_window_share,
               median(date_diff('day', advertised, child_filed)) AS days_after_advertised_median
        FROM pat JOIN child USING (application_number)
        WHERE advertised IS NOT NULL AND {SPLIT}
        GROUP BY ROLLUP (1) ORDER BY 1
    """)
    d = q(f"""
        WITH child AS (
            SELECT l.linked_application_number AS application_number, count(*) AS children,
                   max(r.application_date) AS last_child
            FROM {{iprapid/links}} l JOIN {{lens/rights}} r
                 ON r.ip_right_type = 'patent' AND r.application_number = l.application_number
            WHERE l.ip_right_type = 'patent' AND l.link_type = 'divisional_parent'
            GROUP BY 1
        )
        SELECT coalesce(c.children, 0) AS children,
               date_diff('day', application_date, c.last_child) / 365.25 AS lag,
               (pre_exam + applicant_exam) / 365.25 AS applicant, backlog / 365.25 AS backlog,
               scrutiny / 365.25 AS scrutiny, total / 365.25 AS total, pharma, device, filed, field
        FROM pat LEFT JOIN child c USING (application_number)
        WHERE {SPLIT}
    """)
    rows = []
    for name, mask in {
        "all": np.ones(len(d), bool),
        "pharmaceuticals": d.pharma.to_numpy(bool),
        "medical devices": d.device.to_numpy(bool),
    }.items():
        sub = d[mask]
        fe = pd.get_dummies(sub[["filed", "field"]].astype(str), drop_first=True, dtype=float)
        x = sm.add_constant(pd.concat([sub[PARTS], fe], axis=1).astype(float))
        pois = sm.GLM(sub.children.astype(float), x, family=sm.families.Poisson()).fit(cov_type="HC1")
        has = (sub.children > 0).to_numpy()
        xh = x[has].loc[:, x[has].any()]  # a year or field with no divisional leaves an empty column
        ols = sm.OLS(sub.lag[has].astype(float), xh).fit(cov_type="HC1")
        tot = sm.OLS(sub.lag[has].astype(float), sm.add_constant(sub.total[has].astype(float))).fit(cov_type="HC1")
        for p in PARTS:
            rows.append({"group": name, "model": "count (Poisson, incidence rate ratio per year)", "per": p,
                         "estimate": np.exp(pois.params[p]), "low": np.exp(pois.conf_int().loc[p, 0]),
                         "high": np.exp(pois.conf_int().loc[p, 1]), "patents": len(sub)})  # fmt: skip
            rows.append({"group": name, "model": "lag to the last child (OLS, years per year)", "per": p,
                         "estimate": ols.params[p], "low": ols.conf_int().loc[p, 0], "high": ols.conf_int().loc[p, 1],
                         "patents": int(has.sum())})  # fmt: skip
        rows.append({"group": name, "model": "lag to the last child (OLS, years per year)", "per": "total, alone",
                     "estimate": tot.params["total"], "low": tot.conf_int().loc["total", 0],
                     "high": tot.conf_int().loc["total", 1], "patents": int(has.sum())})  # fmt: skip
    return timing, pd.DataFrame(rows)


def cohorts() -> pd.DataFrame:
    """The sector cohorts by other readings of the pharmaceuticals paper's rule, and the share still in force now."""
    granted = "registered_date IS NOT NULL"
    d = q(f"""
        SELECT count(*) FILTER ({granted} AND device) AS devices_any_class,
               count(*) FILTER ({granted} AND pharma) AS pharma_any_class,
               count(*) FILTER ({granted} AND has_cpc) AS granted_with_a_cpc_class,
               count(*) FILTER ({granted} AND cpc_device) AS devices_cpc_only,
               count(*) FILTER ({granted} AND cpc_pharma) AS pharma_cpc_only,
               count(*) FILTER ({granted} AND left(main_class, 3) = 'A61'
                                AND left(main_class, 4) NOT IN ('A61P', 'A61D') AND NOT pharma) AS devices_main_class,
               count(*) FILTER ({granted} AND device AND {SPLIT}) AS devices_with_every_part,
               count(*) FILTER ({granted} AND extended) AS extended,
               count(*) FILTER ({granted} AND extended AND device) AS extended_in_device_cohort,
               count(*) FILTER ({granted} AND extended AND pharma) AS extended_in_pharma_cohort,
               avg(in_force::INT) FILTER ({granted} AND in_force IS NOT NULL) AS granted_in_force_22_october_2026
        FROM pat
    """)
    return d.iloc[0].rename("value").to_frame()


PARTS_TO_RUN = ("decomposition", "descriptives", "cohorts", "divisionals", "hazards")


def main() -> None:
    import sys

    parts = sys.argv[1:] or PARTS_TO_RUN  # e.g. `python -m audit.pendency_papers hazards` for one part
    OUT.mkdir(parents=True, exist_ok=True)
    if "decomposition" in parts:
        decomposition().round(4).to_csv(OUT / "decomposition.csv", index_label="group")
    if "descriptives" in parts:
        descriptives().round(4).to_csv(OUT / "descriptives.csv", index_label="measure")
    if "cohorts" in parts:
        cohorts().round(4).to_csv(OUT / "cohorts.csv", index_label="measure")
    if "divisionals" in parts:
        timing, models = divisionals()
        timing.round(4).to_csv(OUT / "divisional_timing.csv", index=False)
        models.round(4).to_csv(OUT / "divisionals.csv", index=False)
    if "hazards" in parts:
        hazards().round(4).to_csv(OUT / "hazards.csv", index=False)
    print("done:", ", ".join(p for p in PARTS_TO_RUN if p in parts), flush=True)


if __name__ == "__main__":
    main()
