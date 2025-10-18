from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

REMOVED_KEY = os.getenv("REMOVED_KEY")

client = Groq(api_key=REMOVED_KEY)

def chat_with_groq(prompt):
    response = client.chat.completions.create(
        model="groq/compound",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("Chat with Groq! Type 'quit' to exit.\n")
    while True:
        usr_input = input("You: ")
        if usr_input.lower() in ['quit', 'bye', 'exit']:
            break
        print("Bot:", chat_with_groq(usr_input))
