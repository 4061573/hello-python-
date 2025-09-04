from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
import subprocess
from llama_cpp import Llama

app = FastAPI()

# Llama modelini başlat
llm = Llama(model_path="/home/ilknur/llama-models/tinyllama.gguf", n_ctx=512)

# Kullanıcıdan gelen JSON yapısı
class QueryRequest(BaseModel):
    username: str
    password: str
    prompt: str

def authenticate_user(username: str, password: str) -> bool:
    """
    PAM tabanlı sistem doğrulama.
    """
    try:
        result = subprocess.run(
            ['su', '-', username, '-c', 'true'],
            input=password.encode(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return result.returncode == 0
    except Exception as e:
        print(f"Hata: {e}")
        return False

@app.post("/chat")
def chat(request: QueryRequest):
    if not authenticate_user(request.username, request.password):
        raise HTTPException(status_code=401, detail="Authentication failed")

    output = llm.create_chat_completion(
        messages=[
            {"role": "user", "content": request.prompt}
        ]
    )
    return {"response": output['choices'][0]['message']['content']}

