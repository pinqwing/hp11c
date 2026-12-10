from engine.calculator import HP11C
from engine import *

from _testCase import CustomTestCase
        

class TestManualPreface(CustomTestCase):
        
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        
    def calculator(self, x=0, y=0, z=0, t=0):
        calculator = HP11C()
        for x in (t, z, y, x):
            calculator.enter(x)
        return calculator
    
    
    def test_page_10(self):
        def test(op1, op2, operator, outcome):
            clc.enter(op1)
            clc.enter(op2)
            clc.execute(operator)
            self.assertEqual(clc.x, outcome)
            
        clc = self.calculator()
            
        test (9, 6, CF_operatorPlus, 15)
        test (9, 6, CF_operatorMin, 3)
        test (9, 6, CF_operatorMul, 54)
        test (9, 6, CF_operatorDiv, 1.5)

    def test_page_11(self):
        clc = self.calculator()
        clc.enter(15)
        clc.enter(30)
        clc.execute(CF_operatorMul)
        self.assertEqual(clc.x, 450., "AxT")
        clc.enter(0.47)
        clc.execute(CF_operatorMul)
        self.assertEqual(clc.x, 211.5, "heat loss/h")
        clc.execute(CF_backarrow)
        self.assertEqual(clc.x, 0.0, "clear display")
            
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit() # (testOnly=TestCalculator.test_enterExponent)
