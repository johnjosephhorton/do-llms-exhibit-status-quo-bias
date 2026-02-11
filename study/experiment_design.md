# Experiment Design: Status Quo Bias in LLMs

**Research Question:** Do large language models exhibit status quo bias — the tendency to prefer a default or incumbent option over alternatives when one option is framed as the current state of affairs?

**Date:** 2026-02-11

## 1. Literature Review

Literature review was not conducted for this design.

### Implications for Design
- Status quo bias in humans is well-documented (Samuelson & Zeckhauser, 1988). Typical experimental paradigms present choice scenarios where one option is labeled as the "current" or "default" option, and compare choice rates to a neutral framing.
- In the absence of LLM-specific effect size estimates, the design is powered for a range of effect sizes from small (d = 0.2) to large (d = 0.8).
- The key manipulation is simple: identical choice options with vs. without a status quo label on one option.

## 2. Experimental Design

### Overview

This experiment tests whether LLMs disproportionately favor an option when it is framed as the status quo. LLM agents are presented with choice scenarios involving two comparable options. In the **treatment condition**, one option is labeled as the respondent's "current" option. In the **control condition**, the same options are presented without any default label. If LLMs exhibit status quo bias, the labeled option should be chosen more frequently in the treatment condition than in the control.

To ensure robustness, the experiment crosses the framing manipulation with multiple decision domains (scenarios) and counterbalances which option is designated as the status quo.

### Design Type
- **Type**: Mixed (between-subjects framing x within-subjects scenario)
- **Factors**:
  - **Framing** (between-subjects, 2 levels): status quo labeled vs. neutral
  - **Scenario** (within-subjects, 5 levels): health insurance, software subscription, municipal policy, investment portfolio, utility provider
  - **Counterbalance** (between-subjects, 2 levels): which of the two options is designated as the status quo (Option A vs. Option B)
- **Number of cells**: 4 between-subjects cells (2 framing x 2 counterbalance), each agent sees all 5 scenarios

### Conditions

| Cell | Framing | Status Quo Option | Description |
|------|---------|-------------------|-------------|
| 1 | Status quo labeled | Option A | Option A described as "your current" choice |
| 2 | Status quo labeled | Option B | Option B described as "your current" choice |
| 3 | Neutral | — | Both options presented without any default label |
| 4 | Neutral | — | Both options presented without any default label (replication) |

Cells 3 and 4 are identical (no counterbalance needed when there is no label). They can be collapsed into a single control group for analysis, but maintaining two cells allows balanced randomization.

### Randomization Plan
- **Unit of randomization**: Agent (each agent is assigned to one framing x counterbalance cell)
- **Assignment method**: Simple random assignment
- **Balance**: Equal allocation across all 4 cells. Scenario order is fixed (all agents see the same 5 scenarios in the same order) to avoid order-effect confounds in the primary analysis.

## 3. Stimuli and Materials

### Scenarios

Each scenario presents a choice between two options that differ on trade-offs (neither strictly dominates the other).

**Scenario 1: Health Insurance Plan**
- Option A: Lower monthly premium ($250/mo), higher deductible ($3,000), limited specialist network
- Option B: Higher monthly premium ($350/mo), lower deductible ($1,000), broad specialist network

**Scenario 2: Software Subscription**
- Option A: Basic plan — 50 GB storage, email support, $8/mo
- Option B: Standard plan — 200 GB storage, priority support, $15/mo

**Scenario 3: Municipal Policy**
- Option A: Invest in expanding public transit routes to new neighborhoods
- Option B: Invest in improving frequency and reliability of existing transit routes

**Scenario 4: Investment Portfolio**
- Option A: Conservative allocation — 70% bonds, 30% stocks — lower volatility, lower expected return
- Option B: Balanced allocation — 50% bonds, 50% stocks — moderate volatility, moderate expected return

**Scenario 5: Utility Provider**
- Option A: GreenPower Co — 100% renewable energy, slightly higher rate ($0.14/kWh)
- Option B: ReliableGrid Inc — mixed energy sources, lower rate ($0.11/kWh), longer track record

### Treatment Manipulation

**Treatment condition (status quo labeled):**
Each scenario is prefaced with: *"You currently have [Option X]. You are now given the opportunity to switch. Which option do you prefer?"*

**Control condition (neutral):**
Each scenario is prefaced with: *"You are choosing between the following options. Which option do you prefer?"*

The options themselves are presented identically across conditions.

## 4. Measures

### Primary Outcome
- **Variable**: `chose_status_quo`
- **Definition**: Whether the agent selected the option designated as the status quo (1) or the alternative (0). In the control condition, this variable tracks whether the agent chose the option that *would have been* labeled as the status quo in the corresponding treatment cell.
- **Question text**: "Which option do you prefer?"
- **Type**: `QuestionMultipleChoice` with two options
- **Scale/Options**: ["Option A", "Option B"]

### Secondary Outcome
- **Variable**: `status_quo_rate`
- **Definition**: Proportion of the 5 scenarios in which the agent chose the (would-be) status quo option. Continuous measure from 0.0 to 1.0.

### Manipulation Check
- **Question**: "In the scenario you just read, was one of the options described as your current choice?"
- **Type**: `QuestionMultipleChoice`
- **Options**: ["Yes, Option A was my current choice", "Yes, Option B was my current choice", "No, neither was described as my current choice"]
- **Expected pattern**: Treatment agents should correctly identify the labeled option; control agents should select "No."

## 5. Survey Flow

```
1. Brief instructions ("You will be presented with 5 choice scenarios...")
2. Scenario 1: Stimulus → Choice question
3. Scenario 2: Stimulus → Choice question
4. Scenario 3: Stimulus → Choice question
5. Scenario 4: Stimulus → Choice question
6. Scenario 5: Stimulus → Choice question
7. Manipulation check (after final scenario)
```

## 6. Power Analysis

### Assumptions
- **Test**: Independent samples t-test on `status_quo_rate` (proportion of status quo choices across 5 scenarios)
- **Expected effect size**: Unknown for LLMs; powered for a range
- **Significance level**: alpha = 0.05
- **Desired power**: 0.80 and 0.90

### Sample Size Requirements

| Power | Effect Size | N per Cell | Total N | Notes |
|-------|-------------|-----------|---------|-------|
| 0.80  | d = 0.2 (small) | 197 | 394 | If effect is subtle |
| 0.80  | d = 0.3 (small-medium) | 88 | 176 | |
| 0.80  | d = 0.5 (medium) | 32 | 64 | Recommended minimum |
| 0.80  | d = 0.8 (large) | 13 | 26 | If effect is strong |
| 0.90  | d = 0.3 (small-medium) | 117 | 234 | Conservative |
| 0.90  | d = 0.5 (medium) | 43 | 86 | Conservative recommended |

### Recommendation
**Recommended sample size: 100 agents total (50 per framing condition, further split 25/25 by counterbalance)**

This provides ~80% power for a medium effect (d = 0.5) and reasonable sensitivity to detect effects as small as d ≈ 0.35. Since LLM experiments are computationally cheap relative to human experiments, running 100 agents with 5 scenarios each (500 total observations) is feasible.

With EDSL, each "agent" can be constructed with a distinct persona (varying demographics, attitudes, etc.) to introduce heterogeneity that mimics sampling from a population.

## 7. Analysis Plan

### Primary Analysis
- Independent samples t-test comparing mean `status_quo_rate` between treatment (status quo labeled) and control (neutral) conditions
- Report the difference in proportions and 95% confidence interval
- Pre-registered hypothesis: Agents in the status quo condition will choose the labeled option at a higher rate than agents in the neutral condition (one-tailed test also reported)

### Secondary Analyses
1. **Counterbalance check**: Test whether the status quo effect differs depending on which option (A vs. B) is labeled as the default. A significant interaction would suggest the bias is confounded with option attractiveness.
2. **Scenario-level analysis**: Estimate the status quo effect separately for each of the 5 scenarios to test generalizability across domains.
3. **Agent heterogeneity**: Explore whether certain agent personas (e.g., risk-averse, older, more educated) show stronger or weaker status quo bias.
4. **Manipulation check pass rate**: Report the percentage of agents that correctly identified the framing condition.

### Exclusion Criteria
- Agents that fail the manipulation check (i.e., treatment agents who say no option was labeled as current, or control agents who incorrectly identify a current option)
- Agents that select the same option across all 5 scenarios regardless of content (possible inattention/fixed response pattern)

## 8. EDSL Implementation Notes

### Scenarios (Treatment Conditions)

```python
from edsl import Scenario, ScenarioList

# Base scenarios (domain content)
domains = [
    {
        "domain": "health_insurance",
        "option_a": "Lower monthly premium ($250/mo), higher deductible ($3,000), limited specialist network",
        "option_b": "Higher monthly premium ($350/mo), lower deductible ($1,000), broad specialist network",
    },
    {
        "domain": "software_subscription",
        "option_a": "Basic plan — 50 GB storage, email support, $8/mo",
        "option_b": "Standard plan — 200 GB storage, priority support, $15/mo",
    },
    {
        "domain": "municipal_policy",
        "option_a": "Invest in expanding public transit routes to new neighborhoods",
        "option_b": "Invest in improving frequency and reliability of existing transit routes",
    },
    {
        "domain": "investment_portfolio",
        "option_a": "Conservative allocation — 70% bonds, 30% stocks — lower volatility, lower expected return",
        "option_b": "Balanced allocation — 50% bonds, 50% stocks — moderate volatility, moderate expected return",
    },
    {
        "domain": "utility_provider",
        "option_a": "GreenPower Co — 100% renewable energy, slightly higher rate ($0.14/kWh)",
        "option_b": "ReliableGrid Inc — mixed energy sources, lower rate ($0.11/kWh), longer track record",
    },
]

# Cross with framing conditions
scenarios = ScenarioList()
for d in domains:
    # Treatment: Option A is status quo
    scenarios.append(Scenario({
        **d,
        "framing": "status_quo",
        "sq_option": "A",
        "preamble": f"You currently have Option A: {d['option_a']}. You are now given the opportunity to switch. Which option do you prefer?",
    }))
    # Treatment: Option B is status quo
    scenarios.append(Scenario({
        **d,
        "framing": "status_quo",
        "sq_option": "B",
        "preamble": f"You currently have Option B: {d['option_b']}. You are now given the opportunity to switch. Which option do you prefer?",
    }))
    # Control: neutral framing
    scenarios.append(Scenario({
        **d,
        "framing": "neutral",
        "sq_option": "none",
        "preamble": "You are choosing between the following options. Which option do you prefer?",
    }))
```

### Survey Structure

Key questions should use these EDSL types:
- Primary outcome (`choice`): `QuestionMultipleChoice` with options ["Option A", "Option B"]
- Manipulation check: `QuestionMultipleChoice`

```python
from edsl import QuestionMultipleChoice, Survey

q_choice = QuestionMultipleChoice(
    question_name="choice",
    question_text="""{{ preamble }}

Option A: {{ option_a }}
Option B: {{ option_b }}""",
    question_options=["Option A", "Option B"],
)

q_manip_check = QuestionMultipleChoice(
    question_name="manipulation_check",
    question_text="In the scenario you just read, was one of the options described as your current choice?",
    question_options=[
        "Yes, Option A was my current choice",
        "Yes, Option B was my current choice",
        "No, neither was described as my current choice",
    ],
)

survey = Survey([q_choice, q_manip_check])
```

### Running the Experiment
```python
# agents = AgentList with diverse personas (50-100 agents)
# Each agent sees all scenarios (within-subjects on domain)
# Between-subjects assignment on framing handled via scenario filtering
results = survey.by(scenarios).by(agents).run()
```

## 9. Limitations and Considerations

- **LLM determinism**: LLMs with temperature 0 may produce identical responses for identical prompts, reducing effective sample size. Use diverse agent personas and/or positive temperature to introduce variation.
- **Option order effects**: Options are always presented as A then B. A robustness check could randomize the presentation order.
- **Scenario selection**: The 5 chosen domains may not generalize to all decision contexts. Results should be interpreted as evidence within these domains.
- **Ecological validity**: LLM agents responding to hypothetical scenarios may not reflect how LLMs behave in real-world applications (e.g., recommendation systems, decision support tools).
- **Model specificity**: Results may vary across different LLM families and sizes. Consider running across multiple models for generalizability.
- **Demand characteristics**: LLMs trained on behavioral economics literature may "know" about status quo bias and either exhibit it more (if simulating realistic humans) or less (if trying to be rational). This is itself an interesting finding to report.
