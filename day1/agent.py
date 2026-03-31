# Input Handler
def get_input():
    return input("Enter your query: ")

# Decision Logic
def decide_action(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "greet"
    elif "date" in user_input:
        return "date"
    elif "calculate" in user_input:
        return "calculate"
    else:
        return "unknown"

# Action Execution
from datetime import datetime

def execute_action(action, user_input):
    if action == "greet":
        return "Hello! How can I help you?"

    elif action == "date":
        return str(datetime.now())

    elif action == "calculate":
        try:
            expression = user_input.replace("calculate", "")
            return str(eval(expression))
        except:
            return "Invalid calculation"

    else:
        return "Sorry, I don't understand."

# Main Loop
def main():
    while True:
        user_input = get_input()
        action = decide_action(user_input)
        result = execute_action(action, user_input)
        print(result)

# Run program
main()