from fastapi import FastAPI
from agent import ContentAgent

app = FastAPI()
agent = ContentAgent()


@app.get("/")
def root():
    return {"msg": "Content Agent Running 🚀"}


@app.post("/generate")
def generate(topic: str):
    result = agent.run(topic)
    return result
