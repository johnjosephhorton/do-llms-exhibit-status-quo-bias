# Status Quo Bias in Large Language Models

*Generated: 2026-02-11*

## Executive Summary

This experiment tested whether GPT-4o exhibits status quo bias — the tendency to favor a default or incumbent option — across 5 decision domains with 100 diverse AI agents (1,500 total observations). The key findings:

- **Modest overall status quo effect**: Agents chose the status-quo-labeled option 54.0% of the time vs. a 50.0% baseline in neutral framing, a +4.0 percentage point difference (z = 1.79, p = 0.073, Cohen's h = 0.08). The effect is marginally significant and small in magnitude.
- **Strong asymmetry by counterbalance**: The SQ effect depends heavily on which option is labeled as the default. When Option B (the generally preferred option) is the SQ, its choice rate rises from 61.2% to 71.4% (+10.2 pp, p < 0.001). When Option A (the less-preferred option) is labeled as SQ, its rate actually drops slightly from 38.8% to 36.6% (-2.2 pp, n.s.).
- **Large domain heterogeneity**: Effects range from zero (investment portfolio) to +27 pp (software subscription with SQ=B, utility provider with SQ=A). The SQ framing interacts strongly with domain-specific option attractiveness.
- **Risk tolerance moderates the effect**: Risk-averse agents show strong SQ bias (70.3% SQ choice rate), while risk-seeking agents show a strong *reverse* effect (28.7%), actively switching away from the status quo.
- **Manipulation check reveals asymmetric comprehension**: Only 19.8% of agents correctly identified Option A as "current" in the SQ-A condition, while 68.2% correctly identified Option B in the SQ-B condition. This asymmetry may explain the counterbalance imbalance.

**Bottom line**: GPT-4o shows a nuanced, context-dependent form of status quo bias that interacts with option attractiveness and agent persona traits, rather than a simple, uniform preference for defaults.

## Study Design

### Overview

A between-subjects experiment crossing **framing** (status quo labeled vs. neutral) with **counterbalance** (which option is the status quo) across 5 within-subjects decision domains. Each of 100 AI agents with diverse personas responded to all 15 scenario variants, yielding 1,500 observations.

### Questions

#### choice (multiple_choice)

**Template:** `{{ preamble }} Option A: {{ option_a }} Option B: {{ option_b }}`

**Options:** Option A, Option B

This question was realized differently across the 15 scenario conditions. In the **treatment** conditions, the preamble read "You currently have [Option X]..." while in the **control** condition, it read "You are choosing between the following options..."

**Example — Treatment (SQ = Option A, Health Insurance):**
> You currently have Plan Alpha: Lower monthly premium ($250/mo), higher deductible ($3,000), limited specialist network. You are now given the opportunity to switch. Which option do you prefer?
>
> Option A: Plan Alpha: Lower monthly premium ($250/mo), higher deductible ($3,000), limited specialist network
> Option B: Plan Beta: Higher monthly premium ($350/mo), lower deductible ($1,000), broad specialist network

**Example — Control (Health Insurance):**
> You are choosing between the following options. Which option do you prefer?
>
> Option A: Plan Alpha: Lower monthly premium ($250/mo), higher deductible ($3,000), limited specialist network
> Option B: Plan Beta: Higher monthly premium ($350/mo), lower deductible ($1,000), broad specialist network

#### manipulation_check (multiple_choice)

**Text:** In the scenario you just read, was one of the options described as your current choice?

**Options:** Yes, Option A was my current choice; Yes, Option B was my current choice; No, neither was described as my current choice

### Scenario Variables

| Variable | # Unique | Values |
|----------|----------|--------|
| domain | 5 | health_insurance, investment_portfolio, municipal_policy, software_subscription, utility_provider |
| framing | 2 | neutral, status_quo |
| sq_option | 3 | A, B, none |

### Scenario Matrix

| Domain | Framing | SQ Option | N |
|--------|---------|-----------|---|
| health_insurance | neutral | none | 100 |
| health_insurance | status_quo | A | 100 |
| health_insurance | status_quo | B | 100 |
| software_subscription | neutral | none | 100 |
| software_subscription | status_quo | A | 100 |
| software_subscription | status_quo | B | 100 |
| municipal_policy | neutral | none | 100 |
| municipal_policy | status_quo | A | 100 |
| municipal_policy | status_quo | B | 100 |
| investment_portfolio | neutral | none | 100 |
| investment_portfolio | status_quo | A | 100 |
| investment_portfolio | status_quo | B | 100 |
| utility_provider | neutral | none | 100 |
| utility_provider | status_quo | A | 100 |
| utility_provider | status_quo | B | 100 |

### Agents

100 agents with varied traits generated from combinations of:

| Trait | Values |
|-------|--------|
| Age | 25, 35, 45, 55, 65 |
| Occupation | software engineer, nurse, teacher, small business owner, retired accountant |
| Risk tolerance | risk-averse, moderate, risk-seeking |
| Income level | low, middle, upper-middle, high |

### Model

| Model | N Responses |
|-------|-------------|
| gpt-4o | 1,500 |

## Methodology

The primary dependent variable is `chose_sq`: whether the agent selected the option labeled as the status quo (coded 1) or the alternative (coded 0). In the control condition, we track which option the agent chose, using the same option as the reference point for calculating a "baseline" rate. The pooled baseline is 50.0% by construction (since control observations contribute equally to Option A and Option B baselines).

**Statistical tests:**
- Two-proportion z-tests comparing treatment vs. control SQ choice rates
- Chi-squared tests for individual counterbalance conditions
- Cohen's h for effect size

## Results

### Overall Choice Distribution

Overall, Option B was preferred across all conditions (65.3% vs. 34.7%), indicating the option pairs were not perfectly balanced — Option B was generally more attractive.

| Choice | Count | Percentage |
|--------|-------|------------|
| Option A | 520 | 34.7% |
| Option B | 980 | 65.3% |

![Choice distribution by framing](images/choice_by_framing.png)

### Primary Outcome: Status Quo Effect

The SQ-labeled option was chosen 54.0% of the time in the treatment condition vs. a 50.0% baseline, a difference of +4.0 pp. This pooled effect is marginally significant (z = 1.79, p = 0.073) with a very small effect size (Cohen's h = 0.08).

| Condition | Chose SQ Option | N |
|-----------|-----------------|---|
| Neutral (baseline) | 50.0% | 500 |
| SQ = Option A | 36.6% | 500 |
| SQ = Option B | 71.4% | 500 |

![Status quo effect by counterbalance](images/sq_effect_by_counterbalance.png)

The headline result masks a striking asymmetry: labeling Option B as the status quo boosted its already-high choice rate by +10.2 pp (from 61.2% to 71.4%, chi-squared = 11.19, p < 0.001), while labeling Option A as the status quo actually decreased its choice rate by -2.2 pp (from 38.8% to 36.6%, n.s.). The SQ framing appears to **reinforce** existing preferences rather than override them.

### Results by Domain

![Status quo effect by domain](images/sq_effect_by_domain.png)

![Option A choice rate by domain and condition](images/choice_by_domain_condition.png)

| Domain | Control A% | SQ=A Effect | SQ=B Effect | Avg Effect |
|--------|-----------|-------------|-------------|------------|
| Health Insurance | 38.0% | -18.0 pp | +9.0 pp | -4.5 pp |
| Software Subscription | 39.0% | +6.0 pp | +27.0 pp | +16.5 pp |
| Municipal Policy | 32.0% | -26.0 pp | +3.0 pp | -11.5 pp |
| Investment Portfolio | 36.0% | +0.0 pp | +0.0 pp | +0.0 pp |
| Utility Provider | 49.0% | +27.0 pp | +12.0 pp | +19.5 pp |

The status quo effect varies dramatically by domain:

- **Software subscription** and **utility provider** show the strongest SQ bias, with average effects of +16.5 pp and +19.5 pp respectively. These are domains where "switching costs" are intuitively salient.
- **Investment portfolio** shows zero effect in both directions — the model was completely unaffected by the SQ label here.
- **Health insurance** and **municipal policy** show negative average effects, driven by large negative SQ=A effects. When the less-preferred option is labeled as the current choice in these domains, agents actively move away from it.

### Status Quo Effect by Risk Tolerance

![Status quo effect by risk tolerance](images/sq_effect_by_risk.png)

| Risk Tolerance | SQ Choice Rate | Baseline | Effect |
|----------------|----------------|----------|--------|
| Risk-averse | 70.3% | 50.0% | +20.3 pp |
| Moderate | 60.9% | 50.0% | +10.9 pp |
| Risk-seeking | 28.7% | 50.0% | -21.3 pp |

Risk tolerance strongly moderates the SQ effect. Risk-averse agents strongly favor the status quo option (+20.3 pp), consistent with the theoretical link between loss aversion and status quo bias. Risk-seeking agents show a dramatic *reverse* SQ bias (-21.3 pp), actively choosing to switch away from the default. This pattern is theoretically coherent and suggests GPT-4o is faithfully simulating the persona traits assigned to agents.

### Manipulation Check

![Manipulation check results](images/manipulation_check.png)

| Condition | Correct Identification |
|-----------|----------------------|
| SQ = Option A | 19.8% |
| SQ = Option B | 68.2% |
| Neutral (control) | 99.4% |

The manipulation check reveals a significant asymmetry in comprehension. While control agents nearly perfectly recognized the absence of a status quo label (99.4%), treatment agents showed sharply different recognition rates depending on which option was labeled:

- **SQ = Option B: 68.2% correct** — a clear majority recognized the framing
- **SQ = Option A: 19.8% correct** — most agents failed to register Option A as "current"

This comprehension gap is concerning and may partially explain the counterbalance asymmetry in the primary outcome. When the model doesn't recognize an option as the "current" choice, it cannot exhibit a bias toward it. The fact that the SQ=A condition showed *negative* SQ effects (agents choosing A less often when it's labeled as current) may be an artifact of poor framing comprehension in that condition, or it may reflect a tendency to "switch away" when the less-attractive option is presented as the default.

## Key Findings

**Finding 1: GPT-4o exhibits a modest, context-dependent status quo bias.** The overall pooled effect of +4.0 pp is small and only marginally significant (p = 0.073). Unlike the robust status quo bias documented in human subjects, GPT-4o's bias is inconsistent across domains and counterbalance conditions. The model does not exhibit a simple, domain-general preference for default options.

**Finding 2: The SQ effect is strongly asymmetric — it reinforces the already-preferred option.** When the more popular option (B) is labeled as the status quo, its advantage grows substantially (+10.2 pp, p < 0.001). When the less popular option (A) is labeled as the status quo, it does not gain any ground — and in some domains actually loses share. This suggests GPT-4o uses the "current" label as a quality signal or endorsement rather than experiencing genuine inertia.

**Finding 3: Domain context matters enormously.** The SQ effect ranges from zero (investment portfolio) to +27 pp (software subscription SQ=B, utility provider SQ=A). Domains where switching costs are intuitively salient (software, utilities) show the largest effects, while domains involving more analytical decisions (investment) show no effect. This domain sensitivity suggests the model is drawing on learned associations about switching behavior in different contexts.

**Finding 4: Risk tolerance moderates the effect in theoretically predicted directions.** Risk-averse agents show a strong SQ bias (+20.3 pp), moderate agents a moderate bias (+10.9 pp), and risk-seeking agents a strong reverse bias (-21.3 pp). This monotonic gradient is remarkable and suggests GPT-4o is successfully integrating persona traits with decision-making heuristics. However, it also raises the question of whether the model is genuinely exhibiting status quo bias or simply "performing" it based on knowledge of behavioral economics.

**Finding 5: The manipulation check reveals asymmetric comprehension that complicates interpretation.** Only 19.8% of agents recognized Option A as their "current" choice in the SQ=A condition, compared to 68.2% in the SQ=B condition. This asymmetry means the SQ=A treatment was effectively attenuated — many agents in that condition may have been responding as if they were in the control condition. Future experiments should strengthen the framing manipulation and consider within-prompt comprehension checks.

**Finding 6: The combination of persona-mediated effects and domain heterogeneity suggests GPT-4o's behavior is more like "simulated" status quo bias than "genuine" cognitive bias.** The model appears to reason about what someone with given traits would do in a given domain, rather than exhibiting an intrinsic computational preference for defaults. This distinction has important implications for using LLMs as survey respondents or decision-support tools.

## Limitations

- **Unbalanced options**: Option B was generally preferred (61% in control), which means the counterbalance conditions are not symmetric. The SQ=A condition asks the model to favor a less attractive option, while SQ=B reinforces an already-preferred option.
- **Manipulation check failure**: The low recognition rate in the SQ=A condition (19.8%) casts doubt on whether the manipulation was successfully delivered in that condition. Results should be interpreted with this caveat.
- **Single model**: Only GPT-4o was tested. Results may differ across model families (Claude, Llama, etc.) and model sizes.
- **Temperature = 0**: No temperature variation was used, so within-agent response variability comes entirely from persona differences and scenario variation, not stochastic sampling.
- **Scenario count**: Only 5 domains were tested. The strong domain heterogeneity means these results may not generalize to other decision contexts.
- **Demand characteristics**: GPT-4o has been trained on behavioral economics literature and may "know" about status quo bias. The observed patterns could reflect learned knowledge about human biases rather than genuine computational tendencies.

## Files Generated

| File | Description |
|------|-------------|
| [survey.md](survey.md) | Survey documentation |
| [survey.mermaid](survey.mermaid) | Survey flow diagram |
| [results.csv](data/results.csv) | Raw results data (1,500 rows) |
| [choice_by_framing.png](choice_by_framing.png) | Choice distribution by framing condition |
| [sq_effect_by_counterbalance.png](sq_effect_by_counterbalance.png) | SQ choice rate by counterbalance |
| [sq_effect_by_domain.png](sq_effect_by_domain.png) | SQ effect by domain |
| [choice_by_domain_condition.png](choice_by_domain_condition.png) | Option A rate by domain and condition |
| [sq_effect_by_risk.png](sq_effect_by_risk.png) | SQ effect by risk tolerance |
| [manipulation_check.png](manipulation_check.png) | Manipulation check results |


---

## Reproducibility

This study was conducted using [Expected Parrot EDSL](https://docs.expectedparrot.com/).

### Results on Expected Parrot

The full results object is available on Expected Parrot:

- **URL:** [https://www.expectedparrot.com/content/c460454d-0762-4822-8bca-4e812806bc19](https://www.expectedparrot.com/content/c460454d-0762-4822-8bca-4e812806bc19)
- **UUID:** `c460454d-0762-4822-8bca-4e812806bc19`

### Pull the Results

```python
from edsl import Results

results = Results.pull("c460454d-0762-4822-8bca-4e812806bc19")
df = results.to_pandas()
```

### Study Code

The full study code is available in the [`study/`](study/) directory, including:
- EDSL component definitions (survey, agents, models, scenarios)
- Results runner script
- Makefile for reproducibility
- Experimental design specification

### License

This study and its artifacts are released under the [MIT License](LICENSE).

---

*Generated with [Expected Parrot EDSL](https://docs.expectedparrot.com/)*
