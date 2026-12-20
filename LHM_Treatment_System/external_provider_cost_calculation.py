from cost_calculation_method import CostCalculationMethod


class ExternalProviderCostCalculation(CostCalculationMethod):
    def __init__(self, provider_fee):
        if provider_fee < 0:
            raise ValueError("Provider fee cannot be negative")
        self.__provider_fee = provider_fee

    def calculate_cost(self, base_cost, complexity_factor,
                       additional_charges):
        if base_cost < 0 or complexity_factor <= 0 or additional_charges < 0:
            raise ValueError("Cost inputs must be valid non-negative values")
        return (
            (base_cost * complexity_factor)
            + additional_charges
            + self.__provider_fee
        )
