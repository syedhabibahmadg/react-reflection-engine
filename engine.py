import json
import os
import sys
from urllib.request import Request, urlopen

from project_tools import calculator, weather

PROMPT = """You have a calculator (two numbers and one of + - * /) and a weather
tool (current temperature for one city). Use tools for math and weather.
Return a JSON object with action and input, both strings. Action is calculator,
weather, or final. For final, input is your answer. Observe each result before
choosing the next action. Split multi-step arithmetic into separate calls.
On errors, correct the input or retry a temporary failure. Preserve the original
question. If it is impossible, explain why. Never invent a tool result."""


def ask_model(messages):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise ValueError("Set OPENAI_API_KEY before running the live engine.")
    body = {"model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"), "messages": messages,
            "response_format": {"type": "json_object"}}
    request = Request("https://api.openai.com/v1/chat/completions",
                      data=json.dumps(body).encode(),
                      headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with urlopen(request, timeout=45) as response:
        return json.load(response)["choices"][0]["message"]["content"]


def run(question, model=ask_model, weather_tool=weather, max_steps=8):
    messages = [{"role": "system", "content": PROMPT}, {"role": "user", "content": question}]
    tools = {"calculator": calculator, "weather": weather_tool}
    trace = []
    for step in range(max_steps):
        raw = model(messages)
        messages.append({"role": "assistant", "content": raw})
        action = "invalid"
        try:
            choice = json.loads(raw)
            if not isinstance(choice, dict) or not isinstance(choice.get("input"), str):
                raise ValueError("Return an object with a string input.")
            action = choice.get("action")
            argument = choice["input"]
            if action == "final":
                return argument, trace
            if action not in tools:
                raise ValueError("Choose calculator, weather, or final.")
            result = tools[action](argument)
            event = {"action": action, "ok": True, "result": result}
        except (ValueError, TypeError, KeyError, ArithmeticError, OSError) as error:
            event = {"action": action, "ok": False, "error": str(error)}
        trace.append(event)
        messages.append({"role": "user", "content": "Tool observation: " + json.dumps(event)})
    return "Step limit reached before a final answer.", trace


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or input("Question: ")
    try:
        answer, trace = run(question)
    except (ValueError, OSError, KeyError) as error:
        sys.exit("Model request failed: " + str(error))
    for event in trace:
        print(json.dumps(event, ensure_ascii=False))
    print(answer)
