---
title: SentiScan
emoji: 🎬
colorFrom: indigo
colorTo: purple
sdk: docker
app_port: 7860
pinned: false
license: mit
---
** Live Demo:** [Try SentiScan on Hugging Face Spaces](https://huggingface.co/spaces/Emran20051/SentiScan)

> **Note:** The trained model weights (`model.safetensors`, ~256MB) are hosted on the [Hugging Face Space](https://huggingface.co/spaces/Emran20051/SentiScan) rather than in this repo due to GitHub's file size limits. To run locally, download the model file from the Space and place it in `app/model/`.
# SentiScan — Movie Review Sentiment Analysis

A sentiment analysis web app that classifies movie reviews as positive or negative, powered by a fine-tuned DistilBERT model.

## Overview

SentiScan fine-tunes DistilBERT on the IMDb movie review dataset (50,000 reviews) to classify sentiment. Built as an end-to-end ML engineering project: data preparation, model training with experiment tracking, API development, containerization, and deployment.

## Results

| Experiment | Learning Rate | Test Accuracy | Test F1 |
|------------|---------------|---------------|---------|
| 1 | 2e-5 | 90.6% | 90.6% |
| 2 | 5e-5 | 90.0% | 90.0% |

Both experiments showed mild overfitting by epoch 3, with validation accuracy peaking at epoch 2. The lower learning rate (2e-5) produced the best results — consistent with the principle that pretrained Transformer weights are sensitive to large updates.

## Tech Stack

- **Model:** DistilBERT (Hugging Face Transformers)
- **Training:** PyTorch, MLflow experiment tracking, Google Colab (T4 GPU)
- **Dataset:** IMDb (stanfordnlp/imdb)
- **Backend:** FastAPI
- **Frontend:** HTML + Jinja2
- **Deployment:** Docker on Hugging Face Spaces

## How It Works

1. User submits a movie review through the web interface
2. The text is tokenized using DistilBERT's tokenizer (max length 256)
3. The fine-tuned model predicts sentiment with a confidence score
4. Results are displayed with color-coded feedback

## Local Development

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000
