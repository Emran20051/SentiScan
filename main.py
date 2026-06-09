from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import torch
from transformers import DistilBertForSequenceClassification, DistilBertTokenizer

app = FastAPI(title="SentiScan")
templates = Jinja2Templates(directory="templates")

# Load the trained model and tokenizer once at startup
MODEL_PATH = "app/model"
model = DistilBertForSequenceClassification.from_pretrained(MODEL_PATH)
tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
model.eval()

LABELS = {0: "NEGATIVE", 1: "POSITIVE"}


def predict_sentiment(text: str):
    # Tokenize the input the same way as training
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=256,
        padding="max_length"
    )

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)[0]
        pred = torch.argmax(probs).item()
        confidence = probs[pred].item()

    return LABELS[pred], confidence


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/predict", response_class=HTMLResponse)
def predict(request: Request, review: str = Form(...)):
    sentiment, confidence = predict_sentiment(review)
    return templates.TemplateResponse(request, "index.html", {
        "review": review,
        "sentiment": sentiment,
        "confidence": f"{confidence * 100:.1f}%"
    })
    