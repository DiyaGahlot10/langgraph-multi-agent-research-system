from agents import create_verifier_agent

agent = create_verifier_agent()

research = """
Google introduced the Willow quantum chip in 2024.

IBM's Heron processor achieved 5,000 gates.

Quantum error correction improved significantly during 2024.
"""

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": research,
            }
        ]
    }
)

print(response["messages"][-1].content)