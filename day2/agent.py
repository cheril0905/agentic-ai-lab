from tools import calculator, weather, summarize

def decide_tool(user_input):
    user_input = user_input.lower()

    if "calculate" in user_input:
        return "calculator"
    elif "weather" in user_input:
        return "weather"
    elif "summarize" in user_input:
        return "summarize"
    else:
        return "none"

def run_agent():
    while True:
        user_input = input("Enter: ")
        tool = decide_tool(user_input)

        if tool == "calculator":
            expr = user_input.replace("calculate", "")
            print(calculator(expr))

        elif tool == "weather":
            print(weather())

        elif tool == "summarize":
            text = user_input.replace("summarize", "")
            print(summarize(text))

        else:
            print("Unknown request")

run_agent()