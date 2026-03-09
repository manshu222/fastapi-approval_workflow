from fastapi import FastAPI
from routers import tasks
app = FastAPI(docs_url="/api/docs")

app.include_router(tasks.router)