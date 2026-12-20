from cost_calculation_method import CostCalculationMethod


class HospitalCostCalculation(CostCalculationMethod):
    def calculate_cost(self, base_cost, complexity_factor,
                       additional_charges):
        if base_cost < 0 or complexity_factor <= 0 or additional_charges < 0:
            raise ValueError("Cost inputs must be valid non-negative values")
        return (base_cost * complexity_factor) + additional_charges
