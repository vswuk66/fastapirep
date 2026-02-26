from fastapi import FastAPI

app = FastAPI()


@app.get("/userinfo")
def health():
    return {"Name": "John", "Age": 30, "City": "New York"}

@app.get("/productinfo")
def root():
    return {"Product": "Laptop", "Price": 1000, "Quantity": 10}



