# main.py
import contextlib # Import contextlib for context management, thus avoiding circular imports
from fastapi import FastAPI
from echo import mcp as echo_mcp # Import the mcp instance from echo.py
from math import mcp as math_mcp # Import the mcp instance from math.py

# Define a context manager for managing the session managers
# Create a combined lifespan to manage both session managers
@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    async with contextlib.AsyncExitStack() as stack:
        await stack.enter_async_context(echo_mcp.session_manager.run())
        await stack.enter_async_context(math_mcp.session_manager.run())
        yield


app = FastAPI() # Create an instance of the FastAPI class
app.mount("/echo", echo_mcp.streamable_http_app) # Mount the echo MCP instance at the /echo path`    
app.mount("/math", math_mcp.streamable_http_app) # Mount the math MCP instance at the /math path`


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
