from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# MODEL TRAINING
df = pd.read_csv("housing.csv")
X = df[['area', 'bedrooms', 'bathrooms', 'parking', 'stories']]
y = df['price']

model = LinearRegression()
model.fit(X, y)
pickle.dump(model, open("model.pkl", "wb"))

@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/style.css")
def get_css():
    return FileResponse("style.css", media_type="text/css")

@app.get("/script.js")
def get_js():
    return FileResponse("script.js", media_type="application/javascript")

@app.get("/predict")
def predict(area: float, bedrooms: int, bathrooms: int, parking: int, stories: int):
    model = pickle.load(open("model.pkl", "rb"))
    pred = model.predict([[area, bedrooms, bathrooms, parking, stories]])[0]
    return JSONResponse({"predicted_price": round(pred, 2)})
