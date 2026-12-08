# import fastapi
from fastapi import FastAPI
# import router
from app.routes import router


app = FastAPI(
    title="FastAPI model API",
    description="This is a FastAPI model API for serving machine " \
    "learning models.",
)


app.include_router(
    router=router,
    prefix="/models"
)

app.get("/")
def home():
    return {"message": "Welcome to the Wine Quality model API!"}