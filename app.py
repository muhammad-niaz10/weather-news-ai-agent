from dotenv import load_dotenv
import os
from langchain_core.tools import tool
import requests
from langchain.chat_models import init_chat_model
from tavily import TavilyClient
from rich import print
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain_core.messages import ToolMessage
load_dotenv()


weather_api_key = os.getenv("Weather_Api_Key")
news_api_key = os.getenv("News_Api_Key")
mistral_api_key = os.getenv("Mistral_Api_Key")

llm = init_chat_model(model="mistral-small-latest")






#GETTING THE CURRENT TEMPERATURE OF A CITY USING OPENWEATHERMAP API
@tool
def get_weather(city: str) -> str:

    """Fetches the current weather for a given city using the OpenWeatherMap API."""

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_api_key}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return f"The current weather in {city} is {data['weather'][0]['description']} with a temperature of {data['main']['temp']}°C."
    else:
        return "Sorry, I couldn't fetch the weather data."


#user_input = input("Enter a city name to get the current weather: ")


#print(get_weather.invoke(user_input))




#tool to fetch the latest news headlines using NewsAPI
@tool
def get_latest_news(city:str)->str:
    """fetches the latest news headlines for a given city using the NewsAPI."""
    tavily=TavilyClient(api_key=news_api_key)
    result = tavily.search(query=f"latest news in {city}",search_depth="basic", max_results=3)
    news=[]
    for r in result["results"]:
        news.append(f"Title: {r['title']}\nDescription: {r['content']}\nURL: {r['url']}\n")
    return "\n".join(news)

#input_city = input("Enter : ")

#print(get_latest_news.invoke(input_city))

#llm_with_tools=llm.bind_tools([get_weather, get_latest_news])

#response = llm_with_tools.invoke(input_city)
#print(response)

"""
tools = {
    "get_weather": get_weather,
    "get_latest_news": get_latest_news
}

llm_with_tools=llm.bind_tools([get_weather, get_latest_news])
"""
#AGENT LOOP


print("Welcome to the Weather and News Agent! Type 'exit' to quit.")
"""
while True:
    user_input = input("ENTER : ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    

    response = llm_with_tools.invoke(user_input)
        
    if response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]

            confirm = input(f"The agent wants to use the tool '{tool_name}'. Do you want to allow this? (yes/no): ")
              
            if confirm.lower() == "no":
                print(f"Tool '{tool_name}' usage denied. The agent will not use this tool.")
                continue
               
            tool_respone = tools[tool_name].invoke(tool_call)
            print(f"Tool '{tool_name}' response: {tool_respone}")

            
    else:
        print(f"Agent response: {response.content}")
        break

"""


@wrap_tool_call
def human_confirmation(request,handler):
    """middleware to ask the user for confirmation before allowing the agent to call a tool."""

    tool_name = request.tool_call["name"]
    confirm = input(f"The agent wants to use the tool '{tool_name}'. Do you want to allow this? (yes/no): ")
    if confirm.lower() == "no":
        return ToolMessage(content=f"Tool '{tool_name}' usage denied. The agent will not use this tool.",
        tool_call_id=request.tool_call["id"])

    return handler(request)    



agent = create_agent(
    model=llm,
    tools=[get_weather, get_latest_news],
    system_prompt="You are a helpful assistant",
    middleware=[human_confirmation]
)


while True:
    user_input = input("ENTER : ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    
    response = agent.invoke({"messages": [{"role": "user", "content": user_input}]})
    print(response["messages"][-1].content)