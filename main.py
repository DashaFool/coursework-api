from fastapi import FastAPI
import datetime

app = FastAPI(title="Coursework CI/CD API")

@app.get("/")
def root():
    return {"message": "Pipeline test successful", 
            "time": datetime.datetime.now().isoformat()}

@app.get("/health")
def health():
    return {"status": "ok"}
