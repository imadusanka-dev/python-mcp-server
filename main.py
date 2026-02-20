from mcp.server.fastmcp import FastMCP
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='mcp_server.log',
    filemode='a'
)

logger = logging.getLogger(__name__)
mcp = FastMCP("add_integers")

class MCPError(Exception):
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")

@mcp.tool()
def add(a: int, b: int) -> int:
    '''
    Add two integers and return the sum
    
    Args:
        a: First Integer
        b: Second Integer

    Returns:
        The sum of a and b
    '''
    logger.info(f"Adding {a} and {b}")
    result = a + b
    logger.info(f"Result is {result}")
    return result

@mcp.tool()
def divide(a: int, b: int) -> float:
    '''
    Divide two integers
    
    Args:
        a: The numerator
        b: The denominator

    Returns:
        The result of the division
    '''
    if b == 0:
        raise MCPError(code=400, message="Division by zero is not allowed")
    return a / b

if __name__ == "__main__":
    mcp.run(transport='stdio')
