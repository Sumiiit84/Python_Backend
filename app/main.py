from fastapi import FastAPI

app = FastAPI(title = 'Student API')

@app.get("/")
def home():
    return{
        "message": "welcome to student API"
    }
@app.get("/Healthy")
def home():
    return{
         "message" : "server is healthy"
    }
   