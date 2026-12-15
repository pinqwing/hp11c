from engine.calculator import HP11C, ErrorCondition
from engine import *

from _testCase import CustomTestCase
        

class TestManualSection1(CustomTestCase):
        
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        
    def calculator(self, x=0, y=0, z=0, t=0):
        calculator = HP11C()
        for x in (t, z, y, x):
            calculator.enter(x)
        return calculator
    
    
    def test_page_17(self):
        clc = self.calculator(12345)
        self.assertEqual(clc.x, 12345)
        self.assertNotIn("-", clc.primaryDisplay())
        clc.execute(CF_changeSign)
        self.assertEqual(clc.x, -12345)
        self.assertIn("-", clc.primaryDisplay())
        clc.execute(CF_changeSign)
        self.assertEqual(clc.x, 12345)

        clc.execute(CF_squareRoot)
        self.assertAlmostEqual(clc.x, 111.1081, 4)
        clc.execute(CF_backarrow)
        self.assertEqual(clc.x, 0.0)
        


    def test_page_18(self):
        clc = self.calculator()
        clc.execute(CF_number_1)
        clc.execute(CF_number_2)
        clc.execute(CF_number_3)
        clc.execute(CF_number_4)
        clc.execute(CF_number_5)
        self.assertEqual(clc.x, 12345)
        clc.execute(CF_backarrow)
        clc.execute(CF_backarrow)
        self.assertEqual(clc.x, 123)
        clc.execute(CF_number_9)
        self.assertEqual(clc.x, 1239)
        
        clc.enter(1E99)
        clc.execute(CF_square)
        self.assertEqual(" 9.999999 99", clc.primaryDisplay(), "positive overflow")
        clc.setPrefixed()
        self.assertEqual("9999999999", clc.primaryDisplay())
        clc.setPrefixed(False)
        
        clc.enter(1E99)
        clc.enter(-1E99)
        clc.execute(CF_operatorMul)
        self.assertEqual("-9.999999 99", clc.primaryDisplay(), "negative overflow")
        clc.setPrefixed()
        self.assertEqual("9999999999", clc.primaryDisplay())


    def test_page_19(self):
        clc = self.calculator(-4)
        with self.assertRaises(ErrorCondition) as e:
            clc.inputByTag("sqrt")
        self.assertEqual(e.exception.nr, 0)        
        
        
    def test_page_21(self):
        clc = self.calculator()
        clc.inputByTag("f")
        clc.inputByTag("chs")
        self.assertAlmostEqual(clc.x, 3.141592, 5)
        clc.inputByTag("chs")
        self.assertAlmostEqual(clc.x, -3.141592, 5)
        clc.inputByTag("g")
        clc.inputByTag("chs")
        self.assertAlmostEqual(clc.x, 3.141592, 5)
        
        clc.execute(CF_clearStatistics)
        key = 'n'
        clc.inputByKey(key, None, shiftKey = True, ctrlKey = False, altKey = False)
        self.assertAlmostEqual(clc.x, 3.141592, 5)
        clc.inputByKey(key, None, shiftKey = False, ctrlKey = False, altKey = False)
        self.assertAlmostEqual(clc.x, -3.141592, 5)
        clc.inputByKey(key, None, shiftKey = False, ctrlKey = False, altKey = True)
        self.assertAlmostEqual(clc.x, 3.141592, 5)

    
    
    def test_page_22_24(self):
        def test(op1, op2, operator, outcome):
            clc.enter(op1)
            clc.enter(op2)
            clc.execute(operator)
            self.assertAlmostEqual(clc.x, outcome, 4)
            
        clc = self.calculator()
            
        test (2, 3, CF_operatorDiv, 0.6667)
        test (10, 3, CF_operatorMin, 7)
        test (3, 10, CF_operatorMin, -7)
        test (10, 3, CF_operatorDiv, 3.3333)
        test (3, 10, CF_operatorDiv, 0.3000)
        test (2, 3 , CF_operatorPower, 8)
        test (6, 7 , CF_operatorPlus, 13)
        test (9, 3 , CF_operatorMin, 6)
        clc.execute(CF_operatorMul)
        self.assertEqual(clc.x, 78)
        

    def test_page_25(self):
        pls = CF_operatorPlus
        min = CF_operatorMin
        mul = CF_operatorMul
        div = CF_operatorDiv
        sqt = CF_squareRoot 
        
        def calc(op1, operator, op2):
            # print(op1, op2)
            if isinstance(op1, tuple):
                op1 = calc(*op1)
            if isinstance(op2, tuple):
                op2 = calc(*op2)
            clc.enter(op1)
            clc.enter(op2)
            clc.execute(operator)
            return clc.x
            
        def test(op1, operator, op2, outcome):
            calc(op1, operator, op2)
            self.assertAlmostEqual(clc.x, outcome, 4)
            
        clc = self.calculator()
        test((16, mul, 38), min, (13, mul, 11), 465)
        test((27, pls, 63), div, (33, mul,  9), 0.3030)
        test(( 4, mul, (17, min, 12)), div, (10, min, 5), 4)
        
        clc.enter(16.38)
        clc.enter(0.55)
        clc.execute(mul)
        clc.execute(sqt)
        clc.enter(0.05)
        clc.execute(div)
        self.assertAlmostEqual(clc.x, 60.0300, 4)
        
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit() # (testOnly=TestCalculator.test_enterExponent)
