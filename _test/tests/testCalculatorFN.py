from engine import *
from engine.states import NormalInput, EnterExponent, StoreMemory, Ready

from tests._calculatorTest import CalculatorTestcase


testdata = {
            DisplayMode.fixed: 
                [(12345678.9, ' 12 345 678.90'), (1234.56789, ' 1 234.5679'), (0.123456789, ' 0.1235'), 
                 (1.23456789e-05, ' 1.2346  -05'), (1.23456789e-09, ' 1.2346  -09')],
            DisplayMode.scientific: 
                [(12345678.9, ' 1.2346   07'), (1234.56789, ' 1.2346   03'), (0.123456789, ' 1.2346  -01'), 
                 (1.23456789e-05, ' 1.2346  -05'), (1.23456789e-09, ' 1.2346  -09')],
            DisplayMode.engineering: 
                [(12345678.9, ' 12.346   06'), (1234.56789, ' 1.2346   03'), (0.123456789, ' 123.46  -03'), 
                 (1.23456789e-05, ' 12.346  -06'), (1.23456789e-09, ' 1.2346  -09')],
                }
        

class TestCalculatorFunctionBased(CalculatorTestcase):
        
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        
    def test_angularMode(self):
        A45 = Number(45)
        pi4 = math.pi/4
        clc = self.calculator()
        clc.execute(CF_angleModeDegrees)
        self.assertAlmostEqual(clc.fromRadians(pi4), A45)
        self.assertAlmostEqual(clc.toRadians(A45), pi4)
        
        clc.execute(CF_angleModeRadians)
        self.assertAlmostEqual(clc.fromRadians(pi4), pi4)
        self.assertNotEqual(clc.toRadians(A45), math.pi/4)
        
        
    def test_displayModes(self):
        functions = [CF_notationModeFix, CF_notationModeSci, CF_notationModeEng]
        clc = self.calculator()
        for mode, dataPairs in testdata.items():
            clc.execute(functions.pop(0))
            clc.execute(CF_number_4)
            for x, s in dataPairs:
                clc.setX(x)
                self.assertEqual(clc.primaryDisplay(), s, f"for {mode.name}: {x}")


    def test_DisplayNegative(self):
        functions = [CF_notationModeFix, CF_notationModeSci, CF_notationModeEng]
        clc = self.calculator()
        for mode, dataPairs in testdata.items():
            clc.execute(functions.pop(0))
            clc.execute(CF_number_4)
            for x, s in dataPairs:
                clc.setX(x)
                positive = clc.primaryDisplay()
                clc.setX(-x)
                negative = clc.primaryDisplay()
                
                self.assertEqual(positive[0], " ", f"missing space for {mode.name}: {x}")
                self.assertEqual(negative, '-' + positive[1:], f"for {mode.name}: {x}")
                
        
    def test_memorySimple(self):
        clc = self.calculator()
        for i in range(10):
            tst = 1000 * i
            nmb = NumberKey.spawn(f"testNumber{i}", caption = str(i))
            clc.enter(tst)
            clc.execute(CF_storeValue)
            clc.execute(nmb)
        
            self.assertEqual(clc.memory[i], tst)
            clc.enter(12345)
            self.assertNotEqual(clc.x, tst)
            
            clc.execute(CF_recallValue)
            clc.execute(nmb)
            self.assertEqual(clc.x, tst)
            
        
    def test_memoryDot(self):
        clc = self.calculator()
        for i in range(10):
            tst = 1000. * i
            nmb = NumberKey.spawn(f"testNumber{i}", caption = str(i))
            clc.enter(tst)
            clc.execute(CF_storeValue)
            clc.execute(CF_decimalPoint)
            clc.execute(nmb)
        
            self.assertEqual(clc.memory[10+i], tst)
            if i > 0:
                self.assertNotEqual(clc.memory[i], tst)

            clc.enter(12345)
            self.assertNotEqual(clc.x, tst)
            
            clc.execute(CF_recallValue)
            clc.execute(CF_decimalPoint)
            clc.execute(nmb)
        
            self.assertEqual(clc.x, tst)
            
        
    def test_setRandomSeed(self):
        clc = self.calculator()
        clc.enter(0.12345)
        clc.execute(CF_storeValue)
        self.assertIsInstance(clc.state, StoreMemory)
        clc.execute(CF_shiftF)
        self.assertIsInstance(clc.state, StoreMemory)
        clc.execute(CF_randomNumber)
        self.assertIsInstance(clc.state, Ready)

        clc.execute(CF_randomNumber)
        t = clc.x
        clc.execute(CF_randomNumber)
        self.assertNotEqual(t, clc.x)
        clc.executeSequence([0.12345, CF_storeValue, CF_shiftF, CF_randomNumber, CF_randomNumber])
        self.assertEqual(t, clc.x)
        
        
    def test_memoryOperations(self):
        clc = self.calculator()
        clc.enter(1)
        clc.execute(CF_storeValue)
        clc.execute(CF_number_9)
        self.assertEqual(clc.memory[9], 1.0)
        
        clc.enter(4)
        clc.execute(CF_storeValue)
        clc.execute(CF_operatorPlus)
        clc.execute(CF_number_9)
        self.assertEqual(clc.memory[9], 5.0)
        
        clc.enter(2)
        clc.execute(CF_storeValue)
        clc.execute(CF_operatorDiv)
        clc.execute(CF_number_9)
        self.assertEqual(clc.memory[9], 2.5)
        
        
    def test_enterNumber(self):
        clc = self.calculator()
        clc.execute(CF_number_1)
        clc.execute(CF_decimalPoint)
        clc.execute(CF_number_3)
        
        self.assertEqual(clc.x, 1.3)
        self.assertEqual(clc.shiftMode,   ShiftMode.plain)
        
        
        
    def test_enterExponent(self):
        clc = self.calculator()
        clc.execute(CF_number_1)
        clc.execute(CF_number_2)
        clc.execute(CF_number_3)
        
        self.assertEqual(clc.x, 123.)
        self.assertEqual(clc.shiftMode,   ShiftMode.plain)

        clc.execute(CF_enterExponent)
        clc.execute(CF_number_4)
        clc.execute(CF_enter)
        
        # print(clc.currentDisplay())
        self.assertEqual(clc.x, 1230000.)
        self.assertEqual(clc.shiftMode,   ShiftMode.plain)
        self.assertEqual(clc.displayFormat.mode, DisplayMode.fixed)
        
        
    
    def test_enterNegativeExponent(self):
        clc = self.calculator()
        clc.execute(CF_number_1)
        clc.execute(CF_number_2)
        clc.execute(CF_number_3)
        clc.execute(CF_changeSign)
        self.assertEqual(clc.x, -123.)
        self.assertIsInstance(clc.state, NormalInput)
        
        clc.execute(CF_enterExponent)
        self.assertIsInstance(clc.state, EnterExponent)
        clc.execute(CF_number_4)
        clc.execute(CF_number_5)
        clc.execute(CF_changeSign)
        self.assertEqual(clc.state.getExponent(), -45)
        
        
    def test_prefix(self):
        clc = self.calculator()
        clc.enter(1234.567)
        self.assertEqual(clc.primaryDisplay(), " 1 234.5670")
        clc.execute(CF_showMantissa)
        self.assertEqual(clc.primaryDisplay(), " 1234567000")
        self.assertEqual(clc.primaryDisplay(), " 1 234.5670")


    def _checkRegisters(self, clc, x, y, z, t):
        self.assertEqual([x, y, z, t], list(clc), "expected stack differs from realized stack")


    def test_stackLifting(self):
        class CF(CalculatorFunction):
            pass

        class Null(CF):
            argCount = 0
            @classmethod
            def __exec__(cls, this): return
             
            
        class Plus(CF):                
            argCount = 2
            @classmethod
            def __exec__(cls, this, x, y): return x + y
             
             
        class TwoResults(CF):
            argCount = 1
            @classmethod
            def __exec__(cls, this, x):  return 1, 2, 3
            
        
        clc = self.calculator(4, 3, 2, 1)
        self._checkRegisters(clc, 4.0, 3.0, 2.0, 1.0)
        clc.execute(Plus)
        self._checkRegisters(clc, 7.0, 2.0, 1.0, 1.0)
        
        clc = self.calculator(4, 3, 2, 1)
        self._checkRegisters(clc, 4.0, 3.0, 2.0, 1.0)
        clc.execute(Null)
        self._checkRegisters(clc, 4.0, 3.0, 2.0, 1.0)
        
        clc = self.calculator(4, 3, 2, 1)
        self._checkRegisters(clc, 4.0, 3.0, 2.0, 1.0)
        clc.execute(TwoResults)
        self._checkRegisters(clc, 1.0, 2.0, 3.0, 3.0)
        
        
            
    def test_argCounts(self):
        class CF(CalculatorFunction):
            pass

        class Null(CF):
            argCount = 0
            @classmethod
            def __exec__(cls, this): return
             
            
        class TwoResults(CF):
            argCount = 1
            @classmethod
            def __exec__(cls, this, x):  return 1, 2, 3
            
        
        clc = self.calculator(4, 3, 2, 1)
        clc.execute(Null)
        with self.assertRaises(TypeError):
            Null.argCount = 2
            clc.execute(Null)
        
        clc = self.calculator(4, 3, 2, 1)
        clc.execute(TwoResults)
        with self.assertRaises(TypeError):
            TwoResults.argCount = 0
            clc.execute(TwoResults)
        
        
        
            
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit() # (testOnly=TestCalculator.test_enterExponent)
