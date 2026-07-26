from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

tavily=TavilyClient()
@tool
def search(query: str) -> str:
    """Search the web for weather information."""
    print(f"Searching for {query}")
    return tavily.search(query=query)



llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0,
)
tools=[search]
agent=create_agent(model=llm,tools=tools)

def main():
    print("Hello from react-search-agent!")
    result=agent.invoke({
     "messages": [
         HumanMessage(content="Give me Nodejs backend Developer jobs")
        ]
    })
    print(result["messages"][-1].text())

if __name__ == "__main__":
    main()
