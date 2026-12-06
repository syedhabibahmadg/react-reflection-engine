# Project 2 viva

## Questionnaire

- Repository: https://github.com/syedhabibahmadg/react-reflection-engine
- Model: local Ollama qwen3:1.7b. Temperature 0, seed 42, maximum generated tokens per turn 256, thinking mode disabled, JSON output, streaming disabled. Python prints each completed action immediately.
- Agents: one model-driven agent. The same model interprets observations and selects corrections.
- Tools: calculator for one binary operation, weather for current city temperature using Open-Meteo geocoding and forecast APIs.
- Prompt: system instructions plus the original user question, previous assistant JSON and observation messages. Each action requests purpose, action and input. Purpose is a short public action description.
- State: messages holds role/content pairs. Trace holds step, purpose when supplied, action, input, ok, result or error. The injected-error trace also records original_input. The step counter and break_first flag control the loop.
- Checkpointer: none. State lives in memory for one question. Saved evaluation traces document finished runs.
- Group roles: member names and actual responsibilities await group input. Each member should commit their own contribution from their own account.

## Walk through the five marks

1. **ReAct loop.** In engine.py open PROMPT and run(). The model chooses an action for a stated purpose. The tool result or exception becomes the observation. At the bottom of the loop, messages.append adds feedback to the conversation passed into the next model call.
2. **Tool execution.** json.loads converts assistant text to a dictionary. Python validates input, checks action against the tools dictionary, then calls tools[action](argument). An unknown tool or malformed JSON produces an error observation.
3. **Reflection.** Run the --break-first command in the README. It changes only the first calculator input. Point out original_input, the rejected input, the calculator error, and the corrected call chosen by Ollama. The prompt asks the model to correct its action. The model can still fail.
4. **Stopping and safety.** A successful final action returns immediately. Every model turn consumes one of eight steps, including malformed actions and retries. Exhausting the budget returns a limit message. HTTP requests have timeouts. The calculator parses numbers and an allowed operator without executing Python supplied by the model.
5. **Live trace.** Ask for the temperature in a different city, then ask to add 5 using the calculator. Read the returned city and unit, point to the number reused as the calculator input, and compare the last observation with the final answer.

**Why pure Python?** The assignment tests the code that tracks conversation state, dispatches actions, handles exceptions and decides when to stop. All four decisions are visible in one function.

**How to interpret the recorded run?** Five of five answers passed. Six of seven tool calls succeeded. One rejected call was deliberately injected and recovered. Repeat with a new question during the viva.
