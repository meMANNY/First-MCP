from fastapi import FastAPI
from fastapi_mcp import FastApiMCP


app = FastAPI(title = "Calculator API")

@app.post("/multiply")

def multiply(a: float, b: float) -> float:
    """Multiply two numbers"""
    result = a * b
    return {"result": result}


@app.post("/add")
def add(a: float, b: float) -> float:
    """Add two numbers"""
    result = a + b
    return {"result": result}
    
@app.post("/subtract")
def subtract(a: float, b: float) -> float:
    """Subtract two numbers"""
    result = a - b
    return {"result": result}

@app.post("/divide")
def divide(a: float, b: float) -> float:
    """Divide two numbers"""
    result = a / b
    return {"result": result}

mcp = FastApiMCP(app = app, name = "calculator mcp")
mcp.mount_http()



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(mcp, host="localhost", port=8000)

