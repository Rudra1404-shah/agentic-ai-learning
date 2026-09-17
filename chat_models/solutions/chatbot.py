
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv
import os

load_dotenv()
def converational_chatbolt():
    model = ChatOpenAI(
        model="gpt-3.5-turbo",
        api_key=os.getenv("API_KEY"),
        temperature=1,
    )
    messages = [
        SystemMessage(
            content=(
                "You are a friendly and helpful AI tutor. "
                "Explain concepts clearly and use simple examples "
                "when appropriate."
            )
        )
    ]
    while True:
        user_input = input("You : ")
        if user_input.lower() == "exit":
            print("🤖 Goodbye!")
            break
        messages.append(HumanMessage(content=user_input))
        response = model.invoke(messages)
        messages.append(response)
        print(f"AI: {response.content}")
        print(f"📚 Conversation history length: {len(messages)}")
        print("-" * 60)
if __name__ == "__main__":
    converational_chatbolt()
