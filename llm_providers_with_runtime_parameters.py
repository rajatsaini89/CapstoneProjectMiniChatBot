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
def run_openai(message, model, temp, max_tokens, top_p):
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    response = client.chat.completions.create(model=model,
        messages=message,
        max_tokens=config['openai'].get("max_tokens", max_tokens),
        temperature=config['openai'].get("temperature", temp),
        top_p=config['openai'].get("top_p", top_p)
    )

    return response.choices[0].message.content.strip()

def run_gemini(message,model,temp, max_tokens, top_p):
    genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
    model = genai.GenerativeModel(model)

    response = model.generate_content(
        message,
        generation_config={
            "max_output_tokens": config['gemini'].get("max_tokens", max_tokens),
            "temperature": config['gemini'].get("temperature", temp),
            "top_p": config['gemini'].get("top_p", top_p) 
        }
       
    )
    return response.text.strip()

def run_ollama(messages, model,temp, max_tokens, top_p):
    response = ollama.chat(model=model, messages=messages, options={
        "temperature": temp,
        "max_tokens": max_tokens,
        "top_p": top_p
    })
    return response["message"]["content"].strip()


#router function

    
def run_llm_with_runtime_params(history, model, temp, max_tokens, top_p):
    model_info = model.split(":")
    if len(model_info) != 2:
        return "Invalid model format. Use 'provider:model_name'"
        

    provider = model_info[0]
    if provider == "openai":
        return run_openai(history, model_info[1],temp, max_tokens, top_p)
    elif provider == "gemini":
        conversation_text = "\n".join(
            f"{m['role']}: {m['content']}" for m in history
        )
        return run_gemini(conversation_text, model_info[1],temp, max_tokens, top_p)
    elif provider == "ollama":
        return run_ollama(history, model_info[1],temp, max_tokens, top_p)
    else:
        return "Invalid provider specified"