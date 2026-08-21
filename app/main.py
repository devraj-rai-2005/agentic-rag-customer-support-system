from fastapi import FastAPI

from api.routes import router


app = FastAPI(
    title="Agentic Customer Support"
)

app.include_router(router)


@app.get("/")
def root():

    return {
        "status": "running"
    }