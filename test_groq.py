from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

#Load environment variables from .env file
load_dotenv()

#Initialize the Groq model
llm = ChatGroq(
    model_name="openai/gpt-oss-20b", temperature=0
)

# Send test question
response = llm.invoke("What is Artificial Intelligence? Answer in one sentence.")

# Display response
print("Groq API Connection Successful!")
print("Model Response:")
print(response.content)