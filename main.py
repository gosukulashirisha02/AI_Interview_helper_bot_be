from fastapi import FastAPI,Request
from openai import OpenAI
import os





app=FastAPI()

@app.get("/")
def home():
    return{
        "msg":"you are on home"
    }

client=OpenAI(
    api_key=os.getenv("GROQ_AP_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
         

@app.post("/generate")
async def prompt_rec_function(req:Request):
    data=await req.json()
    p=data["prompt"]
    
    
    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
            "role":"user",
            "content":p
            }
        ]
    )
    
    return{
        "object":response.choices[0].message.content
    }
