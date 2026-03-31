import ollama
import re

# ------------------ LLM PLANNER ------------------

def plan_steps(query):
    prompt = f"""
You are an AI planner.

Break the task into steps.

Example:
Input: Find average of 5,10,15 and summarize
Output:
1. extract numbers
2. compute average
3. summarize result

Rules:
- Return steps as numbered list
- Keep it simple

Input: {query}
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']


# ------------------ TOOL FUNCTIONS ------------------

def extract_numbers(query):
    return list(map(int, re.findall(r'\d+', query)))

def compute_average(numbers):
    if len(numbers) == 0:
        return "No numbers found"
    return sum(numbers) / len(numbers)

def summarize_result(avg):
    return f"The average is {avg}"


# ------------------ EXECUTION ENGINE ------------------

def execute_plan(query):
    print("\nGenerating plan...\n")

    plan = plan_steps(query)
    print("Plan:\n", plan)

    print("\nExecuting steps...\n")

    query_lower = query.lower()

    # 🔥 CASE 1: CALCULATION TASK
    if "calculate" in query_lower:
        try:
            expr = query_lower.replace("calculate", "").strip()

            result = eval(expr)

            print("Step 1 - Expression:", expr)
            print("Step 2 - Result:", result)

        except:
            print("Error in calculation")

    # 🔥 CASE 2: AVERAGE TASK
    elif "average" in query_lower:
        numbers = extract_numbers(query)
        print("Step 1 - Extracted Numbers:", numbers)

        avg = compute_average(numbers)
        print("Step 2 - Average:", avg)

        summary = summarize_result(avg)
        print("Step 3 - Summary:", summary)

    # 🔥 CASE 3: DEFAULT
    else:
        print("Task not recognized. Try 'calculate' or 'average'.")


# ------------------ MAIN ------------------

def run_agent():
    print("Multi-Step AI Agent (Ollama) 🔥")

    while True:
        query = input("\nEnter task: ")
        execute_plan(query)


# Run program
run_agent()