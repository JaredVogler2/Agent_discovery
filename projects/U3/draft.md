# How many hires can two adjacent vacancy snapshots explain?

*Methods note for review. Potential venues include the Journal of Official Statistics and Survey Methodology. No submission or authorship decision.*

## Abstract

A monthly vacancy observation may precede some hires that month and others the next month. Treating the two comparisons separately lets one open position explain two fills. We bound the share of payroll additions tied to vacancy episodes absent at both adjacent observations, conditional on limits on unmatched hires and on timing. In an accounting model with unrestricted new openings, a cap on withdrawals can rule out a history yet never tightens the minimum when feasible. A second formula minimizes a share when its numerator and denominator respond jointly to uncertain demand. In revised US JOLTS levels for 2016–25, allowing up to 10% unmatched hires monthly and either adjacent snapshot for every hire, the shared capacity constraint raises the lower bound by at least five percentage points in three of 19 industries. Construction and arts retain bounds above 5% under a specified perturbation. Neither does so in 2022–25. The national aggregate alone yields zero. Unrestricted unmatched hiring eliminates identification.

## Question and prior evidence

The [US Bureau of Labor Statistics](https://www.bls.gov/opub/hom/jlt/concepts.htm) measures open positions on the last business day and payroll additions throughout the month. An already hired person awaiting a start does not leave a counted opening. Recalls after certain layoffs count toward hires even if no externally recruited position appeared. A hire can therefore be unmatched to an eligible opening, matched to an episode counted by a snapshot, or matched to an episode present at neither adjacent snapshot. We call only the third category hidden. It concerns visibility at two observations, without inferring that an employer concealed information or that an episode was short.

[Davis, Faberman and Haltiwanger](https://doi.org/10.1093/qje/qjt002) estimate vacancy flows and filling rates using an establishment model. Their [2009 working paper, pp. 27–30](https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2009/wp09-14.pdf) contrasts observed hiring at establishments with zero starting vacancies with a model of hiring from newly created openings. Its approximately 22% residual for 2001–06 admits both hires without vacancies and underreporting. Our unit is the position episode. A firm with positive stocks can still generate many hidden hires. A hire without any eligible episode cannot count as hidden. The question is what public stocks and flows alone require under specified allowances. This complements work on [JOLTS reweighting](https://www.nber.org/papers/w14137), without correcting reporting or sampling errors.

## Identification

Let month t have H_t hires, unmatched allowance u_t and adjacent stocks V_(t−1) and V_t. The last snapshot may support at most B_t late hires in its own month. A fill consumes one continuously eligible position. A subsequently reopened position is a new episode. New episodes can begin at any time. There are no constraints on the speed of matching. For the sharp model we permit immediate payroll entry upon filling and enough time after a snapshot for allowed late hires. Full access B_t=H_t is an enlarged model deliberately favorable to explaining hires. It relaxes literal calendar restrictions.

A simple case has one position at a shared middle observation, empty outer observations and one hire in each of two months. Each month separately could use the middle position. Together at least one hire needs a different episode. More generally write d_t=H_t−u_t. For a consecutive run [l,r], calculate

    D(l,r) = sum over t=l,...,r of (d_t−V_(t−1)) − min(B_r,V_r).

The minimum hidden count is the maximum sum of D over separated runs, allowing the empty selection. A two-state recurrence records whether the last month was selected. The separate baseline sums positive single-month deficits. If right access is zero, the recurrence reduces to left-stock subtraction. With access on either side it enforces every stock constraint jointly. A global unmatched limit U in addition to monthly caps requires taking the larger of the above answer and the no-unmatched answer minus U.

The [proof](proof.md) applies ordinary maximum flow to a consecutive-neighbor problem related to [Glover's convex bipartite matching](https://doi.org/10.1002/nav.3800140304). A withdrawal limit W_i on exits between snapshots i and i+1 requires at least max(0,V_i−V_(i+1)−W_i) fills from stock i. A first pass assigns these to the earliest eligible months to check feasibility. If feasible, augmenting to maximum flow preserves each stock's minimum incidence. Assign leftover hires to ephemeral episodes between snapshots. This realizes the lower bound. Without withdrawal limits the counting inequality also permits delayed payroll starts, assuming right assignments fit B_t. The exit test itself requires the stronger timing model.

## Data and design

We used the [December 2026 vintage](inputs/manifest.csv) of BLS JOLTS national unadjusted levels, converting thousands to persons. Each of 19 nonoverlapping industries and the separate total nonfarm series had 121 consecutive pairs from December 2015 to December 2025. The first stock initializes the 120-month comparison. The [primary protocol](protocol.md) fixed a 10% monthly cap on unmatched hiring, unrestricted withdrawals and access to either stock for every hire. It predicted at least three industries gaining five percentage points over separate comparisons and at least two retaining a 5% lower bound under level perturbations. All 19 enter both counts. These are descriptive criteria without statistical tests or independent sector-level inference.

The conservative perturbation allows each level to vary by ±10% plus 500 persons for display rounding. It divides a minimum count using low hires and high stocks by total high hires. The [follow-up](followup.md) registered after inspecting the primary period split examined omitted years and a sharp continuous alternative. Write A and B for hidden counts at low and high hires with high stocks, p for the fraction that must be matched, and Y for total high hires. The sharp share is

    A / (Y − (B−A)/p).

In fact the hidden count at total s is at least A and at least B−p(Y−s). Raising demand and augmenting visible matches from the low configuration preserves every existing month assignment count or improves it. Months initially unsatisfied cannot gain, since truncating other months back to their earlier demand caps would improve the initial optimum. Thus we can raise demand only where extra visible hires are possible, keeping exactly A hidden until the two bounds meet. [Proposition 2](proof.md) details the construction. These perturbations are scenarios, without a claim about joint survey error coverage.

## Results

![Separate and shared minimum shares for all industries alongside sharp stress bounds by period](bounds.png)

*Figure 1. Left, separate comparisons and shared stocks using published levels. Right, the continuous perturbation minimum for the two industries meeting the primary stress threshold. The omission calculation gives each block its own endpoints.*

| 2016–25 | Separate | Joint | Gain, points | Conservative stress | Sharp stress |
|---|---:|---:|---:|---:|---:|
| Construction | 0.86% | 15.14% | 14.28 | 5.19% | 5.83% |
| Arts, entertainment and recreation | 1.08% | 14.29% | 13.21 | 5.58% | 6.17% |
| Mining and logging | 0.29% | 5.79% | 5.51 | 1.35% | 1.42% |
| Total nonfarm, analyzed separately | 0% | 0% | 0 | 0% | 0% |

Both primary counts met their thresholds exactly. No other industry gained five points. The [full results](summary.csv) show why pooling can hide a constraint. For construction the nominal minimum is 6,730,200 of 44,461,000 estimated hires. The corresponding separate count is 382,900. Pooling all nonfarm stocks allows unused capacity elsewhere to explain every residual hire in the national calculation. It does not imply that these positions could substitute across industries.

Neither threshold had a single qualifying industry in the registered 2021–25 split. The follow-up removed 2020–21 and treated the remaining two blocks separately. Nominal gains were 14.20 points in construction and 14.32 in arts. Sharp stress shares were 6.07% and 6.72%. The prediction that fewer than two of these would retain 5% failed. The largest contrast is across the other years. From 2016–19 to 2022–25, sharp shares fell from 11.59% to 0.86% and from 14.46% to zero, respectively. No [industry-period](stress.csv) crossed 5% solely because of the denominator correction.

## Sensitivity and checks

The unmatched assumption is consequential. At 25% monthly the nominal minima in construction and arts fall to 5.90% and 6.38%. At 50% both vanish. With a single 10% allowance over the full window, employers may concentrate unmatched hires in months of high demand. The minima fall to 12.35% and 11.54%. To eliminate all hidden volume with a uniform monthly allowance, the most demanding runs require approximately 49.49% for construction (January–June 2017) and 49.43% for arts (April–July 2017). These are model breakpoints, not estimates of recall rates. The prior 22% residual cautions against reading a 10% cap as established fact.

With no right access, nominal minima rise to 17.85% and 18.69%. The [scenario grid](grid.csv) also allows right access only at weekend month ends as a calendar proxy. Under full timing 18 industries pass the zero-withdrawal feasibility check. Federal government fails it and the 10% withdrawal cap, then passes at 25%. With no right access only 14 pass at zero. Such failures can reveal incompatible assumptions about timing or measurement. They cannot identify actual withdrawal rates.

[Exhaustive integer searches](tiny.txt) checked over five million feasibility configurations through three months, including varied historical room. A [second enumeration](stress.txt) covered 16,065 small positive-demand boxes. Neither produced a counterexample. An [independent reviewer](review.md) used direct network flow for the primary endpoints and normalized linear programs for all 100 follow-up shares. Differences fit displayed precision. Both implementations use the same survey observations and therefore share their errors.

## Interpretation

The calculations quantify what adjacent snapshots can cover if each position supports only one fill. They cannot measure vacancy duration, distinguish delayed starts from rapid hiring, or locate an invisible episode. Changes in recruiting, recalls, composition, seasonal hiring, reporting or benchmarks can all affect the results. Public industry levels are revised estimates rather than linked events. The uncertainty box has no empirical calibration. Neither the pre/post contrast nor omission of particular years identifies a causal effect. The contrast between the decadal and later results, and disappearance under larger unmatched caps, limits direct inference about present hiring. A decisive external test would link recruitment episodes to actual payroll starts and estimate unmatched shares and delays by industry before applying these bounds.

[Search record and references](sources.md) · [Reproduction](README.md)
