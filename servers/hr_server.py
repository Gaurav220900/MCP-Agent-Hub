from mcp.server.fastmcp import FastMCP

from services.employees_services import employee_service

mcp = FastMCP("HR Server")


@mcp.tool()
def get_employee(employee_name: str):
    """
    Get complete details of an employee.
    """
    return employee_service.get_employee(employee_name)


@mcp.tool()
def get_salary(employee_name: str):
    """
    Get salary of an employee.
    """
    return employee_service.get_salary(employee_name)


@mcp.tool()
def get_manager(employee_name: str):
    """
    Get manager of an employee.
    """
    return employee_service.get_manager(employee_name)


@mcp.tool()
def get_leave_balance(employee_name: str):
    """
    Get leave balance of an employee.
    """
    return employee_service.get_leave_balance(employee_name)


if __name__ == "__main__":
    mcp.run()