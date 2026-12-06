# ReAct and Reflection Engine

A pure Python agent that answers arithmetic and current-temperature questions using a local Ollama model. On each turn, the model requests a tool in JSON. Python executes it and feeds the result or error back to the model. The loop stops at a final answer or after eight turns.

## Run locally

Install Python 3.10+ and Ollama, then start Ollama. The project uses the Python standard library. Weather queries need internet access to reach Open-Meteo.

```powershell
git clone https://github.com/syedhabibahmadg/react-reflection-engine.git
cd react-reflection-engine
ollama pull qwen3:1.7b
python engine.py "What is 18 times 7?"
```

To change the model or local server address, copy `.env.example` to `.env` and edit its values.

## Try error recovery

```powershell
python engine.py --break-first "What is 27 divided by 3?"
```

This deliberately corrupts the first calculator input. The trace shows the rejected input, the error sent back to the model, and the next action the model chooses.

## Try both tools

```powershell
python engine.py "Get the current temperature in Karachi in Celsius, then use the calculator to add 5."
```

## Evaluate

Run `python evaluate.py` to repeat the five questions in [cases.json](cases.json). In the [recorded run](results.txt), all five answers passed, six of seven tool calls succeeded, and the model recovered from the one injected failure. The evaluator checks the last number in the answer and the sequence of successful tools. Weather answers are checked against the temperature returned during that run.

The prompt, model settings and retry loop are in [engine.py](engine.py). The calculator and weather lookup are in [project_tools.py](project_tools.py).
