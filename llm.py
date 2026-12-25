import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("OPENAI_API_KEY")

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def ask_llm(request):

    response = client.responses.create(
        model="gpt-5.5",                                                                                #model
        instructions="You are a study assistant that helps summarize concepts and generate questions",  #instruct AI its role and the answer way
        input= request                                                                                  #sample input
    )
    return response




