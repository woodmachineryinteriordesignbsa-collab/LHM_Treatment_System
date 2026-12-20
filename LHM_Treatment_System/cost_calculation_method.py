from abc import ABC, abstractmethod


class CostCalculationMethod(ABC):
    @abstractmethod
    def calculate_cost(self, base_cost, complexity_factor,
                       additional_charges):
        pass
