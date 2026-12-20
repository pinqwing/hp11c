from engine import *
from tests._calculatorTest import CalculatorTestcase
        

class TestManualSection2(CalculatorTestcase):
        
    def test_page_26(self):
        clc = self.calculator(0,0,0,0)
        self._checkRegisters(clc, 0, 0, 0, 0)


    def test_page_27(self):
        clc = self.calculator()
        clc.enterSequence(1, 2, 3, 4)
        self._checkRegisters(clc, 4, 3, 2, 1)
        
        clc.enter(789)
        self._checkRegisters(clc, 789, 4, 3, 2)
        
        clc.enterSequence(1, 2, 3, 4)
        clc.execute(CF_squareRoot)
        self._checkRegisters(clc, 2, 3, 2, 1)
        
        clc.enterSequence(9, 8, 7, 6)
        self._checkRegisters(clc, 6, 7, 8, 9)
        clc.execute(CF_number_1)       
        self._checkRegisters(clc, 1, 6, 7, 8)
        clc.execute(CF_enter)        
        self._checkRegisters(clc, 1, 1, 6, 7)
        clc.execute(CF_number_2)       
        self._checkRegisters(clc, 2, 1, 1, 6) # NB: the sequence schematized at the bottom of  
        clc.execute(CF_enter)                #     page 27 does NOT conform the behaviour of  
        self._checkRegisters(clc, 2, 2, 1, 1) #     the physical device!
        
        
    def test_page_28(self):
        clc = self.calculator()
        
        clc.enterSequence(6, 1, 2, 2)
        self._checkRegisters(clc, 2, 2, 1, 6)
        clc.execute(CF_number_3)       
        self._checkRegisters(clc, 3, 2, 2, 1) # NB: the sequence schematized at the top of page 28   
        clc.execute(CF_enter)                #     does NOT conform the behaviour of the physical   
        self._checkRegisters(clc, 3, 3, 2, 2) #     device!
        clc.execute(CF_number_4)       
        self._checkRegisters(clc, 4, 3, 3, 2)
        
        clc.enterSequence(1, 2, 3, 4)
        clc.execute(CF_rollStackDown)       
        self._checkRegisters(clc, 3, 2, 1, 4)
        clc.execute(CF_rollStackUp)       
        self._checkRegisters(clc, 4, 3, 2, 1)
        clc.execute(CF_swap_x_y)       
        self._checkRegisters(clc, 3, 4, 2, 1)
        
        clc.enterSequence(0, 0, 0, 4)
        clc.execute(CF_square)
        self.assertEqual(clc._lastX, 4)       
        self._checkRegisters(clc, 16, 0, 0, 0)
        clc.execute(CF_lastX)       
        self._checkRegisters(clc, 4, 16, 0, 0)
        
    
    def test_page_29(self):
        clc = self.calculator()
        
        clc.execute(CF_number_4)
        clc.execute(CF_squareRoot)
        self._checkRegisters(clc, 2, 0, 0, 0)
        clc.execute(CF_number_5)
        self._checkRegisters(clc, 5, 2, 0, 0)
        clc.execute(CF_operatorPlus)
        self._checkRegisters(clc, 7, 0, 0, 0)

        
    def test_page_33(self):
        clc = self.calculator(0.175, 45.575)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 7.9756, 0, 0, 0)
        self.assertEqual(clc._lastX, 0.1750)
        clc.enter(25.331)
        self._checkRegisters(clc, 25.331, 7.9756, 0, 0)
        self.assertEqual(clc._lastX, 0.1750)
        clc.execute(CF_lastX)
        self._checkRegisters(clc, 0.1750, 25.331, 7.9756, 0)
        self.assertEqual(clc._lastX, 0.1750)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 4.4329, 7.9756, 0, 0)
        
        
    def test_page_34(self):
        clc = self.calculator(12.9, 287)
        self._checkRegisters(clc, 12.9, 287.0, 0, 0)
        clc.execute(CF_operatorDiv)
        self._checkRegisters(clc, 22.2481, 0, 0, 0)
        clc.execute(CF_lastX)
        self._checkRegisters(clc, 12.9, 22.2481, 0, 0)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 287.0, 0, 0, 0)
        clc.enter(13.9)
        clc.execute(CF_operatorDiv)
        self._checkRegisters(clc, 20.6475, 0, 0, 0)


    def test_page_35(self):
        clc = self.calculator(1.15)
        clc.enter()
        clc.enter()
        clc.enter()
        self._checkRegisters(clc, 1.15, 1.15, 1.15, 1.15)
        
        clc.enter(1000)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 1150, 1.15, 1.15, 1.15)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 1322.5, 1.15, 1.15, 1.15)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 1520.8750, 1.15, 1.15, 1.15)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 1749.0063, 1.15, 1.15, 1.15, places = 3)
        clc.execute(CF_operatorMul)
        self._checkRegisters(clc, 2011.3572, 1.15, 1.15, 1.15)
        
        
    def test_page_38(self):
        clc = self.calculator()
        clc.executeSequence([123, CF_storeValue, CF_number_4])
        clc.executeSequence([678, CF_storeValue, CF_decimalPoint, CF_number_7])

        clc.executeSequence([CF_recallValue, CF_number_4])
        self._checkRegisters(clc, 123, 678, 123, 0)
        
        clc.executeSequence([CF_recallValue, CF_decimalPoint, CF_number_7])
        self._checkRegisters(clc, 678, 123, 678, 123)
        
        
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
        