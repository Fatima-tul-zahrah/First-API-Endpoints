from fastapi import FastAPI

# Create the server application instance
app = FastAPI()

# Endpoint 1: The Home Page
@app.get("/")
def home():
    return {"message": "Hello, world! This is my very first API endpoint."}

# Endpoint 2: A Status Check
@app.get("/status")
def check_status():
    return {"status": "success", "internship_track": "Backend AI Engineering"}