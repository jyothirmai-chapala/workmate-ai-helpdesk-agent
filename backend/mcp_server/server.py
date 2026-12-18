"""MCP server exposing only the approved employee leave-balance query."""
import os
import psycopg
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("workmate-employee-data")

@mcp.tool()
def get_leave_balance(employee_id: str) -> str:
    """Return the synthetic leave balance for an employee ID."""
    if not employee_id or len(employee_id) > 20 or not employee_id.replace("-", "").isalnum():
        return "Invalid employee ID."
    dsn = os.getenv("DATABASE_URL", "postgresql://workmate:workmate@localhost:5432/workmate")
    try:
        with psycopg.connect(dsn) as conn:
            row = conn.execute("SELECT employee_id, annual_leave_balance FROM employees WHERE employee_id = %s", (employee_id,)).fetchone()
        if not row:
            return "No employee record found for that ID."
        return f"Employee {row[0]} has {row[1]} annual leave days remaining."
    except Exception:
        return "Employee database is unavailable."

if __name__ == "__main__":
    mcp.run(transport="stdio")
