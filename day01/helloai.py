# 1. We import our tools. We need OpenAI to talk to the brain,
# and os/dotenv to safely grab our secret password from the hidden .env file.
import os
from openai import OpenAI
from dotenv import load_dotenv

# 2. This searches your folder for the '.env' file and reads the API key.
load_dotenv()

# 3. We initialize our client. This is like plugging in the phone line.
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 4. We build a custom function. Think of a function like a vending machine:
# You drop a prompt (string) in, and it drops an answer (string) out.
def ask_ai(prompt_text: str) -> str:
    # We call the OpenAI API to create a chat completion
    response = client.chat.completions.create(
        model="gpt-4o-mini", # This is our chosen fast & efficient AI engine
        messages=[
            # The 'system' message sets the persona or rules for the AI
            {"role": "system", "content": "You are a helpful assistant teaching a beginner."},
            # The 'user' message is what you actually say to it
            {"role": "user", "content": prompt_text}
        ]
    )
    # The AI sends back a big packet of data. We drill down to grab just the text response.
    return response.choices[0].message.content

# 5. This tells Python to run this code only if we execute this file directly.
if __name__ == "__main__":
    print("--- AI Connection Established! ---")
    user_question = input("What do you want to ask the AI? ")
    
    print("\nThinking...")
    ai_answer = ask_ai(user_question)
    
    print(f"\nAI Response:\n{ai_answer}")