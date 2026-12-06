# ReAct and Reflection Engine

A pure Python class project. Local Ollama selects the next action, Python runs a tool, and the observation becomes part of the next model request.

## Fresh PowerShell terminal

Clone once with `git clone https://github.com/syedhabibahmadg/react-reflection-engine.git`. On the demo laptop open PowerShell and run:

```powershell
cd "$HOME\GenAI_Class\react-reflection-engine"
ollama list
if (!(Test-Path .env)) { Copy-Item .env.example .env }
python engine.py "What is 18 times 7?"
python engine.py --break-first "What is 27 divided by 3?"
python engine.py "Get the current temperature in Karachi in Celsius, then use the calculator to add 5. Give the adjusted temperature."
python evaluate.py
```

Start Ollama if its service is offline. On a new machine install Python 3.10+ and Ollama, then run `ollama pull qwen3:1.7b`. Weather needs internet access. Open-Meteo requires no key for this class demo. The calculator and model run locally.

For the separate n8n laptop check, start Docker Desktop, run `docker start react-viva-n8n` and open http://localhost:5678. The Python engine runs independently of n8n.

## File guide

- `engine.py` contains the prompt, local model request, action loop, reflection feedback and terminal entry point.
- `project_tools.py` implements binary arithmetic and city-to-temperature lookup.
- `cases.json` holds five questions and grading expectations. `evaluate.py` runs them. `results.txt` contains the recorded live traces and scores.
- `VIVA.md` contains the questionnaire and oral walkthrough. `PROJECT_LOG.md` records implementation issues and fixes.
- `.env.example` holds shareable defaults. `.gitignore` excludes the local copy and Python caches. `requirements.txt` documents the standard-library-only setup.

## Reading the scores

Accuracy checks the last numeric value in the answer and the sequence of successful tools. Weather targets come from the same live observation to avoid stale expected temperatures. Tool success counts successful calls over attempts, including the intentionally broken call. Recovery counts injected-error cases that retry successfully and pass the answer check. The small dataset measures these specific questions. Inspect the full traces for wording and units.
