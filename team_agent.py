from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.knowledge.pdf_url import PDFUrlKnowledgeBase
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.embedder.openai import OpenAIEmbedder
from agno.storage.agent.sqlite import SqliteAgentStorage
from dotenv import load_dotenv

load_dotenv()

# Chef Agent
chef = Agent(
    name="ThaiChef",
    role="Thai cuisine expert",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=PDFUrlKnowledgeBase(
        urls=["https://travel-recommendation-system.fra1.digitaloceanspaces.com/ThaiRecipes.pdf"],
        vector_db=LanceDb(
            uri="tmp/lancedb",
            table_name="recipes",
            search_type=SearchType.hybrid,
            embedder=OpenAIEmbedder(id="text-embedding-3-small")
        )
    ),
    instructions=["Provide detailed Thai recipes from the knowledge base."],
    markdown=True
)

# Researcher Agent
researcher = Agent(
    name="WebResearcher",
    role="Web info gatherer",
    model=OpenAIChat(id="gpt-4o"),
    tools=[DuckDuckGoTools()],
    instructions=["Search the web for supplementary info when asked."],
    show_tool_calls=True,
    markdown=True
)

# Spice Specialist Agent
spice_specialist = Agent(
    name="SpiceGuru",
    role="Spice blending expert",
    model=OpenAIChat(id="gpt-4o"),
    instructions=["Provide detailed information about spices and their uses in Thai cuisine."],
    markdown=True
)

# Team Leader
team = Agent(
    team=[chef, researcher, spice_specialist],
    model=OpenAIChat(id="gpt-4o"),
    description="You coordinate a chef, researcher, and spice specialist for Thai food queries.",
    instructions=[
        "Ask ThaiChef for recipes first.",
        "If more context is needed, consult WebResearcher.",
        "For spice-related queries, consult SpiceGuru.",
        "Blend their inputs into a cohesive answer."
    ],
    storage=SqliteAgentStorage(table_name="team_sessions", db_file="tmp/team_storage.db"),
    markdown=True
)

chef.knowledge.load()  # Comment out after first run
team.print_response("Tell me about Thai chicken soup and its cultural significance.", stream=True)