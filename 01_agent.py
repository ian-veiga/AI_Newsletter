from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv
from emailtool import send_email

load_dotenv()

agente = Agent(
    model = OpenAIChat(id="gpt-4.1-mini"),
    tools = [TavilyTools(), send_email],
    debug_mode = True
)

if __name__ == "__main__":
    from prompt import prompt_pro_agente
    resposta = agente.run(input=prompt_pro_agente) 