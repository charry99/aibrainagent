# AI Brain Agent

A simple Python-based AI agent that can learn and recall information through text interactions.

## Features

- Learn new information with "learn key value"
- Recall information with "recall key"
- Persistent memory stored in memory.json

## Setup

1. Ensure Python 3.13 is installed.
2. The virtual environment is already configured at .venv
3. No additional dependencies required (uses built-in json)

## Run

Activate the virtual environment: `.venv\Scripts\activate`

Then run: `python src/main.py`

Type your commands, or "quit" to exit.

## Test

Run tests: `python -m unittest tests/test_agent.py`