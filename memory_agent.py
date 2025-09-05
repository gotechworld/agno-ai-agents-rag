from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.storage.agent.sqlite import SqliteAgentStorage
from rich.pretty import pprint
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    description="You’re an AI with a memory like an elephant!",
    storage=SqliteAgentStorage(table_name="agent_sessions", db_file="tmp/agent_storage.db"),
    add_history_to_messages=True,
    num_history_responses=3,
    session_id="my_chat_session",
    markdown=True
)

agent.print_response("I love spicy Thai food. What’s your favorite cuisine?")
# Safely access memory messages or handle missing attribute
try:
    messages = agent.memory.get_messages() if hasattr(agent.memory, 'get_messages') else []
    pprint([m.model_dump(include={"role", "content"}) for m in messages])
except AttributeError:
    print("Memory object does not support 'get_messages' or 'messages' attribute.")

agent.print_response("What did I just say I love?")
try:
    messages = agent.memory.get_messages() if hasattr(agent.memory, 'get_messages') else []
    pprint([m.model_dump(include={"role", "content"}) for m in messages])
except AttributeError:
    print("Memory object does not support 'get_messages' or 'messages' attribute.")