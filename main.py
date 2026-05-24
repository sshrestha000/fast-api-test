from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.price import router as prices_router

app = FastAPI()

# Allow React to talk to FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prices_router)

@app.get("/health")
def health_check():
    return {"status": "Ok"}