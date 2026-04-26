from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def ping():
    return {"message": "health check successful"}


@app.get("/hello")
async def hello():
    return {"message": "Hello, World!"}


@app.get("/goodbye")
async def goodbye():
    return {"message": "Goodbye, World!"}
