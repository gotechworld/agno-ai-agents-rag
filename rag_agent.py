import typer
from rich.prompt import Prompt

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.knowledge.pdf_url import PDFUrlKnowledgeBase
from agno.vectordb.lancedb import LanceDb
from agno.vectordb.search import SearchType
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()

# LanceDB Vector DB
vector_db = LanceDb(
    table_name="recipes",
    uri="tmp/lancedb",
    search_type=SearchType.hybrid
)

# Knowledge Base
knowledge_base = PDFUrlKnowledgeBase(
    urls=["https://travel-recommendation-system.fra1.digitaloceanspaces.com/ThaiRecipes.pdf"],
    vector_db=vector_db
)

def lancedb_agent(user: str = "user"):
    agent = Agent(
        model=OpenAIChat(id="gpt-4o"),
        description="You’re a Thai cuisine expert with web backup!",
        user_id=user,
        knowledge=knowledge_base,
        tools=[DuckDuckGoTools()],
        instructions=[
            "Search the knowledge base for Thai recipes first.",
            "Use DuckDuckGo if more info is needed."
        ],
        show_tool_calls=True,
        debug_mode=True,
        markdown=True
    )

    print(f"Session ID: {agent.session_id}\n")

    while True:
        message = Prompt.ask(f"[bold] :sunglasses: {user} [/bold]")
        if message in ("exit", "bye"):
            break
        agent.print_response(message, stream=True)

if __name__ == "__main__":
    # Load once, comment out after first run
    knowledge_base.load(recreate=True)
    typer.run(lancedb_agent)