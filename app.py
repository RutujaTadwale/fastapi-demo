from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "CI/CD Suspense Movie Running Successfully 🚀"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}