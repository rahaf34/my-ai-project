from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from Azure!", "status": "running"}

@app.get("/predict")
def predict(input_value: int):
    result = input_value * 2
    return {"input": input_value, "prediction": result}
