from fastapi import FastAPI


app = FastAPI()


@app.get("/api/health")
def health():
    return {"success":True,"message":"Server connected successfully","health":"100%"}

