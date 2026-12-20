from dataclasses import dataclass


@dataclass(frozen=True)
class CostEstimate:
    estimate_id: str
    amount: float
    calculation_method: str


class TreatmentCostEstimator:
    def __init__(self, calculation_method):
        if calculation_method is None:
            raise ValueError("A calculation method is required")
        self._calculation_method = calculation_method

    def estimate(self, base_cost, complexity_factor=1.0,
                 additional_charges=0):
        return self._calculation_method.calculate_cost(
            base_cost, complexity_factor, additional_charges
        )


class InitialTreatmentCostEstimator(TreatmentCostEstimator):
    def create_estimate(self, estimate_id, base_cost,
                        complexity_factor=1.0, additional_charges=0):
        amount = self.estimate(
            base_cost, complexity_factor, additional_charges
        )
        return CostEstimate(
            estimate_id=estimate_id,
            amount=round(amount, 2),
            calculation_method=type(self._calculation_method).__name__
        )
