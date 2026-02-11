"""Agents for the status quo bias experiment.

100 diverse agents with varied demographics and attitudes to introduce
heterogeneity across respondents.
"""
import itertools
from edsl import Agent, AgentList

# Trait dimensions (crossed to produce diverse combinations)
age_groups = [25, 35, 45, 55, 65]
occupations = [
    "software engineer",
    "nurse",
    "teacher",
    "small business owner",
    "retired accountant",
]
risk_tolerances = ["risk-averse", "moderate risk tolerance", "risk-seeking"]
income_levels = ["low income", "middle income", "upper-middle income", "high income"]

agents = []
combo_iter = itertools.product(age_groups, occupations, risk_tolerances, income_levels)

for i, (age, occ, risk, income) in enumerate(combo_iter):
    if i >= 100:
        break
    agents.append(
        Agent(
            traits={
                "persona": (
                    f"A {age}-year-old {occ} with {risk} and {income}"
                ),
                "age": age,
                "occupation": occ,
                "risk_tolerance": risk,
                "income_level": income,
            }
        )
    )

agent_list = AgentList(agents)
