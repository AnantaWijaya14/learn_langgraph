from langchain_groq import ChatGroq
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain.messages import HumanMessage

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-120b')
agent = create_agent(model=model)
result = agent.invoke({"messages": [HumanMessage(content="What is capital city of indonesia?")]})
print(result['messages'][-1].content)