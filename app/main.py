
from fastapi import FastAPI

from app.routers import users, tasks


app = FastAPI(
    title="TaskFlow API",
    description="A simple Task Management API",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(tasks.router)







































































