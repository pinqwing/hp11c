from engine import *
from tests._calculatorTest import CalculatorTestcase
from engine.const import AngularMode
        

class TestManualSection3(CalculatorTestcase):
        
    def _runTest(self, x, function, result, mode = AngularMode.degrees):
        self._runTest2((x,), function, (result,), mode)


    def _runTest2(self, stack, function, result, mode = AngularMode.degrees):
        clc = self.calculator(*stack)
        clc.setAngularMode(mode)
        self._checkRegisters(clc, *stack)
        clc.execute(function)
        self._checkRegisters(clc, *result, location = f"in {function}")


    def test_page_42(self):
        for t in (
            (0,         CF_pi,             3.14159),
            (12345,     CF_changeSign,     -12345),
            (-12345,    CF_absoluteValue,   12345),
            (123.4567,  CF_integer,         123),
            ):
            self._runTest(*t)

        
    def test_page_43(self):
        for t in (
            (123.4567,  CF_fraction,        0.4567),
            (1.23456789,CF_round,           1.2346),
            ):
            self._runTest(*t)


    def test_page_44(self):
        for t in (
            (25,        CF_reciprokeValue,  0.040),
            (8,         CF_factorial,       40320),
            (1.7,       CF_factorial,       1.5447),
            (3.9,       CF_squareRoot,      1.9748),
            (12.3,      CF_square,          151.29),
            ):
            self._runTest(*t)

            
    def test_page_46(self):
        for t in (
            (33.5,      CF_sinus,           0.5519),
            (0.7982,    CF_arcSinus,        52.9586),
            ):
            self._runTest(*t)


    def test_page_47(self):
        for t in (
            (17.553,    CF_convertToMinuteHours,    17.33108),
            (12.3045,   CF_convertToDecimalHours,   12.5125),
            (40.5,      CF_convertToRadians,         0.7069),
            (1.1746,    CF_convertToDegrees,        67.2996),
            ):
            self._runTest(*t)


    def test_page_48(self):
        for t in (
            (45,        CF_logarithmNatural,         3.8067),
            (3.4012,    CF_exponent,                30.0001),
            (12.4578,   CF_logarithmBase10,          1.0954),
            (3.1354,    CF_exponentOf10,          1365.8405),
            ):
            self._runTest(*t)


    def test_page_49(self):
        for t in (
            (2.53,      CF_sinh,         6.2369),
            (1.95,      CF_arcSinh,      1.4210),
            ):
            self._runTest(*t, mode = AngularMode.radians)

        # the same with functino keys:
        clc = self.calculator(2.53)
        clc.executeSequence([CF_shiftF, "gto", "sin"])
        self.assertAlmostEqual(clc.x, 6.2369, 4)

        clc = self.calculator(1.95)
        clc.executeSequence([CF_shiftG, "gto", "sin"])
        self.assertAlmostEqual(clc.x, 1.4210, 4)
        
        # two-number functions:
        clc = self.calculator(3, 2)
        clc.execute(CF_operatorPower)
        self.assertAlmostEqual(clc.x, 8, 4)


    def test_page_51(self):
        for t in (
            ([75, 200],     CF_percentage,          [150]),
            ([160, 40],     CF_deltaPercent,        [300]),
            ):
            self._runTest2(*t)


    def test_page_52(self):
        for t in (
            ([10, 5],       CF_convertToPolar,      [11.1803, 26.5651]),
            ([12, 30],      CF_convertToCartesian,  [10.3923, 6.0000]),
            ):
            self._runTest2(*t)


    def test_page_54(self):
        for t in (
            ([3, 10],       CF_permutations,        [720]),
            ([3, 10],       CF_combinations,        [120]),
            ):
            self._runTest2(*t)


    def test_page_55(self):
        SEED, EXPECTED = 0.5764, 0.139155559843 # the random routines are not identical so a different value
        clc = self.calculator()
        clc.executeSequence([SEED, CF_storeValue, CF_shiftF, CF_randomNumber])
        clc.execute(CF_randomNumber)
        self.assertAlmostEqual(clc.x, EXPECTED, 8)
        clc.execute(CF_randomNumber)
        self.assertNotEqual(clc.x, EXPECTED)
        clc.executeSequence([SEED, CF_storeValue, CF_shiftF, CF_randomNumber])
        clc.execute(CF_randomNumber)
        self.assertAlmostEqual(clc.x, EXPECTED, 8)


    # continued in next file
    
    
        
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit() # (testOnly=TestCalculator.test_enterExponent)
