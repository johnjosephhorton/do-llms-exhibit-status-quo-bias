"""Run the status quo bias experiment.

Crosses 15 scenarios (5 domains x 3 framings) with 100 agents and 1 model.
Produces 1,500 observations total.
"""
from study_survey import survey
from study_scenario_list import scenario_list
from study_agent_list import agent_list
from study_model_list import model_list

job = survey.by(scenario_list).by(agent_list).by(model_list)
results = job.run()
results.to_json("results.json.gz")
results.to_csv("results.csv")
