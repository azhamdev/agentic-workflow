from fastapi import FastAPI
from dotenv import load_dotenv


load_dotenv()

app = FastAPI()

@app.post("/research")
def do_research():
    return {}