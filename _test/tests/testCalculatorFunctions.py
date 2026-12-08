from engine.calculator import HP11C
from engine.calculatorFunction import *
from engine.const import AngularMode

import math
from _testBasics import TestMaker
from _testCase import CustomTestCase
from engine.calculatorFunction.arithmeticFunction import CF_operatorDiv
from engine.states import NormalInput, Ready

FN_NOP = CalculatorFunction.spawn("NOP", __exec__ = lambda this: None)  # @UndefinedVariable


class TestCalculatorFunctions(CustomTestCase):
        
    @classmethod
    def setUpClass(cls):
        super().setUpClass()


    def setUp(self):
        super().setUp()        
        self._calculator = None
        FN_NOP.__exec__ = lambda this: self.skipTest("not implemented")
        
        
    def calculator(self, x=0, y=0, z=0, t=0):
        if self._calculator is None:  
            self._calculator = HP11C()  
        for x in (t, z, y, x):
            self._calculator.enter(x)
        return self._calculator


    def test_CF_angleModes(self):
        clc = self.calculator()
        clc.setAngularMode(AngularMode.degrees)
        for fn in (CF_angleModeRadians, CF_angleModeDegrees, CF_angleModeGrades):
            clc.execute(fn)
            self.assertEqual(clc.angularMode, fn.mode)
            

    def test_CF_shiftModes(self):
        clc = self.calculator()
        self.assertEqual(clc.shiftMode, ShiftMode.plain)
            

    def test_CF_clearX_Register(self):
        clc = self.calculator(123456)
        clc.execute(CF_clearX_Register)
        self.assertEqual(clc.x, 0.0)
            

    def test_CF_enter(self):
        clc = self.calculator(12345)
        clc.execute(CF_enter)
        self.assertEqual(clc.x, clc.y)
            

    def test_CF_enterExponent(self):
        clc = self.calculator(123.456)
        clc.execute(CF_number_1)
        clc.execute(CF_number_2)
        clc.execute(CF_number_3)
        clc.execute(CF_enterExponent)
        clc.execute(CF_number_2)
        clc.execute(CF_enter)
        self.assertEqual(clc.x, 12300.)
            

    def test_CF_lastX(self):
        clc = self.calculator(123)
        clc.setAngularMode(AngularMode.degrees)
        clc.execute(CF_enter)
        clc.execute(CF_operatorDiv)
        self.assertEqual(clc.x, 1.)
        clc.execute(CF_lastX)
        self.assertEqual(clc.x, 123.)
            

    def _testNotation(self, function, mode):
        clc = self.calculator()
        self.assertNotEqual(clc.displayFormat.mode, mode)
        clc.execute(function)
        self.assertNotEqual(clc.displayFormat.mode, mode)
        clc.execute(CF_number_0)
        self.assertEqual(clc.displayFormat.mode, mode)
            

    def test_CF_notationEngineering(self):
        self._testNotation(CF_notationModeEng, DisplayMode.engineering)
            

    def test_CF_notationFixedDecimal(self):
        self.calculator().setDisplayMode(DisplayMode.scientific)
        self._testNotation(CF_notationModeFix, DisplayMode.fixed)
            

    def test_CF_notationModeScientific(self):
        self._testNotation(CF_notationModeSci, DisplayMode.scientific)
            

    def test_numberKey(self): 
        clc = self.calculator()
        fn = NumberKey.spawn("CF_number_Test1",        caption = "123")
        self.assertEqual(fn.caption, "123")
        self.assertEqual(fn.getCaption(), "123")
        self.assertTrue(fn.isFigure())
        self.assertEqual(fn.numValue(), 123)
        
        fn = NumberKey.spawn("CF_number_Test2",        caption = "xxx")
        self.assertEqual(fn.caption, "xxx")
        self.assertEqual(fn.getCaption(), "xxx")
        self.assertFalse(fn.isFigure())
        self.assertTrue(math.isnan(fn.numValue()))
        
        
    def test_numericEntry1(self): 
        clc = self.calculator()
        clc.execute(CF_number_1)
        self.assertIsInstance(clc.state, NormalInput)
        
        self.assertEqual(clc.x, 1.0)
        
        clc.execute(CF_shiftF)
        self.assertIsInstance(clc.state, Ready)

        
        
    def test_numericEntry2(self):
        def addKey(function, expectedX): 
            clc.execute(function)
            self.assertEqual(clc.x, expectedX)
            
        clc = self.calculator()
        addKey(CF_number_1,     1.0)
        addKey(CF_number_2,     12.0)
        addKey(CF_number_3,     123.0)
        addKey(CF_decimalPoint, 123.0)
        addKey(CF_number_4,     123.4)
        addKey(CF_number_5,     123.45)
        addKey(CF_number_6,     123.456)
        addKey(CF_backarrow,    123.45)
                    

    def test_doubleSeparator(self):
        def addKey(function, expectedX): 
            clc.execute(function)
            self.assertEqual(clc.x, expectedX)
            
        clc = self.calculator()
        addKey(CF_number_1,     1.0)
        addKey(CF_decimalPoint, 1.0)
        addKey(CF_number_2,     1.2)
        addKey(CF_decimalPoint, 1.2)
        addKey(CF_number_3,     1.23)


    
    def test_CF_round(self):
        clc = self.calculator(0.123456789)
        clc.setDisplayMode(DisplayMode.fixed, 5)
        clc.execute(CF_round)
        self.assertAlmostEqual(clc.x, 0.12346, places=9)
            

    def test_CF_showMantissa(self):
        clc = self.calculator()
        clc.execute(CF_showMantissa)
            

    def test_CF_switchOn(self):
        clc = self.calculator()
        clc.execute(CF_switchOn)
            

            
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit()
