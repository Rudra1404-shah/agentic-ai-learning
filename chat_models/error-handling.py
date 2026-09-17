from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
def main():
    model = ChatOpenAI(
        model="gpt-3.5-turbo",
        api_key=os.getenv("API_KEY"),
    )
    model_with_retry = model.with_retry(stop_after_attempt=3)
    try:
        print("Making API call with automatic retry...\n")
        response = model_with_retry.invoke("What is LangChain?")
        print("✅ Success!")
        print(response.content)
    except Exception as error:
        print(f"❌ Error: {error}")

        # Handle specific error types
        error_msg = str(error)
        if "429" in error_msg:
            print("\n💡 Rate limit hit. Try again in a few moments.")
        elif "401" in error_msg:
            print("\n💡 Check your API key in .env file")
if __name__ == "__main__":
    main()
