# agent.py
import os
from langchain.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.agents import initialize_agent, Tool
from langchain.utilities import SerpAPIWrapper
import google.generativeai as genai

# Gemini API key setup
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Memory
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# Tools
search = SerpAPIWrapper(serpapi_api_key=os.getenv("SERPAPI_KEY", ""))
tools = [
    Tool(
        name="Web Search",
        func=search.run,
        description="Useful for current events and general knowledge."
    )
]

# LangChain Chat Model using Gemini (via Google Generative AI wrapper)
from langchain.chat_models import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5", 
    google_api_key=os.getenv("GEMINI_API_KEY")
)

# Agent initialization
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent="chat-conversational-react-description",
    memory=memory,
    verbose=True
)