**ECONOMICS OF IP POLICY AND PRACTICE**

Office of the Chief Economist

## **PATENT PENDENCY** **IN COMPUTER-** **IMPLEMENTED** **INVENTIONS**

Kyle Higham <sup>1</sup> and Gaétan de Rassenfosse <sup>2</sup>

1Motu Economic and Public Policy Research, New Zealand

2École polytechnique fédérale de Lausanne, Switzerland

##### **DECEMBER 2026**

# 1.

###### Abstract

Patent pendency—the time between filing and final decision—can shape innovation outcomes, especially
in fast-moving computer-implemented inventions (CIIs). Using Australian patents granted from 2004–2016,
we decompose total pendency into applicant-side delay, office backlog delay (time from examination
request to first report), and office scrutiny delay (time in active examination), noting that scrutiny is typically
short in calendar time and is best interpreted as a proxy for examination intensity. We examine applicant
outcomes (lapse/renewal, commercialisation, and intra-firm follow-on) and third-party follow-on (citation
incidence and time to first citation, by citation type and citing-firm size). Applicant-side delay is consistently
associated with higher patent lapse risk, with effects substantially stronger for CIIs, and is also linked
to more intra-firm follow-on, consistent with pending time functioning as a period for focused internal
development. For third parties, longer pendency can increase the likelihood of citations (particularly
blocking X/Y-type citations) even when it does not speed entry; by contrast, more intensive scrutiny is
associated with earlier competitive follow-on to CIIs, especially by small firms, consistent with scrutiny
clarifying or narrowing rights and revealing work-able invent-around pathways. Our findings underline the
need for tailored patent policies that balance examination timeliness with strategic flexibility in fast-moving
technological fields, and that treat backlog reduction and examination intensity as distinct policy levers.

###### Suggested reference

Higham, K.& de Rassenfosse, G. 2026. Patent pendency in computer-implemented inventions.
IP Australia Economic Research Paper 23
<u>[https://www.ipaustralia.gov.au/about-us](https://www.ipaustralia.gov.au/about-us)</u>

###### Disclaimer

Any opinions or conclusions expressed herein are those of the authors and do not necessarily represent
the views of IP Australia.

###### Correspondence

[Email: ChiefEconomist@IPAustralia.gov.au](mailto:ChiefEcononist%40IPAustralia.gov.au?subject=)

**Copyright**
All content in this publication is provided under a Creative Commons
Attribution 4.0 International (CC BY 4.0) licence. http://creativecommons.org/
licenses/by/4.0/ with the exception of:

- the Commonwealth Coat of Arms

- IP Australia’s corporate logo

- photographs of our staff and premises

- content provided by third parties – including photographs, logos,
drawings and written descriptions of patents and designs

**Third party copyright**
IP Australia has made all reasonable efforts to:

- clearly label material where the copyright is owned by a third party

- ensure that the third party has consented to this material being
presented in this publication.

Permission may need to be obtained from third parties to re-use their
material.

© Commonwealth of Australia 2026

The CC BY licence is a standard form licence agreement that allows you to
copy and redistribute the material in any medium or format, as well as remix,
transform, and build upon the material, on the condition that you provide a
link to the licence, you indicate if changes were made, and you attribute the
material as follows:

Licensed from the Commonwealth of Australia
under a Creative Commons Attribution 4.0 International Licence.

Contact us (www.ipaustralia.gov.au) if you have any enquiries about
IP Australia’s copyright licence or the use of material in this publication.

#### **Contents**

**Disclaimer ** **2**

**Executive summary** **6**

**1.** **Introduction** **8**

**2.** **Literature review** **9**

**3.** **Empirical strategy** **12**

3.1 Empirical considerations for CIIs 12

3.2 Outcomes 13

3.3 Independent variables of interest 14

3.4 Econometric models and specifications 17

**4.** **Data ** **18**

4.1 Data sources 18

4.2 Sample construction 18

4.3 Additional controls and fixed effects 19

**5.** **Results** **21**

5.1 Pendency and applicant outcomes 22

**6.** **Conclusions and discussion ** **27**

**7.** **References** **30**

**8.** **Tables and figures** **33**

8A. Cross-field citations 47

it matters it is best interpreted as examination
intensity, rather than a delay per se.

- **Applicant outcomes:** patent lapse/renewal
behaviour, commercialisation, and intrafirm follow-on innovation. We note that our
commercialisation indicator, measured via virtual
patent marks, will not capture all commercial use.

- **Later-innovator outcomes:** third-party follow-on
innovation measured via citation incidence and
timing to first citation, with attention to citation
type/context and citing-firm size where relevant.

**Robust patterns for applicant outcomes**

- **Applicant-managed delay is a stronger negative**
**signal for CII private value than for non-CIIs**
**(renewal/lapse).** Applicant-side delays correlate
with higher lapse risk for both CIIs and non-CIIs,
but the relationship is around twice as strong
for CIIs (i.e., the same increase in applicantside delay is associated with roughly double
the increase in lapse risk compared with nonCIIs), consistent with greater time-sensitivity/
obsolescence in CII-heavy domains. Backlog
and scrutiny-related delays show little average
relationship to lapse risk.

**CIIs).** As a baseline, larger firms have lower
lapse risk and higher commercialisation and
intra-firm follow-on innovation probabilities
(for both technology groups). However, larger
firms are less likely to renew patents they
delay themselves, but more likely than smaller
firms to renew patents delayed by backlog;
this is consistent with unexpected system
delay hitting smaller firms harder. For CIIs,
applicant-side delays are associated with lower
commercialisation among small firms, with the
effect substantially mitigated (or reversed) for
large firms.

6 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

feasible in slower-moving fields.

be treated as separate policy levers, in addition
to the timing of directions to seek examination.

Within the domain of computer-implemented
inventions (CIIs), the effects of patent pendency
are likely to be particularly pronounced. CIIs,
encompassing software and software-driven
technological advancements, often exist in rapidly
evolving sectors where delays in patent approval
can render inventions obsolete before they are
formally protected (Bilir, 2014; Cao et al., 2014). The
speed at which these sectors progress also presents
perverse incentives to delay patent examination
and grant—the strategic use of the patent system
to stymie competition has raised concerns about
the extent to which patent pendency hinders
components to (i) applicant outcomes—lapse risk,
commercialisation, and intra-firm follow-on—and (ii)
third-party follow-on—citation incidence and timing,
distinguishing citation type/context and citing-firm
size where relevant. We then test whether these
relationships vary with continuation practice, firm
size and location, physical integration (the extent
CIIs are tied to non-CII components), and field-level
characteristics (technological complexity and cycle
speed). The remainder of this paper is organised as
follows. Sections 2–4 provide background, design,
and data; Section 5 reports results for applicant
and third-party outcomes; Section 6 concludes and
discusses policy implications.

8 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

freely, exacerbates these concerns (Cockburn and
MacGarvie, 2009). To connect mechanisms to
heterogeneity we can measure, we use two fieldlevel moderators: technological complexity (a proxy
for dense legal environments) and cycle speed
(knowledge turnover, proxied by the typical age of
cited prior art). Complexity is intended to capture
when overlapping rights and coordination problems
make ‘time-to-clarity’ and scope resolution more
consequential; cycle speed captures when delays
are more likely to erode value because technologies
and markets move on quickly.

Previous work (which does not pay special attention
to CIIs) distinguishes between two classes of
pendency delays: applicant-side delays, and
office-side delays (see, e.g., Higham et al., 2024c).
Applicant-side delays often stem from deferred
examination requests or slow responses to office
actions. Applicants that prolong pendency in these
applicants time to refine claims and coordinate with
ongoing R&D (Higham et al., 2024b). This effect is
particularly strong in large, R&D-intensive firms,
which may have the resources to exploit this ‘quiet
period’ strategically. However, from a market-wide
perspective, extended pendency appears to slow
third-party citations: patents that were delayed
often receive more references ultimately, but the
arrival of those first citations is pushed back in time
(Higham et al., 2024a). The broad implication is
that applicant-side pendency delays can serve the
applicant’s interests, at least in some cases, but at
the cost of deferring or dampening external followon innovation.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 9

The remainder of the section situates the discussion
of patent pendency within the broader innovation
and patent policy landscape, focusing particularly
on CIIs. We first examine how shifts in patent
eligibility standards, notably following major court
decisions, have introduced new complexities into
pendency-related strategies. Next, we discuss firmlevel strategic behaviours associated with patent
prosecution delays and highlight policy implications
specific to deferred examination systems. Finally,
we emphasise the increasing ubiquity of CIIs
across industries, noting their distinctive impact on
financing and commercialisation strategies for firms.

###### 2.1 Patent eligibility

Legal changes that modify patent eligibility
standards may have introduced complexities in
the relationship between patent pendency and
innovation outcomes for CIIs. For example, while
the 2014 Alice Corp. v. CLS Bank International
decision in the United States led to a decline in
patent grants for CIIs at the United States Patent and
Trademark Office (USPTO), its longer-term impacts
suggest a nuanced picture. <sup>1</sup> For example, the stricter
examination standards encouraged some firms to
file higher-quality patents and implement opensource strategies, enhancing average innovation
value and incentivising alternative pathways to
commercialisation (Lin and Rai, 2024; Lee et al.,
2025). There was also a noticeable difference
in the responses by, and impacts on, firms of
different sizes. Large firms decided to focus on
more incremental internal developments, with
exploratory innovation and new market entries
curtailed (Jurek, 2024); smaller firms, meanwhile,
appeared to take the brunt of the downsides,
including disproportionate invalidation risks (Lemley
and Zyontz, 2021), funding difficulties (Lamberova
and Ananyev, 2024), and intensified competition that
necessitated shifts toward non-patent forms of IP
protection (Acikalin et al., 2022).

Similar constraints have emerged in Australia. <sup>2</sup>
Indeed, Falk et al. (2024) notes that Australian CII
patents face higher eligibility-related objection rates
than at the USPTO. Here, the vital implication as it
pertains to the pendency-innovation relationship is
that applicant-side delays may be unavoidable as
they navigate this unstable legal ground, which in
turn risks creating extended and unintended periods
of market ambiguity, which bad-faith actors could
use to their advantage. As such, understanding how
pendency duration contributes to this uncertainty is
crucial, as it represents a key policy lever that can
help mitigate the negative impacts stemming from
the unstable legal foundation on which CIIs currently
evolve.
###### 2.2 Pendency strategy and policy

Firms use patents not just as protective measures for
innovation but also as bargaining chips in licensing
negotiations and competitive positioning (Gans
et al., 2008; Hegde and Luo, 2018; Kwon et al.,
2022). Software patents, in particular, are frequently
leveraged for competitive advantages rather than
to protect genuine innovation, with evidence
indicating that patent continuations and thickets
slow down market entry for new firms (Cockburn and
MacGarvie, 2009).

10 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Patent applications are also used, particularly by
smaller firms, to attract venture capital, and thus
delays may be used to provide time for this process.
However, it is not clear that this strategy works well
in the case of CIIs; indeed, for early-stage firms,
such delays can impact venture capital acquisition,
as investors may hesitate to fund startups facing
prolonged uncertainty (Cockburn and MacGarvie,
2009). Further, while software-driven innovation
is becoming increasingly valuable in traditional
manufacturing sectors, the uncertain value and rapid
obsolescence of software patents makes it difficult
for firms to integrate them into long-term business
strategies (Hall and MacGarvie, 2010; Chung et al.,
2019), which may also have a complex relationship to
pendency duration.

Beyond firm-level dynamics, policymakers must
balance the need for timely patent prosecution
with the advantages of deferred examination
systems, ensuring that pendency does not
unnecessarily hinder competition or create barriers
to technological progress. In the Australian context,
the deferred examination system has provided
applicants with flexibility but also raised concerns
about its effects on competitive dynamics. Recent
research indicates that while firms that make use
of extended pendency periods are more likely
to engage in follow-on innovation within their
organisations, such behaviour can delay followon inventions by third-party firms (Higham et al.,
2024a). Similarly, in the U.S. context, previous
work observed that increased uncertainty
surrounding pending patents can slow downstream
innovation, particularly in industries where followon improvements depend on the clarity of existing
intellectual property (IP) rights (Graham and
Mowrey, 2004).

###### 2.3 CIIs are increasingly ubiquitous

The recent evolution of CIIs is marked by a shift from
distinct technological entities to integral components
of most modern technologies. In the 1990’s and
2000’s, CIIs were mostly associated with standalone
software or ‘business method’ patents, but are now
much more embedded in new technologies. This
shift is more than just a technological change; it
also signals a broader change in how companies
innovate by using CIIs to improve their products
and stand out in the market. For instance, softwaredriven innovation has been central to reshaping
production processes and products within traditional
manufacturing sectors (Grimm, 2003; Santarelli
et al., 2023), where the readiness to embed CIIs
has become vital for firms to remain competitive
(Branstetter et al., 2019). This embedding of CIIs
also extends to novel business models; for example,
innovations in logistics, customer engagement, and
supply chain management have become central to
modern trade operations (Chan et al., 2023).

This trend is particularly visible in the IT hardware
industry, where the integration of software has
become a driver of product differentiation and
competitive advantage (Kim et al., 2022). In this
industry, software is no longer in a supporting
role but is rather foundational to the invention
(Messerschmitt, 2007; Teich, 2012). Even within
the European patent landscape, a jurisdiction that
is famously strict when it comes to patentability of
CIIs, the convergence of software and hardware
innovations has rendered traditional boundaries
increasingly blurry, with CIIs becoming intrinsic to
complex technological systems (Rentocchini, 2011).

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 11

particularly around 2014, with landmark cases such
as Alice in the United States and Research Affiliates
in Australia reshaping subject-matter eligibility.
These changes can influence both applicant
strategies and competitor responses, and thus
require empirical controls throughout our analyses,
specifically through filing-year fixed effects.

is necessary.

Finally, citation patterns among CIIs can differ in
nature; citations can indicate important background
information, justify rejection, and proxy for followon innovation (Verluise et al., 2020; Higham and
Yoshioka-Kobayashi, 2022). To capture these
nuances, we make use of citation type ( _e.g_ .,
examiner ‘X/Y’ references or in-text applicant
citations) for a fuller picture of how pendency
interacts with innovation outcomes in the CII space.

###### 3.2 Outcomes

To assess the impact of patent pendency, we
examine a range of innovation outcomes at both the
applicant and market levels. Section 3.2.1 focuses on
applicant-side measures of success, including patent
renewal (operationalised as risk of lapse)—used as
a proxy for private value—and commercialisation,
identified through virtual patent marks. Section
3.2.2 shifts attention to follow-on innovation,
measuring both the probability and timing of
citations to a patent by subsequent inventions. We
distinguish between citations arising within the same
firm and those originating from third parties, and we
leverage citation context to differentiate genuine
knowledge flows from incidental linkages. Together,
these outcomes offer a multidimensional view of
how pendency shapes the diffusion, value, and
strategic use of patented inventions. Note that all
other outcomes are measured at the (DOCDB) family
level. Summary statistics for all dependent and
independent variables used throughout this work
are displays in Table 2.

**3.2.1** **Patent ‘success’**
**Patent lapse.** Patent renewal has historically
served as a proxy for the perceived private value
of a granted patent (Pakes, 1986). Because patent
holders must periodically pay renewal fees to
maintain their patents in force, continued renewal
decisions reflect their expectations of the patent’s
future commercial or strategic worth. In this work,
we operationalise these decisions in terms of the
probability of patent lapse (i.e., non-renewal) at any
given time. This choice was made to account for the
right-truncation of patent lifetime information—about
20% of the patents in our sample are still active
at the end the observation period. As renewal is
specific to a patent and not a family, we restrict
our variables to that of the first granted filing in
the family; we note that all other outcomes are
measured at the DOCDB family level.

**Commercialisation.** Patent commercialisation is
measured using virtual patent marks observed
by IPRoduct, <sup>3</sup> which indicates whether a patent
is associated with a commercial product. This
approach captures whether a patent translates into
economic activity beyond mere legal protection.
By examining commercialisation outcomes, we
can assess whether longer pendency hinders or
facilitates market entry (though note that timing of
commercialisation is not generally observable).

**3.2.2** **Follow-on innovation**
**_Probability_** **of follow-on innovation.** The probability
of follow-on innovation is assessed by observing
the presence of citations to granted patents, which
serve as a noisy proxy of knowledge inputs into
subsequent R&D efforts. This work considers both
intra-firm follow-on innovation probabilities (as an
applicant-level outcome) and inter-firm follow-on
innovation probabilities (as a third-party outcome).
We note that, using information about citation types,
this analysis differentiates between citations that
signal incremental improvements or background
details from those that are likely to indicate real
knowledge diffusion.

**_Timing_** **of follow-on innovation.** In addition to
measuring whether follow-on innovation occurs,
we also examine _when_ it happens by measuring
the time elapsed before a patent receives its first
citation. As for citation probability, the empirical
framework for analysis of citation timing is expanded
to intra-firm citations in addition to inter-firm
citations. By assessing both the probability and
timing of follow-on innovation, the study provides
a nuanced understanding of how pendency affects
the diffusion of patented knowledge within and
beyond the originating firm in the context of the fastmoving field of CIIs. Again, citation types are used to
distinguish incidental technical linkage from what are
likely to be real knowledge flows.

3 See www.iproduct.io. While the database does not track all instances of patent commercialisation, it is the largest database of commercialisation
patents that we are aware of.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 13

###### 3.3 Independent variables of interest

**3.3.1** **Pendency**
**Applicant-side delays** . Applicant-side delays
refer to instances where the examination process
is extended due to the actions (or lack thereof)
of applicants. Such delays can serve genuine
purposes, including the optimisation of patent
scope and the timing of patent grant to align with
commercialisation strategy. However, they can
also be nefarious, such as when applicants defer
their request for examination or exploit procedural
mechanisms to slow prosecution to create
uncertainty to deter competitor innovation.

**Backlog delays.** Backlog delays are those primarily
driven by inaction on the part of the patent office
due to processing backlogs. Unlike applicant-side
delays, these are generally exogenous to applicant
strategy and instead reflect inefficiencies in the
patent system. The impact of backlog delays on
innovation outcomes may differ from applicant
delays, as applicants have little or no control over
their timing.

**Scrutiny delays.** Once the patent enters the
prosecution process (defined as the time following
the issue of the first examination report, adverse or
otherwise), a back-and-forth between the applicant
and patent office ensues. The characteristics of this
structured negotiation process, such as the time
it takes, are moderated by both the technology
under examination and applicant strategy, and thus
are not only much more endogenous to post-grant
outcomes but are also largely outside the control of
the patent office. It is important to note that scrutiny
delays are typically very short (on the order of three
weeks), so any relationships we find between this
variable and outcomes are mostly related to the
implied level of scrutiny rather than the nominal
delay duration.

**3.3.2** **Moderators**
**Patenting strategy and applicant characteristics**
**Firm size.** Firm size is an important moderating
variable in the relationship between pendency and
innovation outcomes. Large firms may be better
equipped to absorb or exploit the uncertainties
associated with extended pendency of all kinds,
leveraging their resources to navigate delays
effectively. In contrast, small firms may face
financial constraints and other pressures that make
prolonged uncertainty more detrimental. To proxy
the effective firm size that is relevant to innovation
outcomes for a focal patent, we count the number
of unique inventors listed on a firm’s patents in the
five years before the grant of the focal patent, then
normalise this count to an intra-sample percentile
to mitigate the impact of the skewed firm size
distribution. Firm size is used as an interaction
variable with pendency measures to capture
whether large and small firms respond differently
to patent delays and how any differences manifest
with respect to innovation outcomes. We also
expect differential effects for the timing of followon innovation (within and between firms) across
firm sizes; as such, we conduct these analyses on
subsets of small and large (citing) firms for these
outcomes.

14 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

**Firm location.** The impact of pendency on innovation
outcomes may differ between domestic and foreign
firms due to differences in market orientation and
strategic priorities. For example, foreign firms often
file in multiple jurisdictions as part of a global IP
strategy (van Zeebroeck and van Pottelsberghe,
2011; Dechezleprêtre et al., 2017), and potentially use
Australian patents primarily for defensive purposes
or to secure licensing opportunities.
This interaction term tests whether these
differences in patenting motivations translate into
variations in innovation outcomes in response to
longer pendency. <sup>4</sup>

**Presence of continuing application.** Continuing
applications, such as divisionals, allow applicants
to strategically extend the patent prosecution
timeline. The presence of a continuing application
may suggest that a firm is actively exploiting patent
office processes to optimise patent scope or create
uncertainty in the market. While all focal patents
in this work are first filings, the existence of an
associated continuing application is captured with
a dummy variable. The interaction term examines
whether applicants with continuing applications see
innovation outcomes compared to those without
such filings, providing insights into the strategic role
of patent continuity.

**Technological characteristics**
**Physical integration.** Physical integration attempts to
capture the extent to which a CII is tied to inventions
that are not considered to be CIIs themselves,
and is measured by the fraction of citations made
by a patent to prior non-CII patents (vis-`a-vis CII
patents). A priori, we expect CIIs with high physical
integration to have longer commercial lifespans,
as they are likely embedded in durable goods or
the processes that produce them, and thus subject
to slower obsolescence rates compared to purely
computer-based innovations that are not so resilient
to contemporary ‘winds of creative destruction’
(Schmalensee, 2000; Giarratana and Fosfuri, 2007).
This variable captures whether the impact of
pendency delays on innovation outcomes differs
for CIIs with high versus low hardware integration,
providing evidence on whether technologies
informed by or integrated with physical products and
processes exhibit greater resilience to pendencyrelated uncertainty.

4 We note that both groups typically rely on local patent attorneys to navigate the examination process, so familiarity with patenting procedures is
unlikely to play a large role in this regard.

**Complexity.** A field-level proxy for the density of
patent ‘thickets’ in each WIPO field. This variable
is constructed from X/Y search-report citations
by mapping blocking links between applicants
and then counting ‘triples’ of mutually blocking
firms within each technology area, as suggested
by Von Graevenitz et al. (2011). This is calculated
at the field-year level, wherein all citing patents
considered for the calculation were filed in the same
year at the EPO. The EPO is used because of the
temporally consistent and accessible assignment of
X/Y citations which, in addition to its prominence as
a patent office, should capture most of the biggest
patentees in each field (and thus the thickets that
exist between them). Higher complexity values
indicate more interdependent, coordination-intensive
innovation environments. This variable captures
cross-field differences in overlapping rights and
hold-up risk which may moderate the relationship
between pendency and outcomes. When a family
is categorised into multiple WIPO fields, we use the
mean complexity across these fields.

**Cycle speed.** A field-level measure of knowledge
turnover, operationalised as the median age of
patents cited by families in the analysis sample
(i.e., the time gap between the cited family’s
earliest filing and the citing family’s earliest filing),
aggregated to a typical lag for each WIPO field.
Because fast-cycle fields tend to react and cite
quickly, citation timing and related outcomes
can differ systematically by technology pace
independent of pendency. Further, longer pendency
may have a stronger effect on outcomes for
patents in a fast-moving field (compared to those
in slower fields), as unanticipated delays may led
to the applicant missing the (technological) boat.
As for complexity, when a family is categorised into
multiple WIPO fields, we use the mean cycle speed
across these fields.

**3.3.3** **Subsets**
When analysing the timing of follow-on innovation,
we must account for selection effects that arise
because certain groups, such as large firms,
systematically cite patents faster than others. Using
time to first citation as the dependent variable
means that the earliest citations disproportionately
come from these faster-moving groups, making
simple interaction terms inadequate for capturing
differences in citation timing across firm types.
To address this, we subset citations by the
characteristics of the citing firms before measuring
time to first citation. For example, to assess
pendency effects on small-firm citations, we exclude
all other citations and calculate time to first citation
only within that group. Given the limited number of
citations, we use a dichotomous classification (ingroup/out-group) for simplicity and statistical power.

16 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

###### 3.4 Econometric models and specifications

**3.4.1** **Patent lapse**
To analyse the relationship between pendency
and the likelihood of patent lapse, we use a Cox
proportional hazards model. This model estimates
the hazard rate of a patent lapsing—that is, the
instantaneous risk of non-renewal at each point
in time, conditional on survival up to that point.
This model allows us to account for right-censored
observations, such as patents that remain active
at the end of the observation window, and does
not assume a specific baseline hazard function.
This flexibility makes it well-suited to capturing the
timing of renewal decisions, which may vary across
industries and applicant types. We note that in
the Cox proportional hazards model, coefficients
indicate how covariates affect the risk of an event
occurring at any given time. A coefficient greater
than one suggests an increased risk of lapse,
while less than one indicates a decreased risk.
As such, a larger coefficient indicates a shorter
expected lifetime.

**3.4.2** **Commercialisation and follow-on**
**innovation probabilities**
For our binary outcome variables—specifically,
whether a patent is commercialised or cited—
we estimate logistic regression models. These
models estimate the odds that a given outcome
occurs, conditional on explanatory variables
such as pendency duration and cited applicant
characteristics.

**3.4.3** **Follow-on innovation timings**
To assess how pendency affects the timing of
follow-on innovation, we use an accelerated failuretime (AFT) model. Unlike the Cox model, which
focuses on hazard rates, the AFT model directly
models the expected duration until an event—in this
case, the time to first citation. The AFT framework
is particularly useful when the interest lies in how
covariates accelerate or decelerate the arrival of
citations. The model assumes a specific parametric
distribution for survival times (we use log-normal
for the same reasons discussed in (Higham et al.,
2024a), and estimates time ratios that describe how
different variables impact the timing of
citation events.

This identification is then refined through machine
learning models trained on examiner-labelled data,
ensuring that the final classification captures IP
Australia’s intended definition of CIIs. Non-CIIs
are then defined as patents that are not classified
as CIIs.

Citation data come from two sources. Standard
‘front-page’ citation relationships are drawn from
PATSTAT, while PatCit provides additional in-text
citation data extracted from the full text of USPTO
patents through 2020. All citation linkages are
de-duplicated at the DOCDB patent family level.
These in-text citations offer qualitatively different
insights from front-page citations and are valuable
for capturing complementary dimensions of followon innovation. Finally, we use the IPRoduct database
of virtual patent marks to identify commercialised
patents associated with any DOCDB family member
of an Australian patent. <sup>5</sup>

5 Available at www.iproduct.io.

for granted patents. Due to the conceptual and
empirical importance of the firm size variable for both
applicant and third-party outcomes, and the fact
that our disambiguated firm and inventor identifiers
are provided by the USPTO, analyses that require
this variable only consider patents that are filed at
the USPTO in addition to IP Australia; this subset
comprises 90% of all Australian patents (with those
excluded likely being the least valuable). As such,
the only times we consider patents without a US
equivalent are for cited patents in the inter-firm
citation regressions (where we only look at the size
of third parties). Finally, we also exclude patents
without a valid family identifier and those missing
essential event date information, which together
comprise about 0.1% of patents.

6 The existence of continuations and divisionals are captured by a dummy variable associated with the first filing.

18 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

The second forms our citation data and focuses on
patent-to-patent citations at the DOCDB family level.
This group includes all cited families with pre-grant
publication dates between 2005 and 2018 that have
at least one granted first filing at IP Australia. We
then conduct filtering based on applicant identifiers
in the USPTO and PATSTAT data, where the latter is
only used if a family has no U.S. equivalent. These
identifiers allow us to observe the location of patent
applicants (which is necessary to construct the
domestic status dummy for the core set described
above), which can then be used to identify intraand inter-firm citations. From the perspective of the
patent office, it is important to consider both the
impacts of policy and practice on both applicants
and—as the office is a government agency—local
non-applicant firms that may be impacted by these
policies. As such, intra-firm citations can capture
aspects of follow-on innovation for applicants, while
inter-firm citations are relevant when the follow-on
innovator is based in Australia. All such citations
must occur within ten years of the cited family’s first
publication, limiting truncation bias. <sup>7</sup> We exclude
citations within the same INPADOC family (which we
consider too definitionally broad for our purposes),
and temporally implausible citations (i.e., those made
before the cited publication date). <sup>8</sup>

###### 4.3 Additional controls and fixed effects

To account for confounding factors that may
influence the relationship between pendency and
innovation outcomes, we include a comprehensive
set of control variables and fixed effects. These
variables capture differences in applicant
characteristics, filing strategies, technological
domains, and temporal factors that could otherwise
bias our estimates.

**RFE direction:** A binary indicator for whether the
applicant was directed by IP Australia to file a
Request For Examination (RFE), capturing exogenous
variation in the timing of examination initiation.

**Priority-to-filing time:** The number of days between
the date of the priority filing, which may not
necessarily occur at IP Australia, and the Australian
filing date, controlling for variation in pre-filing
preparation time and international filing strategies.

**Geographic scope:** The number of jurisdictions in
which the same patent family has been filed, as a
proxy for expected market size or the perceived
value of a patent family.

**US equivalent:** A dummy variable indicating whether
a patent has a USPTO equivalent. This variable is
included instead of geographic scope for third-party
follow-on innovation analyses, as these variable are
highly correlated but the former is more conceptually
important—examiners and attorneys have a known
’home-bias’ for searching local prior art (Bacchiocchi
and Montobbio, 2010), and because we have to
condition on citing patents having a US equivalent,
this bias need to be controlled for.

7 We note that patents filed near the end of our sample do not have the full 10 years to attract a citation—filing-year fixed effects control for this
truncation bias.

8 DOCDB, or ‘simple’, patent families group all documents that share exactly the same set of priority filings, whereas INPADOC, or ‘extended’, families
also include documents indirectly linked via one or more shared priorities. As a result, DOCDB families tend to more tightly bound around a single
‘invention’, while INPADOC families are broader and can encompass a broad ‘technology’, in the parlance of the EPO (https://link.epo.org/web/
Patent_Families_at_the_EPO_en.pdf).)

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 19

**AU publication not first:** This variable is one if the
Australian pre-grant publication is not the family’s
first, and zero otherwise. This variable is only used
for third-party follow-on innovation analyses. Large
differences in this timing are rare, but even small
delays can introduce uncertainty with respect to a
firm’s intent to file locally.

**# Inventors:** The number of inventors on the cited
patent, used only for third-party follow-on innovation
analyses. A larger inventor team may signal higher
upfront R&D costs and thus a higher potential
value for the invention, which likely impacts citation
likelihood and speed.

**PCT route dummy:** A binary indicator for whether
the application entered IP Australia via the Patent
Cooperation Treaty (PCT) route, accounting for
differences in filing routes and associated timing.

**Expedited examination dummy:** A binary indicator
equal to one if the applicant requested fast-track
examination, capturing strategic acceleration
behaviour.

**University dummy:** A binary indicator identifying
whether the applicant is a university or other higher
education institution, controlling for differences in
mission and commercial orientation.

**Provisional dummy:** A binary indicator for whether
the application claims priority from an Australian
provisional filing, often associated with early-stage
or exploratory innovation and reflecting general
patenting strategy.

**Adverse reports:** Counts the number of adverse
reports received by the first Australian filing within
each patent family. These reports let the applicant
know that there are unresolved issues with the
application that need to be addressed before the
patent can be accepted, and their total number may
be more related to applicant strategy than patent
office strictness.

**Method of Manufacture (MoM) rejection:**
Dummy equal to one if the first Australian filing
in the family received a Method-of-Manufacture
(patentable subject matter) rejection/objection during
prosecution, and zero otherwise. Included to control
for eligibility-related examination friction that can be
correlated with longer pendency and downstream
outcomes in CII cases, independent of filing strategy
and other observables. Note that this rejection is
extremely rare for non-CII patents, and thus is
not included as a control for analyses looking at
these families.

**Pure software:** Pure software, or software ‘as
such’, are not patentable in several jurisdictions,
including the EPO. However, these are patentable
under certain conditions at IP Australia, which may
mean that some applicant will seek out protection
in Australia specifically for these inventions. As
such, these patent families may be slightly different
in character, both in terms technical and applicant
profiles, which we would like to control for. The
definition of pure software is the same as that
described in (Falk et al., 2024), implemented using
the IPC codes listed therein. To isolate the parts of
the pendency-outcome relationships that are driven
by pure software from those driven by CIIs that are
more accepted as patentable globally, we interact
this dummy with the pendency variables.

**Technology class fixed effects:** Fixed effects for the
WIPO subclass assigned to the patent (Schmoch,
2008), controlling for unobserved differences across
technology fields.

**Filing year fixed effects:** Fixed effects for the year of
initial filing, accounting for time trends and evolving
institutional, legal, or market conditions.

20 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

filing strategy and applicant characteristics that
display a complex set of relationships to innovation
outcomes. While these correlations are interesting
in isolation, the real and statistical entanglement of
these relationships render it difficult to interpret their
coefficients at face value, and thus, we refrain from
doing so.

The results for the baseline regressions and those
including interaction effects are split into multiple
tables. For CIIs, these results are displayed in Tables
3, and Tables 4 and 5, respectively; for non-CIIs
these tables are 6, and Tables 7 and 8, respectively.
Results for third-party follow-on innovation are
displayed graphically for simplicity of comparison.
The results for an unfiltered set of incoming citations
are displayed in Figures 1–4, while those filtered by
the size of the citing party are displayed in Figures
5–12.

interpreted as being causal, despite our best efforts
to ensure plausible exogeneity wherever possible.
However, we suggest that this work may serve as a
roadmap to investigate causal relationships in future
research.

9 The average grant rate at IP Australia for patents filed between 2004 and 2016 has hovered between 54-68%.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 21

###### 5.1 Pendency and applicant outcomes

**5.1.1** **Applicant vs. backlog vs. scrutiny delays**
Several baseline differences exist between
pendency delays for CIIs and non-CIIs with respect
to their relationship to innovation outcomes, as
seen when comparing Tables 3 and 6. We observe
that in the baseline, applicant-side delays hamper
the renewal prospects of both CIIs and non-CIIs,
but this relationship is about twice as strong for
CIIs. This evidence is consistent with the intuition
that industries in which CIIs are prevalent generally
progress faster—when an applicant in a fast-moving
industry intentionally waits as long as possible to
request examination, the resulting patent is unlikely
to be of high value. Backlog and scrutiny delays do
not have any relationship to risk of patent lapse for
either group, but such delays are usually shorter
than applicant delays and, therefore, unlikely to
impact renewal outcomes (which are observed at
longer-term horizons relative to the other outcomes
we consider).

At the same time, applicant-side delays and office
backlog are associated with a higher probability of
intra-firm follow-on innovation in both technology
groups. One explanation for this is project staging:
firms file an early application to secure a priority
date, then continue development while the
application remains pending. Longer applicant-side
prosecution and longer backlog both extend the
window in which the firm can generate improvement
and variant applications that cite back to the earlier
application. Because this mechanism reflects
portfolio management and the timing of R&D rather
than field-specific technical features, it can appear
similarly across technology groups.

We do not see relationships between
commercialisation probability and pendency delays
(of any kind), suggesting that the later stages of
product development are not particularly sensitive
to delays around the grant of the underlying
IP. However, we note that the probability of
commercialisation is significantly decreased by
adverse reports during prosecution—each additional
adverse report is associated with about a 10% lower
probability of commercialisation.

**5.1.2** **The role of firm size**
In general, firm size has a similar association with
innovation outcomes for CIIs and non-CIIs; for
both groups, larger firms see lower risk of lapse, a
higher likelihood of commercialisation, and higher
likelihood of intra-firm follow-on innovation.

Interaction effects, again, add significant nuance to
these results. For both CIIs and non-CIIs, we see that
applicant-side and backlog pendencies have strong
heterogeneous impacts on firms of different sizes:
large firms are both less likely to renew patents that
they delay themselves and more likely to renew
patents that experience backlog delays relative to
small firms (this latter finding can be more intuitively
interpreted as small firms being hit harder by
unexpected delays). A similar relationship for both
technology groups is found between backlog delays
and intra-firm follow-on innovation probability, with
such delays being associated with less follow-on
innovation within small firms. Finally, the relationship
between commercialisation probability and applicant
delays is only strongly moderated by firm size for
CIIs, which reveals that such delays are associated
with less commercialisation at small firms, an effect
that is mitigated or entirely overcome for large firms.
All of these findings are consistent with the idea that,
under the assumption that time is of the essence for
CIIs, patents with long applicant-side delays are not
important for large firms, while office-side delays
(and inferred impacts such as narrowed patent
scope) hit small firms much harder.

**5.1.3** **Outcomes for domestic firms**
Finally, we observe differences associated with
domestic (Australian) patents versus foreign.
Baseline analyses show that domestic patents
typically have a lower lapse risk, but we are much
less likely to observe commercialisation <sup>10</sup> or intrafirm follow-on innovation for this group, across both
CIIs and non-CIIs.

10 This finding is likely due to the nature of virtual patent marks rather than actual commercialisation probability, which may be less useful or wellknown to Australian firms.

22 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Pendency delays have little moderating influence
over the relationships between domestic status and
innovation outcomes, for either technology group,
and the effects we do see may be explained by the
strategy and decision-making at foreign firms rather
than that of domestic firms. For example, for nonCIIs, the lapse risk decreases slightly for patents
filed by foreign firm that they themselves delayed,
relative to domestic firms, suggesting that foreign
firms may simply require more time to prepare for
substantive examination in this foreign jurisdiction,
all else equal. The same effect is not seen for CII
patents, perhaps reflecting more urgency that
reduces this gap between foreign and domestic
firms for fast-moving technology.

Foreign-owned CIIs are more strongly negatively
associated with long office-side delays than
domestically owned CIIs, in terms of intra-firm
follow-on innovation. This is not an effect we would
naturally interpret as Australian prosecution delays
directly disrupting foreign firms’ R&D programmes.
A more plausible interpretation is selection on
underlying patentability and claim strength:
applications that face prolonged examination and
substantial narrowing in Australia may also be
weak (or become weak) in other jurisdictions, which
would dampen follow-on filings by the same firm
more generally. The fact that this pattern is stronger
for foreign filers likely reflects differences in what
foreign versus domestic firms tend to file in Australia
(even after controlling for technology class fixed
effects) rather than a jurisdiction-specific channel.

Finally, we note that the relationship between
commercialisation and domestic status appears
to be strongly moderated by pendency delays;
however, we are reticent to read into these results
due to the rarity of commercialisation events for
domestic firms.

**5.1.4** **The role of continuation practice**
A second moderating factor is whether the granted
patent serves as a ‘parent’ in a continuation chain.
In the baseline specifications, parent status is
associated with a higher probability of intra-firm
follow-on innovation in both CIIs and non-CIIs,
consistent with parent filings being embedded in
ongoing research programmes. Parent status is
also associated with a significantly lower risk of
lapse and a higher probability of commercialisation
for both groups, likely reflecting the higher level of
investment in the projects around the first filings that
comprise our sample, as indicated by the fact that
child applications exist.

When we add interactions between pendency
durations and parent status, a more nuanced
picture emerges, particularly for CIIs. For CIIs,
longer applicant-side pendency attenuates the high
probability of intra-firm follow-on innovation that
parent patents typically enjoy, consistent with the
idea that intentionally prolonged prosecution may
signal lower urgency or centrality for subsequent
R&D. We also find that the association between
delays and lapse risk differs sharply by parent status:
the relationship between both applicant-side and
backlog delays and lapse risk is substantially weaker
for parent patents than for non-parents. Taken
together, these patterns suggest that, for CIIs, long
delays are especially costly when a patent is not part
of an active continuation pathway, either because
prolonged applicant-side delay reflects low internal
priority, or because long backlog-related delays
prolongs uncertainty about final scope in ways that
are more consequential for peripheral filings.

For non-CIIs, by contrast, we find little evidence
that parent status meaningfully moderates the
relationship between pendency and subsequent
outcomes. The interaction terms are not statistically
significant, while the baseline associations
between parent status and lower lapse risk, higher
commercialisation, and higher intra-firm follow-on
innovation remain strong.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 23

**5.1.5** **The role of physical integration**
Physical integration (PI) refers to whether the
invention is integrated with, or reliant on, a tangible
component, as reflected in the citations made
by a patent to non-CIIs. One interesting baseline
result (see Tables 3 and 6) is that both CII and nonCII patents that cite only CII prior art see poorer
innovation outcomes across the board (higher risk of
lapse and lower probabilities of commercialisation
and intra-firm follow-on innovation); this result might
reflect the ephemeral nature or inherent riskiness
of less tangible inventions. That is, one possible
interpretation is that inventions with less physical
integration are higher-risk, lower average quality,
and face lower barriers to patenting, leading to the
above results. Once we add interactions between
integration and pendency, however, these effects
diverge slightly between non-CIIs and CIIs, as shown
in Tables 5 and 8. Most strikingly, CIIs no longer
show strong direct relationships between physical
integration and lapse risk or commercialisation, nor
do we see significant interactions with applicantside delays. Instead, it is entirely backlog pendency
that increases the risk of lapse of CIIs if they are
not integrated with hardware, or, conversely, lowers
the lapse risk of CIIs when they are integrated with
hardware. Relationships with commercialisation
outcomes drop out of significance entirely. The
same coefficients for non-CIIs suggest a similar (but
smaller) effect of this kind exists for these patents.

**5.1.6** **The role of technological complexity**
In general, technological complexity is negatively
associated with post-grant outcomes in the
baseline specifications. For CIIs, higher complexity
is associated with a substantially lower probability
of commercialisation and a lower probability of
intra-firm follow-on innovation, with no detectable
relationship to lapse risk. For non-CIIs, complexity is
again negatively associated with intra-firm follow-on
innovation, while showing no significant relationship
to lapse risk or commercialisation.

These baseline regressions include WIPO
technology class fixed effects, but because we
calculate complexity at the field-year level, the
results above reflect (relatively small) within-field
changes through the years and thus are very
conservative (these fixed effects mask any crossfield differences). We relax this conservative
restraint for regressions that include the interaction
effect, by removing these fixed effects altogether
and allowing field-level variation to be expressed
through complexity and cycle speed. However,
because complexity is a field-level measure, it is also
important to note that all results described in this
subsection pertain more to the nature of industries
than to individual patent families or firms.

In the technological-moderator interaction
specifications displayed in Table 5, the clearest
pattern for CIIs is that applicant-side pendency is
more strongly (positively) associated with intrafirm follow-on innovation in more complex fields,
implying that this kind of delay is more tightly linked
to intra-firm follow-on activity where the surrounding
patent landscape is denser. For non-CIIs, the only
significant moderation effect is that applicant-side
pendency is more strongly associated with lapse risk
in more complex fields, suggesting that these delays
are more likely to coincide with early abandonment
in more complex environments, at least relative to
the low average complexity of a non-CII field.

24 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

**5.1.7** **The role of cycle speed**
Cycle speed also shows meaningful baseline
relationships, but they differ by technology group.
For CIIs, higher cycle-speed values (i.e., older
cited prior art, indicating slower field turnover)
are associated with higher lapse risk and lower
commercialisation probabilities, with no detectable
baseline relationship to intra-firm follow-on
innovation. For non-CIIs, higher cycle-speed values
are associated with lower lapse risk and lower
commercialisation, but higher intra-firm follow-on
innovation. These results are difficult to interpret at
the patent level but, as for technological complexity,
cycle speed is a field-level variable and these
regressions capture only within-field variation
over time.

Once we omit technology fixed effects for the
interaction specifications, cycle speed more
meaningfully moderates how delays map into
outcomes for CIIs. Applicant-side pendency remains
associated with higher lapse risk overall, but this
association is weaker at higher cycle-speed values
(slower field turnover). Backlog pendency, by
contrast, be-comes more consequential as cycle
speed rises: it is more strongly associated with
lapse risk and shows stronger relationships with
both commercialisation and intra-firm follow-on
innovation, consistent with backlog delays being a
sharper sorting margin in slower-moving fields. For
non-CIIs, cycle speed primarily moderates lapse
risk through scrutiny delays (scrutiny pendency’s
relationship with lapse risk becomes less favourable
as cycle speed rises) and intra-firm follow-on
innovation through opposite-signed interactions for
applicant-side vs backlog delay.

**5.2** **Pendency and third-party follow-on**
**innovation**
Turning from applicants’ own outcomes to third-party
follow-on innovation, we observe distinct influences
of pendency on the probability and timing of forward
citations of various types.

We will first discuss all results related to thirdparty follow-on innovation, before moving onto
the timing of these citations. When we look at all
citations to CIIs and non-CIIs, we find that total
pendency duration tends to increase the probability
of receiving a citation, an effect that is driven by X/Y
citations that block the claims of third-party filings.

Significant nuance is revealed when pendency is
broken down by context. Applicant-side pendency
is associated with incoming X/Y citations for both
CIIs and non-CIIs; however, delays associated with
examiner scrutiny amplify these effects for CIIs
and not for non-CIIs. Longer backlog pendency,
in contrast, has no average impact on citations to
CIIs, but is associated with more direct follow-on
innovation (as indicated by competitive citations) for
non-CIIs. These patterns are consistent with the idea
that CIIs exist in fast-moving industries where there
is lots of overlapping patent claims being filed that
require additional patent office attention and block
each other without building on each other. This
situation would arise in a fast-moving environment
where building directly on the patents of one’s
competitors isn’t a good strategy—the technology
likely moves faster than the patent system. On the
other hand, non-CIIs, existing in slower-moving
fields, have the time to build directly on competitors’
inventions in a way that avoids overlap. In this
respect, it appears that increased scrutiny at the
patent office fosters a competitive innovation
ecosystem for non-CIIs, but is likely too slow to have
the same impact on CIIs-heavy industries.

Breaking these results down by the size of the citing
firm (i.e., the potentially impacted third parties),
we find that the relationships described above are
almost entirely driven by large firms. The impacts of
scrutiny-related delays are especially large for this
group.

Turning now to the timing of citations, non-CIIs
display a consistent pattern across all specifications:
applicant-side delays are associated with slower
X/Y citations, while scrutiny delays are associated
with faster X/Y citations. The former effect is driven
by large citing firms, while the latter has no obvious
relationship to firm size. This result and interpretation
are consistent with the idea that firms operating
outside of CII-heavy industries have the luxury
of time; time to observe examination outcomes
for their competitors’ patents and time to react
accordingly. When those competitors’ patents have
seen increased scrutiny, follow-on innovators can
more quickly move into those technological spaces;
it is important to note that the typical scrutiny delay
is much shorter than the shortened citation lag
observed here.

The timing of citations to CIIs, on the other
hand, displays a very different pattern. In the
aggregate, there does not appear to be any direct
links between total pendency and follow-on
innovation timing. However, upon separating delay
components, we see that long scrutiny pendency
accelerates competitive follow-on innovation. That
is, when grant is delayed by an examiner actively
examining the patent, entrance into that market by
third parties is accelerated. Further, we find that this
relationship is only present for citations from small
firms. This nuanced effect underscores the likely
interplay of thickets and rapid (and relatively flexible)
development cycles: when a clear gap is presented
through clarity of patent rights, it can quickly be
filled or ‘invented around’, and this subsequent
innovation is conducted by smaller and presumably
more agile firms. Finally, we see a small but
significant relationship between scrutiny pendency
and X/Y citations coming from large firms.

In Appendix A, we also consider the technological
field in which the follow-on innovation is taking place
(CII or non-CII). These results have been relegated
to the appendix as the smaller sample size renders
these findings less reliable. However, these results
indicate that the insignificant impact of delays on
the incidence of competitive citations is strongly
moderated by where the citation is coming from.

26 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

domains, such as software-driven applications or
embedded systems, where extended pendency
can bring competing advantages and drawbacks.
On one hand, longer pendency for CIIs can benefit
the applicant by allowing greater refinement of
claim scope in response to changing market or
technological conditions and by providing additional
time to secure financing. On the other hand, it
introduces extended uncertainty for rival firms,
which can delay or diminish follow-on R&D in the
same technological niches. By contrast, for nonCIIs—often in more established or slower-moving
fields—pendency appears to matter less acutely;
lengthy examination can still raise uncertainty,
but these applicants and their competitors are
sometimes less exposed to rapid obsolescence or
first-mover market pressures.

**6.1** **Highlighted results**
Several novel and unexpected insights emerge from
this work with respect to the relationship between
pendency delays and innovation outcomes in the
context of CIIs, and we highlight the main ones here.
First, we find that physical integration—whether
the invention is tied to a tangible component and
proxied by citations to non-CIIs—shapes innovation
outcomes: we observe that both computerimplemented (CII) and non-CII patents relying solely
on CII prior art exhibit weaker innovation metrics
overall. However, once we consider interactions
between physical integration and pendency, the
patterns for CIIs diverge. CII inventions lacking
physical integration are significantly disadvantaged
only by long office-side pendency—likely
stemming from stricter examiner scrutiny and
narrowed claims—while CII patents with physical
integration do not show a strong direct relationship
between physical integration and lapse risk or
commercialisation, nor do they exhibit notable
interactions with applicant delays.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 27

Parent status in a continuation chain also emerges
as an important moderating factor. In the baseline
results, both computer-implemented inventions
(CIIs) and non-CIIs with parent status show
an elevated probability of intra-firm follow-on
innovation, lower lapse risk, and higher likelihoods
of commercialisation, reflecting the vital role of
first filings in longer-term research programmes.
Once pendency duration is introduced into the
analysis, however, CIIs see lowered levels of followon innovation under extended applicant delays,
suggesting that intentionally prolonged prosecution
may signal that the delayed patent is a lower priority
for future development. For CIIs, both applicant- and
office-side delays also amplify the difference in
lapse risk between parent and non-parent patents,
with longer delays translating into longer-lived
parent patents and relatively shorter-lived nonparents. Non-CIIs, by contrast, generally retain
their strong baseline parent status effects largely
unchanged.

In the timing results, the clearest ‘wait and see’
pattern appears for non-CIIs: longer applicantside delay is associated with slower arrival of
technologically similar (including X/Y-type) follow-on
patents, consistent with competitors postponing
commitment until rights are clearer. For CIIs, by
contrast, we do not find robust evidence that
applicant-side pendency systematically delays
competitive follow-on conditional on followon occurring; instead, the strongest and most
consistent timing relationship is that more intensive
scrutiny (longer scrutiny pendency, typically only
a few weeks in calendar time) is associated with
earlier competitive entry, especially by small firms;
this is consistent with scrutiny clarifying or narrowing
scope and revealing workable invent-around
pathways.

###### 6.2 Policy implications

These findings imply that deferred examination
settings should treat calendar waiting time and
examination intensity as separate policy levers. For
CIIs, applicant-side delay is most clearly associated
with weaker private-value signals (i.e., higher lapse
risk, especially for small firms) and with patterns
consistent with internal project staging, while the
timing of third-party competitive entry is most
tightly linked to scrutiny intensity rather than total
time-in-process. This points to earlier directions to
request examination as a way to reduce prolonged
uncertainty where it is most costly, while recognising
that scrutiny can accelerate competitive entry by
clarifying the available technology space.

The heterogeneity results add nuance. The costs of
longer pendency are not evenly distributed: (i) small
firms appear more exposed to delay-related frictions
in CII contexts, while large firms are better able to
absorb or strategically leverage long pendency;
(ii) continuation-linked patents are less sensitive
to delay on key applicant outcomes than standalone filings, consistent with active development
programmes buffering uncertainty; and (iii) physically
integrated CIIs appear more resilient to office-side
delay than low-integration CIIs, consistent with
longer commercial lifecycles. At the field level,
complexity and cycle speed indicate where ‘time-toclarity’ and scope resolution are most consequential,
reinforcing the case for targeting policy attention
where technologies move fast and rights are more
entangled.

28 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

At a high level, our moderator evidence suggests
that technology cycle speed and field-level
complexity help explain where pendency maps
into outcomes differently, particularly for applicant
outcomes such as lapse risk, commercialisation, and
intra-firm follow-on. These moderators are intended
to capture when timeliness is especially valuable
and when rights are more entangled, and the
interaction results are broadly consistent with that
interpretation. Physical integration provides a more
concrete proxy for the embodiment of the invention,
and it is primarily backlog-related waiting time
(rather than applicant delay) that appears to interact
with this margin for CIIs.

Looking ahead, emerging developments in AIdriven CIIs, particularly those leveraging large
language models, raise critical questions about
subject-matter eligibility, patent scope, and the
speed at which patent law can adapt—indeed,
from a normative perspective, it often not clear
which class of IP such innovations should fall into
(Foss-Solbrekk, 2021). Further, this rapid progress
may outpace many examiners’ familiarity with the
technology and risk increasing inconsistency in
patentability decisions. Although patent offices are
updating their guidelines, <sup>11</sup> uncertainties remain
over the patentability of purely algorithmic vs.
embodied AI; policymakers should anticipate a rise
not only in ‘traditional’ CII filings, <sup>12</sup> but also in filings
with ‘hybrid’ claims that blur hardware-software
boundaries. In any case, it is clear that timely and
consistent examination for these applications will
be key to minimising strategic gaming of pendency
periods—actors will undoubtedly take advantage of
this uncertain legal environment for their own gain,
presumably at the detriment of other participants
in this emerging innovation ecosystem. Patent
pendency policy has the potential to be an effective
lever to mitigate the damage of such behaviour.

11 _E.g._, “2024 Guidance Update on Patent Subject Matter Eligibility, Including on Artificial Intelli-gence” (USPTO, 89 FR 58128, p58128–58138)

12 https://www.iam-media.com/review/the-patent-prosecution-review/2025/article/specialist-chapter-overcoming-patentability-challenges-computerimplemented-inventions-the-epo

_Department of Agriculture and Resource Economics, UC Berkeley, Job Market Paper,_ 2014.

T. H. Chan, A. Bharadwaj, and D. Varadarajan. Business method innovation in us manufacturing and trade.
_Manufacturing & Service Operations Management_, 25(1): 50–69, 2023.

S. Chung, A. Animesh, K. Han, and A. Pinsonneault. Software patents and firm value: A real options
perspective on the role of innovation orientation and environmental uncertainty. _Information Systems_
_Research_, 30(3):1073–1097, 2019.

I. M. Cockburn and M. J. MacGarvie. Patents, thickets and the financing of early-stage firms: Evidence from
the software industry. _Journal of Economics & Management Strategy_, 18(3):729–773, 2009.

D. Czarnitzki and A. A. Toole. Patent protection, market uncertainty, and R&D invest-ment. _The Review of_
_Economics and Statistics_, 93(1):147–159, 2011.

A. Dechezleprêtre, Y. Ménière, and M. Mohnen. International patent families: From application strategies to
statistical indicators. _Scientometrics_, 111:793–828, 2017.

M. Falk, S. Hegarty, T. Kollmann, A. Palangkaraya, and E. Webster. Computer implemented inventions: Patent
trends at IP Australia, EPO and USPTO. Technical report, IP Australia, 2024.

K. Foss-Solbrekk. Three routes to protecting AI systems and their algorithms under IP law: The good, the bad
and the ugly. _Journal of Intellectual Property Law & Practice_, 16(3):247–258, 2021.

30 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

J. S. Gans, D. H. Hsu, and S. Stern. The impact of uncertain intellectual property rights on the market for
ideas: Evidence from patent grant delays. _Management Science_, 54 (5):982–997, 2008.

M. S. Giarratana and A. Fosfuri. Product strategies and survival in Schumpeterian environments: Evidence
from the US security software industry. _Organization Studies_, 28(6):909–929, 2007.

S. J. Graham and D. C. Mowrey. Submarines in software? Continuations in US software patenting in the 1980s
and 1990s. _Economics of Innovation and New Technology_, 13 (5):443–456, 2004.

K. Grimm. Software technology in an automotive company-major challenges. In _25th International_
_Conference on Software Engineering, 2003. Proceedings_ ., pages 498–503. IEEE, 2003.

C. Haeussler, D. Harhoff, and E. Mueller. How patenting informs VC investors–the case of biotechnology.
_Research Policy_, 43(8):1286–1298, 2014.

B. H. Hall and M. MacGarvie. The private value of software patents. Research Policy, 39(7):994–1009, 2010.

D. Hegde and H. Luo. Patent publication and the market for ideas. _Management Science_, 64(2):652–672,
2018.

D. Heger and K. Hussinger. Implications of uncertain patent rights for German start-ups’ commercialisation
activities and access to external capital. _Industry and Innovation_, 24(7):753–773, 2017.

J. Henkel and F. Jell. Patent pending–why faster isn’t always better. _Available at SSRN 1738912_, 2010.

K. Higham and T. Yoshioka-Kobayashi. Patent citation generation at the triadic offices: Mechanisms and
implications for analysis. _Available at SSRN 4022851_, 2022.

K. Higham, E. Richardson, and G. de Rassenfosse. Patent pendency and follow-on innovation. _Available at_
_SSRN 5054980_, 2024a.

K. Higham, E. Richardson, and G. de Rassenfosse. Patent pendency and applicant innovation outcomes.
Technical report, Motu Economic and Public Policy Research, 2024b.

K. Higham, E. Richardson, and G. de Rassenfosse. Patent pendency: A literature review. Technical report,
Motu Economic and Public Policy Research, 2024c.

D. Jurek. Patents, innovation, and market entry. Journal of Open Innovation: Technol-ogy, Market, and
Complexity, 10(1):100246, 2024.

K. Kim, J. Lee, and A. Gopal. Soft but strong: Software-based innovation and product differentiation in the IT
hardware industry. MIS Quarterly, 46(2):1273–1294, 2022.

J. H. Kwon, H. D. Park, and S. Deng. When do firms trade patents? Organization Science, 33(3):1212–1231,
2022.

N. Lamberova and M. Ananyev. Patent protection and innovative entrepreneurship.
Available at SSRN 4739142, 2024.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 31

H. Lee, Y. S. Park, J. Na, and S.-P. Park. A rabbit hole to innovation land: An empirical examination of the Alice
decision. Computer Law & Security Review, 56:106103, 2025.

M. A. Lemley and S. Zyontz. Does Alice target patent trolls? Journal of Empirical Legal Studies, 18(1):47–89,
2021.

Y.-K. Lin and A. Rai. The scope of software patent protection in the digital age: Evidence from Alice.
Information Systems Research, 35(2):657–672, 2024.

D. G. Messerschmitt. Rethinking components: From hardware and software to systems.
Proceedings of the IEEE, 95(7):1473–1496, 2007.

A. S. Pakes. Patents as options: Some estimates of the value of holding European patent stocks.
Econometrica, 54(4):755–784, 1986.

A. Palangkaraya, P. H. Jensen, and E. Webster. Applicant behaviour in patent examination request lags.
Economics Letters, 101(3):243–245, 2008.

J. L. Poquiz. Measuring the depreciation of intangibles using search volume data. ESCoE Discussion Paper
2025-02, 2025.

F. Rentocchini. Sources and characteristics of software patents in the European union: Some empirical
considerations. Information Economics and Policy, 23(1):141–157, 2011.

E. Santarelli, J. Staccioli, and M. Vivarelli. Automation and related technologies: A mapping of the new
knowledge base. The Journal of Technology Transfer, 48(2):779–813, 2023.

R. Schmalensee. Antitrust issues in Schumpeterian industries. American Economic Re-view, 90(2):192–196,
2000.

U. Schmoch. Concept of a technology classification for country comparisons. Technical report, WIPO, 2008.

J. Teich. Hardware/software codesign: The past, the present, and predicting the future.
Proceedings of the IEEE, 100(Special Centennial Issue):1411–1430, 2012.

J. R. Thomas. Deferred examination of patent applications: implications for innovation policy. Technical report,
Washington, DC: Congressional Research Service, 2010.

N. van Zeebroeck and B. van Pottelsberghe. Filing strategies and patent value. Economics of Innovation and
New Technology, 20(6):539–561, 2011.

C. Verluise, G. Cristelli, K. Higham, and G. de Rassenfosse. The missing 15 percent of patent citations.
Available at SSRN 3754772, 2020.

G. Von Graevenitz, S. Wagner, and D. Harhoff. How to measure patent thickets—a novel approach. Economics
Letters, 111(1):6–9, 201

32 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Notes: Concordance between innovation outcomes, their associated regression models, covariates, fixed effects ( **FEs** ), subsets examined, and
citation types considered for follow-on innovation (FOI) measures (‘ **Cites** ’).

Other abbreviations: Comm.=commercialisation; prob.=probability; RFE=request for examination; PCT=Patent Cooperation Treaty; IPC=international
patent classification; PH=proportional hazards; AFT=accelerated failure time.

a For CII patent families only. b Excluded for technological moderator regressions.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 33

Notes: All summary stats computed before any filtering or normalisation.

a To minimise bias of right-truncation, survival times have been calculated for lapsed patents filed between 2004 and 2006.

b Inter-firm follow-on innovation (FOI) only considers citations from Australian firms.

c Controls included only for inter-firm follow-on innovation outcomes.

34 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Notes: Robust Standard errors in brackets below each coefficient. *p<0.1; **p<0.05; ***p<0.01 FOI=follow-on innovation.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 35

Notes: Robust Standard errors in brackets below each coefficient. *p<0.1; **p<0.05; ***p<0.01 FOI=follow-on innovation.

36 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Notes: Robust Standard errors in brackets below each coefficient. *p<0.1; **p<0.05; ***p<0.01 FOI=follow-on innovation.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 37

Robust Standard errors in brackets below each coefficient. *p<0.1; **p<0.05; ***p<0.01. FOI=follow-on innovation.

38 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Robust Standard errors in brackets below each coefficient. *p<0.1; **p<0.05; ***p<0.01. FOI=follow-on innovation.

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 39

Robust Standard errors in brackets below each coefficient. *p<0.1; **p<0.05; ***p<0.01. FOI=follow-on innovation.

40 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Figure 1 | Follow-on innovation probability: CIIs, all citations

**1.8**

**Effect**

**1.4**

**1**

**.6**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||***<br>***<br>***<br>***<br>*|***<br>***<br>***<br>***<br>*|***<br>***<br>***<br>***<br>*|***<br>***<br>***<br>***<br>*|***<br>**|***<br>**||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [4495] X/Y [1182] Competitive [150]

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.

Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure 2 | Follow-on innovation probability: Non-CIIs, all citations

**1.8**

**Effect**

**1.4**

**1**

**.6**

|Col1|**|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||***<br>***<br>***<br>***<br>|***<br>***<br>***<br>***<br>|***<br>***<br>***<br>***<br>|***<br>***<br>***<br>***<br>||||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [6421] X/Y [1942] Competitive [423]

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.

Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 41

Figure 3 | Follow-on innovation timing: CIIs, all citations

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||*|*|
||***|***|***|***|***|***|
||||||||
||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [4376] X/Y [1144] Competitive [147]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.

Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure 4 | Follow-on innovation timing: Non-CIIs, all citations

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
||**<br><br>**<br>**<br>**|**<br><br>**<br>**<br>**|**<br><br>**<br>**<br>**|*||||
||**|**|**|**|**|**||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [6247] X/Y [1886] Competitive [416]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

42 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Figure 5 | Follow-on innovation probability: CIIs, small citing firms

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|
|---|---|---|---|---|---|---|---|---|---|
|||||||||||
||**<br>***|**<br>***|**<br>***|**<br>***|||*|*||
|||||||||||
|||||||||||
|||||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [2629] X/Y [765] Competitive [96]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.

Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure 6 | Follow-on innovation probability: CIIs, large citing firms

**1.8**

**Effect**

**size**

**1.4**

**1**

**.6**

|Col1|***<br>***|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||***<br>***<br>***<br>**|***<br>***<br>***<br>**|***<br>***<br>***<br>**|||***<br>|***<br>|
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [2284] X/Y [446] Competitive [60]

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 43

Figure 7 | Follow-on innovation timing: CIIs, small citing firms

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
||**|**|**|**|**|**|
||||||||
||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [2551] X/Y [737] Competitive [95]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure 8 | Follow-on innovation timing: CIIs, large citing firms

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
||||||**<br>**|**<br>**||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [2233] X/Y [434] Competitive [58]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

44 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Figure 9 | Follow-on innovation probability: Non-CIIs, small citing firms

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
||***<br>**<br>***<br>***<br>|***<br>**<br>***<br>***<br>|***<br>**<br>***<br>***<br>|***<br>**<br>***<br>***<br>||||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [4385] X/Y [1279] Competitive [260]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.

Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure 10 | Follow-on innovation probability: Non-CIIs, large citing firms

**1.8**

**Effect**

**size**

**1.4**

**1**

**.6**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
||**<br>***<br>***<br>***<br>***|**<br>***<br>***<br>***<br>***|**<br>***<br>***<br>***<br>***|**<br>***<br>***<br>***<br>***|***|***|
||||||||
||||||||
||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [2516] X/Y [693] Competitive [196]

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 45

Figure 11 | Follow-on innovation timing: Non-CIIs, small citing firms

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
|||||*||||
||||||**|**|**|
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [4256] X/Y [1239] Competitive [255]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure 12 | Follow-on innovation timing: Non-CIIs, large citing firms

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
||**<br>***<br>**<br>**<br>**<br>**|**<br>***<br>**<br>**<br>**<br>**|**<br>***<br>**<br>**<br>**<br>**|||||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [2459] X/Y [676] Competitive [194]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

46 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

###### 8A Cross-field citations

The probability and timing of follow-on innovation is likely to be sensitive to the techno-logical distance
between the cited and citing patents. To test this in a very rudimentary way, we look at the probability and
timing of citations within and between CIIs and non-CIIs. However, because this splits both citing and cited
samples and thus significantly diminishes sample sizes, and also results in many graphs, we have included
these here in an appendix for reference purposes. The results of these analyses are shown in Figures
A1–A8.

Figure A1 | Follow-on innovation probability: Citations from CII to CIIs

**1.8**

|Col1|***|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||***<br>**<br>***<br>***<br><br>**|***<br>**<br>***<br>***<br><br>**|***<br>**<br>***<br>***<br><br>**|***<br>**<br>***<br>***<br><br>**|***<br>**<br>***<br>***<br><br>**|***<br>**<br>***<br>***<br><br>**||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [3285] X/Y [708] Competitive [75]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure A2 | Follow-on innovation probability: Citations from non-CII to CIIs

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||||||**|**|*|
||***<br>***<br>***<br>**<br>**<br>**|***<br>***<br>***<br>**<br>**<br>**|***<br>***<br>***<br>**<br>**<br>**||*|*|*|
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [1647] X/Y [527] Competitive [83]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 47

Figure A3 | Follow-on innovation timing: Citations from CII to CIIs

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||***|***|***|***||||
||||||**|**||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [3201] X/Y [684] Competitive [74]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure A4 | Follow-on innovation timing: Citations from non-CII to CIIs

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
||**|**|**|**|**|**|
||||||||
||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [1603] X/Y [510] Competitive [81]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

48 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS

Figure A5 | Follow-on innovation probability: Citations from CII to non-CIIs

**1.8**

|Col1|*|Col3|Col4|**|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
||***|***|***||||||
||***<br>***<br>***<br>**<br>|***<br>***<br>***<br>**<br>|***<br>***<br>***<br>**<br>|***<br>***<br>***<br>**<br>|||||
||||||||||
||||||||||
||||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [1339] X/Y [275] Competitive [79]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure A6 | Follow-on innovation probability: Citations from non-CIIs to non-CIIs

**1.8**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||***<br>***<br>***<br>**|***<br>***<br>***<br>**|***<br>***<br>***<br>**|***<br>***<br>***<br>**||||
|||||||||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [5526] X/Y [1692] Competitive [365]

**Effect**

**size**

**1.4**

**1**

**.6**

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS | 49

Figure A7 | Follow-on innovation timing: Citations from CII to non-CIIs

**1.8**

**Effect**

**size**

**1.4**

**1**

**.6**

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [1307] X/Y [265] Competitive [78]

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

Figure A8 | Follow-on innovation timing: Citations from non-CIIs to non-CIIs

**1.8**

**Effect**

**size**

**1.4**

**1**

**.6**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
||*<br>**<br>*<br>**<br>**<br>|*<br>**<br>*<br>**<br>**<br>|*<br>**<br>*<br>**<br>**<br>|*||||
||*|*|*|*|*|*||
|||||||||
|||||||||

**Total pendency** **Applicant side pendency** **Backlog pendency** **Scrunity pendency**

Any [5372] X/Y [1643] Competitive [358]

Notes: Numbers of citations observed for each regression are listed in parentheses within the legend. Effect size is that per year of delay.
Confidence intervals that extend beyond the range [0.5,2.0] have been truncated for clarity. *p<0.1; **p<0.05; ***p<0.01

50 | PATENT PENDENCY IN COMPUTER-IMPLEMENTED INVENTIONS
