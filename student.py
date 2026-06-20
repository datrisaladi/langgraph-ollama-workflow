from typing import TypedDict
from langgraph.graph import StateGraph, END

# Define state
class StudentState(TypedDict):
    name: str
    marks: int
    grade: str
    feedback: str
    ispass: bool
    next_step: str  # New field instead of status


# Nodes
# Calculate Grade
def calculate_grade(state: StudentState):
    marks = state["marks"]

    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    else:
        grade = "C"

    return {
        "grade": grade
    }


# Generate Feedback
def generate_feedback(state: StudentState):
    grade = state["grade"]

    feedback_map = {
        "A": "Excellent",
        "B": "Good",
        "C": "Need Improvement"
    }

    return {
        "feedback": feedback_map[grade]
    }


# Result Checker
def result_checker(state: StudentState):
    return {
        "ispass": state["marks"] >= 40
    }


# New Node: Determine Next Step based on Pass Status and Grade
def determine_next_step(state: StudentState):
    ispass = state["ispass"]
    grade = state["grade"]

    if not ispass:
        next_step = "Mandatory Re-exam / Course Retake"
    elif grade == "A":
        next_step = "Eligible for Scholarship & Advanced Placement"
    elif grade == "B":
        next_step = "Consistent Performance - Good to progress"
    else:  # Passed but grade C
        next_step = "Recommended for Remedial / Peer Tutoring"

    return {
        "next_step": next_step
    }


# Node Builder
builder = StateGraph(StudentState)

# Add Nodes to the graph
builder.add_node("calculate_grade", calculate_grade)
builder.add_node("generate_feedback", generate_feedback)
builder.add_node("result_checker", result_checker)
builder.add_node("determine_next_step", determine_next_step)  # Connect the new Node

# Set Entry point
builder.set_entry_point("calculate_grade")

# Define edges
builder.add_edge("calculate_grade", "generate_feedback")
builder.add_edge("generate_feedback", "result_checker")
builder.add_edge("result_checker", "determine_next_step")  # Connect checker to next step evaluation
builder.add_edge("determine_next_step", END)                # End the workflow

# Compile the graph
graph = builder.compile()

# Test 1: Tom (Marks: 75)
result_tom = graph.invoke({
    "name": "Tom",
    "marks": 75,
    "ispass": False,
    "next_step": ""
})

print("\nStudent Evaluation Result for Tom")
print("-" * 35)
for key, value in result_tom.items():
    print(f"{key}: {value}")

# Test 2: Alice (Marks: 35) - Fail scenario
result_alice = graph.invoke({
    "name": "Alice",
    "marks": 35,
    "ispass": False,
    "next_step": ""
})

print("\nStudent Evaluation Result for Alice")
print("-" * 35)
for key, value in result_alice.items():
    print(f"{key}: {value}")
