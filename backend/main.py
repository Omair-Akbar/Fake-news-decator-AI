from fastapi import FastAPI
from pydantic import BaseModel
from model import FakeNewsModel

app = FastAPI(title="Fake News Detection API")
model = FakeNewsModel()

class ArticleRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    prediction: str
    confidence: float
    reason: str

@app.post("/predict", response_model=PredictionResponse)
async def predict_news(request: ArticleRequest):
    result = model.predict(request.text)
    return PredictionResponse(**result)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
