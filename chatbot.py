import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

previous_interaction_id = None
print("Gemini Chatbot ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    if not user_input:
        continue

    kwargs = {
        "model": "gemini-3.6-flash",
        "input": user_input,
    }
    if previous_interaction_id:
        kwargs["previous_interaction_id"] = previous_interaction_id

    interaction = client.interactions.create(**kwargs)
    previous_interaction_id = interaction.id

    print(f"\nBot: {interaction.output_text}\n")