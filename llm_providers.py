import os
import ollama
import json
from openai import OpenAI
import google.generativeai as genai
from dotenv import load_dotenv

import warnings
warnings.filterwarnings("ignore")

load_dotenv()

with open('config.json', 'r') as f:
    config = json.load(f)

#Open Ai Function
def run_openai(message):
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    response = client.chat.completions.create(model=config["openai"]["model"],
        messages=message,
        max_tokens=config['openai'].get("max_tokens", 200),
        temperature=config['openai'].get("temperature", 0.7),
        top_p=config['openai'].get("top_p", 0.9)
    )

    return response.choices[0].message.content.strip()

def run_gemini(message):
    genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
    model = genai.GenerativeModel(config['gemini']["model"])

    response = model.generate_content(
        message,
        generation_config={
            "max_output_tokens": config['gemini'].get("max_tokens", 200),
            "temperature": config['gemini'].get("temperature", 0.7),
            "top_p": config['gemini'].get("top_p", 0.9) 
        }
       
    )
    return response.text.strip()

def run_ollama(messages):
    model = config['ollama']["model"]
    response = ollama.chat(model=model, messages=messages, options={
        "temperature": config['ollama'].get("temperature", 0.7),
        "max_tokens": config['ollama'].get("max_tokens", 200),
        "top_p": config['ollama'].get("top_p", 0.9)
    })
    return response["message"]["content"].strip()


#router function
def run_llm(history):
    provider = config["provider"]
    if provider == "openai":
        return run_openai(history)
    elif provider == "gemini":
        conversation_text = "\n".join(
            f"{m['role']}: {m['content']}" for m in history
        )
        return run_gemini(conversation_text)
    elif provider == "ollama":
        return run_ollama(history)
    else:
        return "Invalid provider specified in config.json"