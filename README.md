# Agno Adventure

## Overview

Agno Adventure is a Python-based project that leverages the Agno library to create intelligent agents capable of performing various tasks. This project demonstrates the use of multiple agents working collaboratively to provide insights and solutions related to Thai cuisine.

## Features

- **Chef Agent**: Specializes in Thai recipes, using a knowledge base sourced from a PDF.

- **Researcher Agent**: Gathers supplementary information from the web.

- **Spice Specialist Agent**: Provides detailed insights into spices and their uses in Thai cuisine.

- **Team Coordination**: A team leader agent coordinates the efforts of all agents to deliver cohesive responses.

## Prerequisites

- Python 3.13 or higher

- Install [uv](https://github.com/astral-sh/uv)

- Install the required dependencies listed in `pyproject.toml`.

- An OpenAI API key (set in the `.env` file).

## Setup

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd agno-adventure
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Update the project's environment and project's lockfile using `uv`:

   ```bash
   uv sync
   uv lock
   ```

4. Set up the `.env` file with your OpenAI API key:

   ```env
   OPENAI_API_KEY=<your-api-key>
   ```

5. Ensure the `tmp/` directory exists for database storage:

   ```bash
   mkdir -p tmp
   ```

## Usage

### Adding DuckDuckGo Tools—Your Web-Surfing Sidekick

Our agent’s charming but clueless about the world. Let’s hook it up with DuckDuckGo tools so it can surf the web like a pro.

#### The Code

Update `main.py` to include the following:

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    description="You’re a web-savvy AI explorer!",
    tools=[DuckDuckGoTools()],
    show_tool_calls=True,
    markdown=True
)

agent.print_response("What’s the buzz in Spain, September 2025?", stream=True)
```

#### How It Works

- **DuckDuckGoTools**: Equips your agent with a web search superpower. It decides when to use it based on the question—smart, right?

- **show_tool_calls=True**: Lets you peek at when the agent calls its tools, like a behind-the-scenes director’s cut.

- **Output**: Expect something like, “Calling DuckDuckGo… Here’s the latest from NYC in Spain 2025!” It’s now a worldly conversationalist.

### Memory Agent

Our agent’s got charisma but forgets everything the moment you blink. Let’s give it a memory upgrade with Agno’s SQLite-backed storage, turning it into a loyal companion.

Run the `memory_agent.py` script to interact with an agent that remembers past interactions:

```bash
uv run python memory_agent.py
```

#### How It Works

+ `SqliteAgentStorage`: Saves chat history to a SQLite database (tmp/agent_storage.db), so your agent remembers even after a reboot.

+ `add_history_to_messages=True`: Feeds the last few messages (set by num_history_responses=3) into the prompt, giving context.

+ `session_id`: Links interactions under one session—use the same ID, and it’s like picking up where you left off.

+ `pprint`: Debugging gold—shows what’s in memory after each chat.

Ask about Thai food, then test its recall. It’ll proudly declare, “You love spicy Thai food!” Memory unlocked!


### RAG with LanceDB—Knowledge Is Your Superpower

Time to make your agent a Thai cuisine expert with __RAG__ (Retrieval-Augmented Generation). Using _LanceDB_, it’ll pull recipes from PDFs and back them up with web smarts—interactive style!

Run the `rag_agent.py`:

```bash
uv run python rag_agent.py
```

#### How It Works

+ `LanceDb`: A vector database storing PDF embeddings for lightning-fast retrieval. SearchType.hybrid blends keyword and semantic searches for max accuracy.

+ `PDFUrlKnowledgeBase`: Loads a Thai recipe PDF into the database, fueling RAG—your agent fetches answers from it first.

+ `DuckDuckGoTools`: Web fallback when the PDF isn’t enough.

+ `typer/Prompt`: Keeps the chat going until you say “bye”—perfect for recipe hunting!

__Output__: Ask, “How do I make chicken and galangal coconut soup?” It’ll dig into the PDF, then surf the web if needed.

#### Agno’s RAG Edge

RAG combines retrieval (from LanceDB) with generation (via `gpt-4o`), making your agent a knowledge ninja. Agno’s integration is seamless—add any document, and it’s instantly searchable. Plus, it’s fast enough to keep up with your hunger pangs!



### Team Agent

Why stop at one agent when you can have a dynamic duo? Let’s pair a Thai chef with a web researcher for a collab that’s pure magic.

Run the `team_agent.py` script to interact with a team of agents specializing in Thai cuisine:

```bash
uv run python team_agent.py
```

#### How It Works

+ `ThaiChef`: Recipe guru, pulling from the PDF via LanceDB with OpenAIEmbedder for precise embeddings.

+ `WebResearcher`: Web sleuth, digging up cultural context with DuckDuckGo.

+ `team`: The maestro, coordinating both agents and weaving their answers together. 
SQLite storage keeps the team’s memory sharp across sessions.

__Output__: You’ll get a recipe and a story—like, “This soup’s a Thai staple, tied to ancient herbal traditions!”



### Insights

- **Collaboration**: The project showcases how multiple agents can work together to solve complex queries.

- **Extensibility**: Additional agents can be added to the team to expand functionality.

- **Knowledge Integration**: Combines static knowledge bases, web tools, and domain expertise for comprehensive responses.

### Future Enhancements

- Add more specialized agents (e.g., nutritionist, historian).

- Integrate additional knowledge sources and tools.

- Enhance the user interface for better interaction.

### License

This project is licensed under the MIT License. See the LICENSE file for details.
