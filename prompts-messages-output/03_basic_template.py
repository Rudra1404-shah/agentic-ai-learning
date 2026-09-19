from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    # Create a reusable template
    template = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that translates {input_language} to {output_language}."),
        ("human", "{text}"),
    ])
    model = ChatOpenAI(
        api_key=os.getenv('API_KEY'),
        model='gpt-3.5-turbo',
    )
    chain = template | model

    result1 = chain.invoke({
        "input_language": "English",
        "output_language": "French",
        "text": "Hello, how are you?",
    })
    print("French:", result1.content)

    result2 = chain.invoke({
        "input_language": "English",
        "output_language": "German",
        "text": "Hello, how are you?",
    })

    print("German:", result2.content)


if __name__ == "__main__":
    main()