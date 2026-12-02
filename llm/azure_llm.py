from openai import OpenAI, AzureOpenAI
from dotenv import load_dotenv
from llm.azure_openai import get_openai_client
import os

load_dotenv(override=True)

endpoint = os.environ["AZURE_OPENAI_CHAT_ENDPOINT"]
api_key = os.environ["AZURE_OPENAI_API_KEY"]
api_version = os.environ["AZURE_OPENAI_API_VERSION"]
deployment_name = os.environ["AZURE_OPENAI_API_CHAT_DEPLOYMENT"]

print("Endpoint:", os.getenv("AZURE_OPENAI_CHAT_ENDPOINT"))
print("API key exists:", bool(os.getenv("AZURE_OPENAI_API_KEY")))
print("Deployment:", os.getenv("AZURE_OPENAI_API_CHAT_DEPLOYMENT"))

# client = AzureOpenAI(
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
#     azure_endpoint=os.getenv("AZURE_OPENAI_CHAT_ENDPOINT")
# )

# client = AzureOpenAI(
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
#     azure_endpoint=os.getenv("AZURE_OPENAI_CHAT_ENDPOINT")
# )

client = get_openai_client()

print("Configured endpoint:", endpoint)
print("Client base URL:", client.base_url)
print("Deployment:", deployment_name)

response = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ]
)

print(f"answer: {response.choices[0].message.content}")
