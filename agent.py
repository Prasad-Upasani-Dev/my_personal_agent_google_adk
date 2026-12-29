from google.adk.agents.llm_agent import Agent
from datetime import datetime

def get_current_datetime() -> str:
    """
        Get current datetime as formatted string

        Returns:
        Formatted string "YYYY-MM-DD HH:MM:SS"
    """
    now = datetime.now()
    formatted = now.strftime("%Y-%m-%d %H:%M:%S")
    return formatted

root_agent = Agent(
    model='gemini-3.1-flash-lite',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[get_current_datetime]
)
