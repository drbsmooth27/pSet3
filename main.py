from fastapi import FastAPI
import joblib 
from pydantic import BaseModel
import pandas as pd

class MovieReview(BaseModel):
    review: str

app = FastAPI(title="Leo's Movie AI API")

# Load Leo's AI Model
def loadMLmodel():
    model = joblib.load('sentiment_model.pkl')
    return model

model = loadMLmodel()

# Health Check to verify the API is running
@app.get("/health")
def healthCheck():
    return {"status": "ok"}


# Predict Sentiment
@app.post("/predict")
def predictSentiment(request: MovieReview):
    prediction = model.predict([request.review])
    return {"sentiment": prediction[0]}


# Predict Sentiment and display probbility
@app.post("/predict_proba")
def predictSentimentWithProba(request: MovieReview):
    prediction = model.predict([request.review])
    probabilities = model.predict_proba([request.review])

    negProb = (probabilities[0][0]) * 100
    posProb = (probabilities[0][1]) * 100

    if prediction[0] == "positive":
        rtnMessage = {"sentiment": prediction[0], "probability":f"{posProb:.2f}%"}
    else:
        rtnMessage = {"sentiment": prediction[0], "probability":f"{negProb:.2f}%"}
    
    return rtnMessage

# Return an example from the dataset
@app.get("/example")
def returnExampleReview():
    #load data
    imdbDataset = pd.read_csv("IMDB Dataset.csv")
    randomRow = imdbDataset.sample(n=1).iloc[0]
    return {"review": randomRow[0]}