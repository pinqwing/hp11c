from engine import *
from tests._calculatorTest import CalculatorTestcase
from engine.states import EnterExponent
        


class TestManualSection4(CalculatorTestcase):
        
    def calculator(self, x=0, y=0, z=0, t=0):
        clc = super().calculator(x, y, z, t)
        clc.displayFormat.sepDec     = '.'
        clc.displayFormat.sep1000    = ","
        return clc
        

    def _testDisplay(self, clc, modeFunction, precision, expected, caption = None):
        if caption is None:
            caption = f"{modeFunction.caption} {precision}" 
        nrFunction  = NumberKey.find(str(precision))
        clc.executeSequence([modeFunction, nrFunction])
        self.assertEqual(clc.primaryDisplay().strip(), expected, caption)

            
    def test_page_67(self):
        clc = self.calculator(math.pi)
        self.assertEqual(clc.x, 3.141592654, "10-digits check; fails when Number = float")
        
        clc = self.calculator(123456)
        self._testDisplay(clc, CF_notationModeFix, 4, "123,456.0000", "fixed")
        self._testDisplay(clc, CF_notationModeSci, 4, "1.2346   05", "scientific")
        self._testDisplay(clc, CF_notationModeEng, 4, "123.46   03", "engineering")


    def test_page_68(self):
        clc = self.calculator(123.45678)
        self._testDisplay(clc, CF_notationModeFix, 4, "123.4568")
        self._testDisplay(clc, CF_notationModeFix, 6, "123.456780")
        self._testDisplay(clc, CF_notationModeFix, 0, "123.")
        self._testDisplay(clc, CF_notationModeFix, 4, "123.4568")
            
        clc = self.calculator(123.456795)
        self._testDisplay(clc, CF_notationModeFix, 4, "123.4568")
        self._testDisplay(clc, CF_notationModeSci, 2, "1.23     02")
            
            
    def test_page_69(self):
        clc = self.calculator(123.456795)
        self._testDisplay(clc, CF_notationModeSci, 4, "1.2346   02")
        self._testDisplay(clc, CF_notationModeSci, 6, "1.234568 02")
        self._testDisplay(clc, CF_notationModeSci, 7, "1.234568 02")
        self._testDisplay(clc, CF_notationModeSci, 8, "1.234568 02")
        self._testDisplay(clc, CF_notationModeSci, 9, "1.234568 02")

            
    def test_page_70(self):
        clc = self.calculator(0.012345)
            
        self._testDisplay(clc, CF_notationModeFix, 6, "0.012345")
        self._testDisplay(clc, CF_notationModeEng, 1, "12.     -03")
        self._testDisplay(clc, CF_notationModeEng, 3, "12.35   -03")
        self._testDisplay(clc, CF_notationModeEng, 6, "12.34500-03")
            
            
    def test_page_71(self):
        clc = self.calculator(0.012345)            
        self._testDisplay(clc, CF_notationModeEng, 2, "12.3    -03")
        
        clc = self.calculator(95600)            
        self._testDisplay(clc, CF_notationModeFix, 4, "95,600.0000")
        clc.executeSequence([6.0222, CF_enterExponent, CF_number_2, CF_number_6])
        self.assertEqual(clc.primaryDisplay().strip(), "6.0222   26")
        self.assertEqual(clc.x, 6.0222E26)
        self.assertEqual(clc.primaryDisplay().strip(), "6.0222   26")
        clc.execute(CF_operatorDiv)
        self.assertEqual(clc.primaryDisplay().strip(), "1.5875  -22")
        
        clc.executeSequence([6.6262, CF_enterExponent, CF_changeSign, CF_number_3, CF_number_4, CF_enter, 50, CF_operatorMul])
        self.assertEqual(clc.x, 3.3131E-32)
        self.assertEqual(clc.primaryDisplay().strip(), "3.3131  -32")
    
    
    def test_page_72(self):
        clc = self.calculator()
        clc.executeSequence([123456789.8, CF_enterExponent])
        self.assertIsInstance(clc.state, EnterExponent)
            
        clc.executeSequence(CF_pi, CF_showMantissa)
        self.assertEqual(clc.primaryDisplay().strip(), "3141592654")
        
        
        
        

            
            
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit() # (testOnly=TestCalculator.test_enterExponent)
