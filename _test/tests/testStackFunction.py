from engine import *

from tests._calculatorTest import CalculatorTestcase



class TestStackFunction(CalculatorTestcase):
        
    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        
    def test_basic(self): 
        clc = self.calculator(6.0, 7.0, 8.0, 9.0)
        self._checkRegisters(clc, 6.0, 7.0, 8.0, 9.0)

        
    def test_clear(self): 
        clc = self.calculator(6.0, 7.0, 8.0, 9.0)
        fn = CF_clearStatistics
        clc.execute(fn)
        self._checkRegisters(clc, 0.0, 0.0, 0.0, 0.0)


        
        
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit()
