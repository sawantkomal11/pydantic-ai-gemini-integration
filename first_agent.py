
from pydantic_ai import Agent

# Create an agent using the test model
agent = Agent('test')

# Ask the agent a question
result = agent.run_sync('Hello! What can you do?')

# Display the response
print("Pydantic AI is working!")
print("Response:", result.output)
