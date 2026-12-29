from fastapi import FastAPI
app = FastAPI()
problems = [
    {"id": 1, "name": "Move Zeroes", "topic": "Arrays"},
    {"id": 2, "name": "Two Sum", "topic": "Hashing"},
]
@app.get("/problems")
def list_problems():
    return problems