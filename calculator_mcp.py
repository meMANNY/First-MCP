from fastmcp import FastMCP

mcp = FastMCP(name = "calculator")

@mcp.tool()

def multiply(a: float,b: float) -> float:
    """Multiply two numbers
    
    args: a(float): The first number

        b(float): The second number

    returns float: The product of the two numbers
    
    """

    return a * b


@mcp.tool(
    name = "add",
    description = "Add two numbers",
    tags = ["math","arithmetic"],
)

def add(a: float, b: float) -> float:
    """Add two numbers
    
    args: a(float): The first number
        b(float): The second number

    returns float: The sum of the two numbers
    """
    return a + b

@mcp.tool(
    name = "subtract",
    description = "Subtract two numbers",
    tags = ["math","arithmetic"],
)
def subtract(a: float, b: float) -> float:
    """Subtract two numbers
    
    args: a(float): The first number
        b(float): The second number
    """
    return a - b

@mcp.tool(
    name = "divide",
    description = "Divide two numbers",
    tags = ["math","arithmetic"],
)
def divide(a: float, b: float) -> float:
    """Divide two numbers
    
    args: a(float): The first number
        b(float): The second number
    """
    return a / b

if __name__ == "__main__":
    mcp.run()
