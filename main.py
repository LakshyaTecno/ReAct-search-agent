from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch




llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0,
)
tools=[TavilySearch()]
agent=create_agent(model=llm,tools=tools)

def main():
    print("Hello from react-search-agent!")
    result=agent.invoke({
     "messages": [
         HumanMessage(content="Give me Nodejs backend Developer jobs in India")
        ]
    })
    print(result["messages"][-1].text())

if __name__ == "__main__":
    main()
