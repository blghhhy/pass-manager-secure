import os
import hashlib
import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from cryptography.fernet import Fernet
from dotenv import load_dotenv

# 1. Loading the environment file
load_dotenv()

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# 2. Security Check
SECRET_KEY = os.getenv("SECRET_KEY")

if SECRET_KEY:
    print("✅ SUCCESS: .env file found and key loaded!")
else:
    print("⚠️ WARNING: .env file NOT found. Using a temporary key.")
    SECRET_KEY = Fernet.generate_key().decode()

cipher = Fernet(SECRET_KEY.encode())

# 3. Databases (Temporary)
users_db = {}
passwords_db = {}

def get_password_hash(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

# --- ROUTES ---

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/register")
async def register(username: str = Form(...), password: str = Form(...)):
    if username in users_db:
        return {"error": "User already exists"}
    users_db[username] = get_password_hash(password)
    return RedirectResponse(url="/", status_code=303)

@app.post("/add_password")
async def add_password(username: str = Form(...), service: str = Form(...), raw_pass: str = Form(...)):
    if username not in users_db:
        return {"error": "Register first!"}
    
    encrypted_pass = cipher.encrypt(raw_pass.encode()).decode()
    if username not in passwords_db:
        passwords_db[username] = []
    
    passwords_db[username].append({"service": service, "pass": encrypted_pass})
    return RedirectResponse(url="/", status_code=303)

@app.get("/decrypt/{username}/{service_name}")
async def decrypt(username: str, service_name: str):
    user_passwords = passwords_db.get(username, [])
    for item in user_passwords:
        if item["service"] == service_name:
            # Расшифровываем обратно в текст
            decrypted = cipher.decrypt(item["pass"].encode()).decode()
            return {"service": service_name, "password": decrypted}
    return {"error": "Not found"}

@app.get("/view/{username}", response_class=HTMLResponse)
async def view(request: Request, username: str):
    user_vault = passwords_db.get(username, [])
    return templates.TemplateResponse("index.html", {
        "request": request,
        "vault": user_vault,
        "user": username
    })

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)