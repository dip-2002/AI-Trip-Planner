from utils.expense_calculator import Calculator
from typing import List
from langchain.tools import tool


class CalculatorTool:
    def __init__(self):
        self.calculator = Calculator()
        self.calculator_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the calculator tool"""

        @tool
        def estimate_total_hotel_cost(price_per_night: str, total_days: str) -> float:
            """
            Calculate total hotel cost.
            """
            return self.calculator.multiply(
                float(price_per_night),
                float(total_days)
            )

        @tool
        def calculate_total_expense(
            hotel_cost: float = 0,
            food_cost: float = 0,
            transportation_cost: float = 0,
            activity_cost: float = 0,
            miscellaneous_cost: float = 0,
        ) -> float:
            """
            Calculate total expense of the trip.
            """
            return self.calculator.calculate_total(
                hotel_cost,
                food_cost,
                transportation_cost,
                activity_cost,
                miscellaneous_cost,
            )

        @tool
        def calculate_daily_expense_budget(total_cost: str, days: str) -> float:
            """
            Calculate daily expense budget.
            """
            return self.calculator.calculate_daily_budget(
                float(total_cost),
                int(days)
            )

        return [
            estimate_total_hotel_cost,
            calculate_total_expense,
            calculate_daily_expense_budget,
        ]