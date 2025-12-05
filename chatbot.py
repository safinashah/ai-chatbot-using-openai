!pip install openai

from openai import OpenAI
client = OpenAI(api_key="YOUR_API_KEY_HERE")

def chat():
    history = []
    while True:
        text = input("You: ")
        if text.lower() == "exit":
            break

        history.append({"role": "user", "content": text})

        reply = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=history
        )
        answer = reply.choices[0].message.content
        print("Bot:", answer)

        history.append({"role": "assistant", "content": answer})

chat()
