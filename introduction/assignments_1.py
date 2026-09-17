import os

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()


def question1():
    print("Understanding Message Types")

    llm = ChatOpenAI(
        model = "gpt-3.5-turbo",
        api_key = os.getenv("API_KEY"),
    )
    messages_list= ["You are a pirate. Answer all questions in pirate speak with 'Arrr!' and nautical terms.",
                "You are a professional business analyst. Give precise, data-driven answers.",
                "You are a friendly teacher explaining concepts to 8-year-old children."]
    for Message in messages_list:
        Messages  = [
            HumanMessage(content=Message),
            SystemMessage(content="What is artificial intelligence?"),
        ]
        response = llm.invoke(Messages)
        print("🤖 AI Response:\n")
        print(response.content)
        print("\n✅ Notice how the SystemMessage influenced the response style!")



def question2():
    import time
    question = "Explain the difference between machine learning and deep learning."
    models = [
        {"name": "gpt-5", "description": "Most capable"},
        {"name": "gpt-5-mini", "description": "Fast and efficient"},
    ]
    def model_capacity(name):
        llm = ChatOpenAI(
            model=name,
            api_key=os.getenv("API_KEY"),
        )
        start_time = time.time()
        response = llm.invoke(question)
        response_length = len(response.content)
        duration = (time.time() - start_time) * 1000
        return {"response": response, "duration" : duration, "name": name ,"response_length": response_length}
    gpt_5 = model_capacity("gpt-5")
    gpt_5_mini = model_capacity("gpt-5-mini")
    return gpt_5, gpt_5_mini
if __name__ == "__main__":
    result = question2()
    print(result)