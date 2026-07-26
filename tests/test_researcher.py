from agents import create_research_agent

agent = create_research_agent()

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What are the latest advancements in quantum computing?"
            }
        ]
    }
)

print(response)