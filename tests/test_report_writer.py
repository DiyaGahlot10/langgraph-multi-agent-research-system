from agents import create_report_writer_agent

agent = create_report_writer_agent()

verified_research = """
Google introduced the Willow quantum processor in December 2024.

IBM announced the Heron R2 processor capable of executing quantum circuits
with around 5,000 gates.

Quantum error correction made significant progress during 2024,
including Microsoft's logical qubit demonstrations.

Sources:
- https://blog.google/technology/research/google-willow-quantum-chip/
- https://www.ibm.com/quantum
"""

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": verified_research,
            }
        ]
    }
)

print(response["messages"][-1].content)