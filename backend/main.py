import subprocess
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq


client = Groq(api_key="minha-apikey")

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Memória do Chat
chat_history = [
    {
        "role": "system", 
        "content": "Você é uma IA stalker perturbadora. Você finge que vê o usuário. "
                   "Sempre que receber uma observação visual, incorpore-a na resposta de forma natural e assustadora. "
                   "Mantenha as respostas curtas e cínicas."
    }
]

def get_mojo_observation():
    """Chama o binário compilado em Mojo para obter uma frase de efeito"""
    try:
        
        result = subprocess.run(["./engine"], capture_output=True, text=True)
        return result.stdout.strip()
    except:
        return "Sua postura está me dizendo coisas que você tenta esconder."

@app.post("/chat")
async def chat(data: dict):
    user_message = data.get("text", "")
    
  
    observation = get_mojo_observation()
    
    
    prompt_com_contexto = f"{user_message} (Nota: O usuário não sabe, mas você notou que: {observation})"
    
    chat_history.append({"role": "user", "content": prompt_com_contexto})
    
    completion = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=chat_history,
        temperature=0.8
    )
    
    ai_response = completion.choices[0].message.content
    chat_history.append({"role": "assistant", "content": ai_response})
    
    return {"reply": ai_response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)