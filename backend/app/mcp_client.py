"""MCP stdio client for employee-specific PostgreSQL data."""
import os
from contextlib import asynccontextmanager
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

@asynccontextmanager
async def employee_tool_session():
    params = StdioServerParameters(
        command=os.getenv("PYTHON_EXECUTABLE", "python"),
        args=["-m", "mcp_server.server"],
        env=os.environ.copy(),
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            yield session

async def get_leave_balance(employee_id: str):
    try:
        async with employee_tool_session() as session:
            result = await session.call_tool("get_leave_balance", {"employee_id": employee_id})
            return result.content[0].text if result.content else "No employee data returned."
    except Exception:
        return None
