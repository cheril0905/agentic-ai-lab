import ollama
from datetime import datetime

# ------------------ TOOLS ------------------

def calculator(expr):
    try:
        return eval(expr)
    except:
        return "Invalid expression"

def get_date():
    return str(datetime.now())

def chat_response(text):
    return "Chat response: " + text


# ------------------ LLM DECISION ------------------

def llm_decide_tool(user_input):
    prompt = f"""
You are an AI agent.

Decide which tool to use.

Available tools:
- calculator → for math
- date → for current date/time
- chat → for general conversation

Rules:
- Return ONLY one word (calculator, date, or chat)
- No explanation

Input: {user_input}
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    decision = response['message']['content'].strip().lower()
    return decision


# ------------------ MAIN AGENT ------------------

def run_agent():
    print("Using local LLM (Ollama) 🔥")

    while True:
        user_input = input("\nEnter: ")

        tool = llm_decide_tool(user_input)

        print("Input:", user_input)
        print("LLM selected tool:", tool)

        if "calculator" in tool:
            expr = user_input.replace("calculate", "")
            print("Output:", calculator(expr))

        elif "date" in tool:
            print("Output:", get_date())

        else:
            print("Output:", chat_response(user_input))


# Run program
run_agent()