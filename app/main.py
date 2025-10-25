from fastapi import FastAPI
from app.routers.routes import router

app = FastAPI(title="Distributed Order Processing System")
app.include_router(router)
