from abc import ABC, abstractmethod

class ShippingStrategy(ABC):
    @abstractmethod
    def calculate(self, weight):
        pass

class StandardShipping(ShippingStrategy):
    def calculate(self, weight):
        return weight * 1.5

class ExpressShipping(ShippingStrategy):
    def calculate(self, weight):
        return weight * 3.0

class OvernightShipping(ShippingStrategy):
    def calculate(self, weight):
        return weight * 5.0

class FreeShipping(ShippingStrategy):
    def calculate(self, weight):
        return 0.0

class ShippingCalculator:
    def __init__(self, strategy: ShippingStrategy):
        self.strategy = strategy

    def calculate(self, weight):
        return self.strategy.calculate(weight)

