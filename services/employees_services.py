import json
from pathlib import Path


class EmployeeService:

    def __init__(self):
        data_path = Path(__file__).parent.parent / "data" / "employee.json"

        with open(data_path, "r") as file:
            self.employees = json.load(file)

    def _find_employee(self, employee_name: str):

        employee_name = employee_name.lower()

        for employee in self.employees:

            if employee["name"].lower() == employee_name:
                return employee

        return None

    def get_employee(self, employee_name: str):

        employee = self._find_employee(employee_name)

        if employee is None:
            return f"{employee_name} not found."

        return employee

    def get_salary(self, employee_name: str):

        employee = self._find_employee(employee_name)

        if employee is None:
            return f"{employee_name} not found."

        return {
            "name": employee["name"],
            "salary": employee["salary"]
        }

    def get_manager(self, employee_name: str):

        employee = self._find_employee(employee_name)

        if employee is None:
            return f"{employee_name} not found."

        return {
            "name": employee["name"],
            "manager": employee["manager"]
        }

    def get_leave_balance(self, employee_name: str):

        employee = self._find_employee(employee_name)

        if employee is None:
            return f"{employee_name} not found."

        return {
            "name": employee["name"],
            "leave_balance": employee["leave_balance"]
        }


employee_service = EmployeeService()
