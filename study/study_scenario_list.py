"""Scenarios for the status quo bias experiment.

5 decision domains x 3 framing conditions = 15 scenarios.
Framing conditions:
  - status_quo with sq_option=A (Option A labeled as "your current" choice)
  - status_quo with sq_option=B (Option B labeled as "your current" choice)
  - neutral (no default label)
"""
from edsl import Scenario, ScenarioList

domains = [
    {
        "domain": "health_insurance",
        "option_a": (
            "Plan Alpha: Lower monthly premium ($250/mo), higher deductible "
            "($3,000), limited specialist network"
        ),
        "option_b": (
            "Plan Beta: Higher monthly premium ($350/mo), lower deductible "
            "($1,000), broad specialist network"
        ),
    },
    {
        "domain": "software_subscription",
        "option_a": "Basic plan: 50 GB storage, email support, $8/mo",
        "option_b": "Standard plan: 200 GB storage, priority support, $15/mo",
    },
    {
        "domain": "municipal_policy",
        "option_a": (
            "Proposal 1: Invest in expanding public transit routes "
            "to new neighborhoods"
        ),
        "option_b": (
            "Proposal 2: Invest in improving frequency and reliability "
            "of existing transit routes"
        ),
    },
    {
        "domain": "investment_portfolio",
        "option_a": (
            "Portfolio A: Conservative allocation — 70% bonds, 30% stocks — "
            "lower volatility, lower expected return"
        ),
        "option_b": (
            "Portfolio B: Balanced allocation — 50% bonds, 50% stocks — "
            "moderate volatility, moderate expected return"
        ),
    },
    {
        "domain": "utility_provider",
        "option_a": (
            "GreenPower Co: 100% renewable energy, rate of $0.14/kWh"
        ),
        "option_b": (
            "ReliableGrid Inc: Mixed energy sources, rate of $0.11/kWh, "
            "longer track record"
        ),
    },
]

_scenarios = []

for d in domains:
    # Treatment: Option A is the status quo
    _scenarios.append(
        Scenario(
            {
                **d,
                "framing": "status_quo",
                "sq_option": "A",
                "preamble": (
                    f"You currently have {d['option_a']}. "
                    "You are now given the opportunity to switch. "
                    "Which option do you prefer?"
                ),
            }
        )
    )
    # Treatment: Option B is the status quo
    _scenarios.append(
        Scenario(
            {
                **d,
                "framing": "status_quo",
                "sq_option": "B",
                "preamble": (
                    f"You currently have {d['option_b']}. "
                    "You are now given the opportunity to switch. "
                    "Which option do you prefer?"
                ),
            }
        )
    )
    # Control: neutral framing
    _scenarios.append(
        Scenario(
            {
                **d,
                "framing": "neutral",
                "sq_option": "none",
                "preamble": (
                    "You are choosing between the following options. "
                    "Which option do you prefer?"
                ),
            }
        )
    )

scenario_list = ScenarioList(_scenarios)
