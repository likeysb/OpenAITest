from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-6.3-astra",
    instructions="You are a coding assistant for mathematical computation in python",
    input="Create a python script that uses the networkx and svgwrite packages/libraries to make an svg file for a user input adjacency matrix. Put this file in the same directory as this script.",
)

print(response.output_text)