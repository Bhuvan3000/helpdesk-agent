import os

import psycopg
from mcp.server.fastmcp import FastMCP
from psycopg.rows import dict_row

mcp = FastMCP("hr-postgres")


def query(sql, *params):
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        return conn.execute(sql, params).fetchall()


@mcp.tool()
def get_employee(employee_id: str) -> list[dict]:
    """Get name, department and manager for an employee ID such as E102."""
    return query("SELECT * FROM employees WHERE id = %s", employee_id.upper())


@mcp.tool()
def get_leave_balance(employee_id: str) -> list[dict]:
    """Get total, used and remaining leave days per type for an employee ID."""
    return query(
        "SELECT leave_type, total, used, total - used AS remaining "
        "FROM leave_balances WHERE employee_id = %s ORDER BY leave_type",
        employee_id.upper(),
    )


if __name__ == "__main__":
    mcp.run()
