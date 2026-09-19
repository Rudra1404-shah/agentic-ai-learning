import json
import os
from typing import Literal
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel , Field

load_dotenv()
class Product(BaseModel):
    name: str = Field(description="The name of the product.")
    price: float = Field(description="The price of the product.")
    category: Literal["Electronics", "Clothing", "Food", "Books", "Home"] = Field(description="The category of the product.")
    in_stock: bool = Field(description="Whether the product is in stock or not.")
    rating: float  = Field(description="The rating of the product.")
    features: list[str] = Field(description="The list of features that the product has.")


def teacher_format():
    model = ChatOpenAI(
        api_key=os.getenv('API_KEY'),
        model='gpt-3.5-turbo',
    )

    examples = [
        {"input":"Premium wireless headphones with noise cancellation, $199",
         "output":{
  "name": "wireless headphones",
  "price": "$199",
  "category": "headphones",
  "highlight": "noise cancellation"
            }},
        {"input":"Organic cotton t-shirt in blue, comfortable fit, $29.99","output":
            {"name": "Organic cotton t-shirt",
  "price": "$29.99",
  "category": "t-shirt",
  "highlight": "comfortable fit"}},
        {"input":"Gaming laptop with RTX 4070, 32GB RAM, $1,499"
,"output":{"name": "Gaming laptop",
  "price": "$1,499",
  "category": "Gaming laptop",
  "highlight": "RTX 4070, 32GB RAM"}}
        ]
    example_template = ChatPromptTemplate.from_messages([
        ("human", "{input}"),
        ("ai", "{output}"),
    ])

    few_shot_template = FewShotChatMessagePromptTemplate(
        example_prompt=example_template,
        examples=examples,
    )
    final_template = ChatPromptTemplate.from_messages([
        ("system", "You are  Format Teacher. Convert words illustrated output."),
        few_shot_template,
        ("human", "{input}"),
    ])
    chain = final_template | model
    result = chain.invoke({"input":"Smartphone with Snapdragon 8 Gen 3, 12GB RAM, $799" })
    try :
        json_output = json.loads(result.content)
        print(json_output)
    except ValueError as e :
        print("Invalid input",e)
    finally:
        print(f"{result.content}")

def structured_format():
    model = ChatOpenAI(
        api_key=os.getenv('API_KEY'),
        model='gpt-3.5-turbo',
    )
    structured_model = model.with_structured_output(Product)
    # example_template = ChatPromptTemplate.from_messages([
    #     ("human", "{input}"),
    #     ("ai", "{output}"),
    # ])
    # chain = example_template | structured_model
    # result = chain.invoke({"input":"Smartphone with Snapdragon 8 Gen 3, 12GB RAM, $799" })
    text = "Smartphone with Snapdragon 8 Gen 3, 12GB RAM, $799"
    result = structured_model.invoke(f"Extract person information from: {text}")
    try :
        # json_output = json.loads(result)
        print(result)
        print(f"Name: {result.name}")
        print(f"Age: {result.price}")
        print(f"Category: {result.category}")
        print(f"Stock Availiblity: {result.in_stock}")
        print(f"Rating: {result.rating}")
        print(f"Features: {result.features}")
    except ValueError as e :
        print("Invalid input",e)

if __name__ == "__main__":
    # teacher_format()
    structured_format()