# BeeAI Framework + Ollama: Python Examples

Hands-on examples for building AI agents with the [BeeAI Framework](https://framework.beeai.dev) (open source, Linux Foundation, originally from IBM Research), running **entirely locally** on [Ollama](https://ollama.com) with IBM Granite models.

No API keys or cloud accounts required.

## Examples

| # | File | What you learn |
|---|------|----------------|
| 01 | `examples/01_chat.py` | Call an Ollama model directly with `ChatModel` |
| 02 | `examples/02_agent_with_tools.py` | `RequirementAgent` with built-in tools (Think, OpenMeteo weather) and a rule that forces reasoning first |
| 03 | `examples/03_custom_tool.py` | Create your own tool with the `@tool` decorator and require the agent to use it |
| 04 | `examples/04_chat_with_memory.py` | Interactive chat with `UnconstrainedMemory` so the agent remembers earlier turns |
| 05 | `examples/05_multi_agent_handoff.py` | Multi-agent system: a coordinator delegates to knowledge and weather specialists via `HandoffTool` |
| 06 | `examples/06_structured_output.py` | Typed output: pass a Pydantic model as `expected_output` |

## Prerequisites

- Python 3.11 or newer
- [Ollama](https://ollama.com/download) installed and running
- Internet access for the weather (Open-Meteo) and Wikipedia tools; the LLM itself runs locally

## Setup

```bash
# 1. Pull a model (a tool-calling capable model is required)
ollama pull granite3.3

# 2. Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure (optional; defaults to granite3.3)
cp .env.example .env               # Windows: copy .env.example .env
```

## Run

Run from the repo root:

```bash
python examples/01_chat.py
python examples/02_agent_with_tools.py
python examples/03_custom_tool.py
python examples/04_chat_with_memory.py      # interactive, type q to quit
python examples/05_multi_agent_handoff.py
python examples/06_structured_output.py
```

Examples 02, 03 and 05 print every tool call (via `GlobalTrajectoryMiddleware`), so you can watch the agent reason, pick tools, and hand off to other agents.

## Switching models

Set `OLLAMA_MODEL` in `.env` to any model you have pulled (check with `ollama list`):

```bash
OLLAMA_MODEL=granite3.3        # default, good tool calling
OLLAMA_MODEL=granite4:micro    # smaller and faster
OLLAMA_MODEL=llama3.1:8b
OLLAMA_MODEL=qwen2.5:7b
```

Small models (under ~7B parameters) may struggle with multi-step tool use. If example 05 gives poor answers, try a larger model.

To use a hosted provider instead, change `get_llm()` in `examples/common.py`, e.g. `ChatModel.from_name("openai:gpt-5-mini")` or `ChatModel.from_name("watsonx:ibm/granite-3-8b-instruct")`, and set that provider's API key environment variables.

## Project layout

```
beeai-ollama-examples/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── examples/
    ├── common.py                  # shared get_llm() helper
    ├── 01_chat.py
    ├── 02_agent_with_tools.py
    ├── 03_custom_tool.py
    ├── 04_chat_with_memory.py
    ├── 05_multi_agent_handoff.py
    └── 06_structured_output.py
```

## Key concepts

- **`ChatModel.from_name("ollama:<model>")`**: provider-agnostic LLM interface; swap providers by changing the string.
- **`RequirementAgent`**: the recommended agent; configured with `llm`, `tools`, `role`, `instructions`, optional `memory` and `requirements`.
- **Requirements**: deterministic rules, e.g. `ConditionalRequirement(ThinkTool, force_at_step=1)` or `ConditionalRequirement(my_tool, min_invocations=1)`.
- **Tools**: built-ins (`ThinkTool`, `OpenMeteoTool`, `WikipediaTool`, `HandoffTool`) or your own with `@tool`.
- **Memory**: `UnconstrainedMemory` keeps the full conversation across `agent.run()` calls.
- **Errors**: catch `FrameworkError` and print `err.explain()` for a readable explanation.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Connection refused` | Start Ollama (`ollama serve`, or open the Ollama app) |
| `model not found` | `ollama pull <model>` and match the name in `.env` exactly |
| `Optional module [wikipedia] not found` | `pip install "beeai-framework[wikipedia]"` |
| Agent loops or ignores tools | Use a larger or more capable tool-calling model |
| `ModuleNotFoundError: common` | Run the scripts as `python examples/<file>.py` |

## Exercises

1. Add a tool to example 03 that converts currencies using a fixed rate table.
2. In example 05, add a third specialist (e.g., a "Python Tutor" agent) and a matching `HandoffTool`.
3. Change example 06 to extract structured data (name, date, amount) from a pasted invoice text.
4. Add a `ConditionalRequirement` with `max_invocations=2` and observe how it changes behavior.

## Resources

- Docs: https://framework.beeai.dev
- Framework source and more examples: https://github.com/i-am-bee/beeai-framework
- Official starters: `i-am-bee/beeai-framework-py-starter`, `i-am-bee/beeai-framework-ts-starter`

## License

Example code: Apache-2.0, matching the BeeAI Framework.
