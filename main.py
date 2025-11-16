from fastapi import FastAPI
import uvicorn 


@app.get("/")
async def root():
    return {"message": "Hello World"}


app=FastAPI()


if __name__ == "__main__":
    app.run(debug=True)