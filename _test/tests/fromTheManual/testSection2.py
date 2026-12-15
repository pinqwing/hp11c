from engine.calculator import HP11C, ErrorCondition
from engine import *

from _testCase import CustomTestCase
        

class TestManualSection2(CustomTestCase):
        
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        
    def calculator(self, x=0, y=0, z=0, t=0):
        calculator = HP11C()
        for x in (t, z, y, x):
            calculator.enter(x)
        return calculator
    

    def _validateStack(self, clc, x, y, z, t, places = 4):
        self.assertAlmostEqual(clc.x, x, places, f'x ({clc})')
        self.assertAlmostEqual(clc.y, y, places, f'y ({clc})')
        self.assertAlmostEqual(clc.z, z, places, f'z ({clc})')
        self.assertAlmostEqual(clc.t, t, places, f't ({clc})')
    
    
    def test_page_26(self):
        clc = self.calculator(0,0,0,0)
        self._validateStack(clc, 0, 0, 0, 0)


    def test_page_27(self):
        clc = self.calculator()
        clc.enterSequence(1, 2, 3, 4)
        self._validateStack(clc, 4, 3, 2, 1)
        
        clc.enter(789)
        self._validateStack(clc, 789, 4, 3, 2)
        
        clc.enterSequence(1, 2, 3, 4)
        clc.execute(CF_squareRoot)
        self._validateStack(clc, 2, 3, 2, 1)
        
        clc.enterSequence(9, 8, 7, 6)
        self._validateStack(clc, 6, 7, 8, 9)
        clc.execute(CF_number_1)       
        self._validateStack(clc, 1, 6, 7, 8)
        clc.execute(CF_enter)        
        self._validateStack(clc, 1, 1, 6, 7)
        clc.execute(CF_number_2)       
        self._validateStack(clc, 2, 1, 1, 6) # NB: the sequence schematized at the bottom of  
        clc.execute(CF_enter)                #     page 27 does NOT conform the behaviour of  
        self._validateStack(clc, 2, 2, 1, 1) #     the physical device!
        
        
    def test_page_28(self):
        clc = self.calculator()
        
        clc.enterSequence(6, 1, 2, 2)
        self._validateStack(clc, 2, 2, 1, 6)
        clc.execute(CF_number_3)       
        self._validateStack(clc, 3, 2, 2, 1) # NB: the sequence schematized at the top of page 28   
        clc.execute(CF_enter)                #     does NOT conform the behaviour of the physical   
        self._validateStack(clc, 3, 3, 2, 2) #     device!
        clc.execute(CF_number_4)       
        self._validateStack(clc, 4, 3, 3, 2)
        
        clc.enterSequence(1, 2, 3, 4)
        clc.execute(CF_rollStackDown)       
        self._validateStack(clc, 3, 2, 1, 4)
        clc.execute(CF_rollStackUp)       
        self._validateStack(clc, 4, 3, 2, 1)
        clc.execute(CF_swap_x_y)       
        self._validateStack(clc, 3, 4, 2, 1)
        
        clc.enterSequence(0, 0, 0, 4)
        clc.execute(CF_square)
        self.assertEqual(clc._lastX, 4)       
        self._validateStack(clc, 16, 0, 0, 0)
        clc.execute(CF_lastX)       
        self._validateStack(clc, 4, 16, 0, 0)
        
    
    def test_page_29(self):
        clc = self.calculator()
        
        clc.execute(CF_number_4)
        clc.execute(CF_squareRoot)
        self._validateStack(clc, 2, 0, 0, 0)
        clc.execute(CF_number_5)
        self._validateStack(clc, 5, 2, 0, 0)
        clc.execute(CF_operatorPlus)
        self._validateStack(clc, 7, 0, 0, 0)

        
    def test_page_33(self):
        clc = self.calculator(0.175, 45.575)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 7.9756, 0, 0, 0)
        self.assertEqual(clc._lastX, 0.1750)
        clc.enter(25.331)
        self._validateStack(clc, 25.331, 7.9756, 0, 0)
        self.assertEqual(clc._lastX, 0.1750)
        clc.execute(CF_lastX)
        self._validateStack(clc, 0.1750, 25.331, 7.9756, 0)
        self.assertEqual(clc._lastX, 0.1750)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 4.4329, 7.9756, 0, 0)
        
        
    def test_page_34(self):
        clc = self.calculator(12.9, 287)
        self._validateStack(clc, 12.9, 287.0, 0, 0)
        clc.execute(CF_operatorDiv)
        self._validateStack(clc, 22.2481, 0, 0, 0)
        clc.execute(CF_lastX)
        self._validateStack(clc, 12.9, 22.2481, 0, 0)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 287.0, 0, 0, 0)
        clc.enter(13.9)
        clc.execute(CF_operatorDiv)
        self._validateStack(clc, 20.6475, 0, 0, 0)


    def test_page_35(self):
        clc = self.calculator(1.15)
        clc.enter()
        clc.enter()
        clc.enter()
        self._validateStack(clc, 1.15, 1.15, 1.15, 1.15)
        
        clc.enter(1000)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 1150, 1.15, 1.15, 1.15)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 1322.5, 1.15, 1.15, 1.15)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 1520.8750, 1.15, 1.15, 1.15)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 1749.0063, 1.15, 1.15, 1.15, places = 3)
        clc.execute(CF_operatorMul)
        self._validateStack(clc, 2011.3572, 1.15, 1.15, 1.15)
        
        
    def test_page_38(self):
        clc = self.calculator()
        clc.executeSequence([123, CF_storeValue, CF_number_4])
        clc.executeSequence([678, CF_storeValue, CF_decimalPoint, CF_number_7])

        clc.executeSequence([CF_recallValue, CF_number_4])
        self._validateStack(clc, 123, 678, 123, 0)
        
        clc.executeSequence([CF_recallValue, CF_decimalPoint, CF_number_7])
        self._validateStack(clc, 678, 123, 678, 123)
        
        
    def test_page_40(self):
        clc = self.calculator(18)
        clc.executeSequence([CF_storeValue, CF_number_0])
        clc.executeSequence([3, CF_storeValue, CF_operatorDiv, CF_number_0])
        clc.executeSequence([4, CF_storeValue, CF_operatorMul, CF_number_0])
        clc.executeSequence([CF_recallValue, CF_number_0])
        self.assertEqual(clc.x, 24.0)
        clc.executeSequence([CF_storeValue, CF_operatorPlus, CF_number_0])
        clc.executeSequence([CF_recallValue, CF_number_0])
        self.assertEqual(clc.x, 48.0)
        clc.executeSequence([40, CF_storeValue, CF_operatorMin, CF_number_0])
        clc.executeSequence([CF_recallValue, CF_number_0])
        self.assertEqual(clc.x, 8.0)

        
        
        
        
        
        
        
        
        
        
        
        
        
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit() # (testOnly=TestCalculator.test_enterExponent)
        