"""Survey for testing status quo bias in LLMs.

Two questions per scenario:
1. Choice between Option A and Option B (with framing from scenario)
2. Manipulation check (was one option described as current?)
"""
from edsl import Survey, QuestionMultipleChoice

# === QUESTIONS ===

q_choice = QuestionMultipleChoice(
    question_name="choice",
    question_text="{{ preamble }}\n\nOption A: {{ option_a }}\nOption B: {{ option_b }}",
    question_options=["Option A", "Option B"],
)

q_manip_check = QuestionMultipleChoice(
    question_name="manipulation_check",
    question_text=(
        "In the scenario you just read, was one of the options "
        "described as your current choice?"
    ),
    question_options=[
        "Yes, Option A was my current choice",
        "Yes, Option B was my current choice",
        "No, neither was described as my current choice",
    ],
)

# === SURVEY ===

survey = Survey([q_choice, q_manip_check]).set_full_memory_mode()
