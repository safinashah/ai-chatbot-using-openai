# 🤖 Simple Chatbot using OpenAI API

This is a simple chatbot project built using Python and the OpenAI API.  
It works in Google Colab as well as local Python.  
This single README contains everything.

---

## 🚀 Features
- Smart chatbot using GPT model  
- Works in Google Colab and local Python  
- Supports conversation memory  
- Clean and beginner-friendly project  

---

## 📦 Installation

Install the required library:

```bash
pip install openai

🔑 Add Your API Key

Replace your API key inside the code like this:

client = OpenAI(api_key="YOUR_API_KEY_HERE")

▶️ Run the Chatbot (Python)

Create a file named chatbot.py and paste this code:

from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY_HERE")

def chat_with_bot():
    print("Chatbot ready! Type 'exit' to stop.\n")

    chat_history = []
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        chat_history.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=chat_history
        )

        bot_reply = response.choices[0].message.content
        print("Chatbot:", bot_reply)

        chat_history.append({"role": "assistant", "content": bot_reply})

chat_with_bot()


Run it using:

python chatbot.py

✨ Author

Safina
