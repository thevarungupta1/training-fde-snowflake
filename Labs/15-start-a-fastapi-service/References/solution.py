from fastapi import FastAPI

app = FastAPI(title="Facilities")

@app.get("/")
def welcome():
    return {"message": "Work Order API"}

@app.get("/health")
def health():
    return {"status": "healthy"}
