from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from logic import analyze_ingredients_logic
import os

app = FastAPI(title="NutriSights Backend")

# Enable CORS (Good practice, even if serving locally)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount Static Files
app.mount("/static", StaticFiles(directory="static"), name="static")

class IngredientsRequest(BaseModel):
    ingredients: str
    user_profile: dict

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.post("/analyze")
def analyze_ingredients(request: IngredientsRequest):
    try:
        result = analyze_ingredients_logic(request.ingredients, request.user_profile)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
