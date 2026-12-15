from engine import *
from engine.calculator import HP11C
from _testCase import CustomTestCase


FN_NOP = CalculatorFunction.spawn("NOP", __exec__ = lambda this: None)  # @UndefinedVariable


class CalculatorTestcase(CustomTestCase):
    persistentCalculator = False
    
    
    def __init__(self, *args):
        super().__init__(*args)
        self._calculator = None
        FN_NOP.__exec__  = lambda this: self.skipTest("not implemented")


    def calculator(self, x=0, y=0, z=0, t=0):
        if self._calculator is not None:
            return self._calculator
        
        else:
            calculator = HP11C()
            calculator.push((x, y, z, t))
            if self.persistentCalculator:
                self._calculator = calculator
            return calculator


    def _checkRegisters(self, clc, x, y, z, t):
        self.assertEqual([x, y, z, t], list(clc), "expected stack differs from realized stack")


    
        