
from pydantic_ai import Agent

agent = Agent('google:gemini-3.5-flash-lite')

print("Gemini AI Agent Started!")

while True:
    question = input("\nYou: ")

    if question.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    try:
        result = agent.run_sync(question)
        print("\nAI:", result.output)

    except Exception as e:
        print("\nError:", e)
