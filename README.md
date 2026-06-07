# Weather and News AI Agent

A simple AI agent built using LangChain and Mistral AI that can:

* Get current weather information for any city
* Fetch the latest news headlines
* Ask for human confirmation before executing tools
* Use LangChain middleware for tool approval

## Technologies Used

* Python
* LangChain
* Mistral AI
* OpenWeatherMap API
* Tavily Search API
* Requests
* Rich

## Features

* Real-time weather updates
* Latest news search
* Human-in-the-loop tool approval
* Tool calling with LangChain Agents
* Middleware implementation using `@wrap_tool_call`

## Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/weather-news-ai-agent.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Create a `.env` file

```env
Weather_Api_Key=your_weather_api_key
News_Api_Key=your_tavily_api_key
Mistral_Api_Key=your_mistral_api_key
```

4. Run the project

```bash
python app.py
```

## Example

User:

```text
What is the weather in Karachi?
```

Agent:

```text
The agent wants to use the tool 'get_weather'. Do you want to allow this? (yes/no)
```

After approval, the weather information is returned.

## Learning Outcomes

This project demonstrates:

* LangChain Tools
* LangChain Agents
* Tool Calling
* Middleware
* Human-in-the-Loop AI Systems
* API Integration
* Environment Variable Management

## Author

Niaz Raza
