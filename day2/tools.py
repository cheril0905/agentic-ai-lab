def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Error"

def weather(city="Nagpur"):
    return f"Weather in {city} is sunny (mock data)"

def summarize(text):
    return text[:50] + "..."