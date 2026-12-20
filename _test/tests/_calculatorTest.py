from engine import *
from engine.calculator import HP11C
from _testCase import CustomTestCase


FN_NOP = CalculatorFunction.spawn("NOP", __exec__ = lambda this: None)  # @UndefinedVariable
_Number_ = type(Number(0))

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


    def _checkRegisters(self, clc, x, y = None, z = None, t = None, places = 4, location = ""):
        self.assertAlmostEqual(clc.x, Number(x), places, f'x ({clc}) {location}')
        if y is not None:
            self.assertAlmostEqual(clc.y, Number(y), places, f'y ({clc}) {location}')
        if z is not None:
            self.assertAlmostEqual(clc.z, Number(z), places, f'z ({clc}) {location}')
        if t is not None:
            self.assertAlmostEqual(clc.t, Number(t), places, f't ({clc}) {location}')
    
    
    def _unifyArguments(self, first, second):
        if isinstance(first, _Number_) and not isinstance(second, _Number_):
            second = Number(second)
        if isinstance(second, _Number_) and not isinstance(first, _Number_):
            first  = Number(first)
        return first, second
    
    
    def assertEqual(self, first, second, msg=None):
        first, second = self._unifyArguments(first, second)
        super().assertEqual(first, second, msg)
     
        
    def assertAlmostEqual(self, first, second, places=None, msg=None, delta=None):
        first, second = self._unifyArguments(first, second)
        super().assertAlmostEqual(first, second, places, msg, delta)
     
        