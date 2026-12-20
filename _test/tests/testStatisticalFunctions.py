from engine.calculator import HP11C
from engine.calculatorFunction.statisticalFunctions import CF_statisticsAdd,\
    CF_statisticsSubtract, CF_average, CF_standardDeviation, CF_linearRegression,\
    CF_linearEstimateAndCoC, StatisticalError
from tests._calculatorTest import CalculatorTestcase
from engine.const import Number


class TestStatisticalFunctions(CalculatorTestcase):
    #          Y      X
    data = ((1.761, 5.552),
            (1.775, 5.963),
            (1.792, 6.135),
            (1.884, 6.313),
            (1.943, 6.713))
    

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        sos = lambda data:   (len(data),
                              sum([x     for y, x in data]),
                              sum([x*x   for y, x in data]),
                              sum([y     for y, x in data]),
                              sum([y*y   for y, x in data]),
                              sum([x*y   for y, x in data]),
                              )
        
        cls.sosNotCorrected = sos(cls.data)                     # sums van dataset met 1 fout
        cls.sos4Points      = sos(cls.data[:4])                 # idem met fout punt verwijderd    
        cls.data2           = cls.data[:4] + ((1.946, 6.713),)  # gecorrigeerde dataset
        cls.sosCorrected    = sos(cls.data2)                    # gecorrigeerde sums


    
    def calculator(self, data = []):
        clc = super().calculator()
        for i, t in enumerate(data):
            clc.memory[i] = Number(t)
        return clc
    
        
    def test_singleStep(self):
        clc = self.calculator()
        x   = Number(self.data[0][0])
        y   = Number(self.data[0][1])
        clc.enter(y)
        clc.enter(x)
        clc.execute(CF_statisticsAdd)
        self.assertEqual(clc.memory[0], 1)
        self.assertEqual(clc.x, 1)
        self.assertEqual(clc.memory[1], x, "x")
        self.assertEqual(clc.memory[2], x*x, "x2")
        self.assertEqual(clc.memory[3], y, "y")
        self.assertEqual(clc.memory[4], y*y, "x2")
        self.assertEqual(clc.memory[5], x*y, "xy")
            
            
    def test_ExampleManual1(self):
        clc = self.calculator()
        for i, (y, x) in enumerate(self.data, 1):
            clc.enter(y)
            clc.enter(x)
            clc.execute(CF_statisticsAdd)
            self.assertEqual(clc.memory[0], i)
            self.assertEqual(clc.x, i)

        for i, t in enumerate(self.sosNotCorrected):
            self.assertAlmostEqual(clc.memory[i], t, msg = f"register {i}", delta = 0.0001)
            
        for i, t in enumerate((5., 30.6760, 188.9386, 9.1550, 16.7877, 56.2924)): # data manual
            self.assertAlmostEqual(clc.memory[i], t, msg = f"register {i}", delta = 0.0001)

    
    def test_ExampleManual2(self):
        clc = self.calculator(self.sosNotCorrected)

        for i, t in enumerate(self.sosNotCorrected):
            self.assertAlmostEqual(clc.memory[i], t, msg = f"primary check register {i}", delta = 0.0001)

        y, x = self.data[-1]
        clc.enter(y)
        clc.enter(x)
        clc.execute(CF_statisticsSubtract)
        
        for i, t in enumerate(self.sos4Points):
            self.assertAlmostEqual(clc.memory[i], t, msg = f"check 1 register {i}", delta = 0.0001)
        
        y = self.data2[-1][0]
        clc.enter(y)
        clc.enter(x)
        clc.execute(CF_statisticsAdd)
        self.assertEqual(clc.memory[0], 5)
        
        for i, t in enumerate(self.sosCorrected):
            self.assertAlmostEqual(clc.memory[i], t, msg = f"check 2 register {i}", delta = 0.0001)
        
        
    def test_average(self):
        clc = self.calculator(self.sosCorrected)
        clc.execute(CF_average)
        self.assertAlmostEqual(clc.x, 6.1352, 4, "average X") 
        self.assertAlmostEqual(clc.y, 1.8316, 4, "average y")
         
        
    def test_Exceptions(self):
        clc = self.calculator()
        with self.assertRaises(StatisticalError):
            clc.execute(CF_average)
        with self.assertRaises(StatisticalError):
            clc.execute(CF_linearRegression)
         
        
    def test_stdDev(self):
        clc = self.calculator(self.sosCorrected)
        clc.execute(CF_standardDeviation)
        self.assertAlmostEqual(clc.x, 0.4287, 4, "s.d. X") 
        self.assertAlmostEqual(clc.y, 0.0800, 4, "s.d. y")
         
        
    def test_linReg(self):
        clc = self.calculator(self.sosCorrected)
        clc.execute(CF_linearRegression)
        self.assertAlmostEqual(clc.x, 0.7773, 4, "intercept") 
        self.assertAlmostEqual(clc.y, 0.1718, 4, "slope")

        
    def test_linEstimateAndRC(self):
        clc = self.calculator(self.sosCorrected)
        clc.enter(7.1417)
        clc.execute(CF_linearEstimateAndCoC)
        self.assertAlmostEqual(clc.x, 2.0046, 4, "estimate") 
        self.assertAlmostEqual(clc.y, 0.9211, 4, "coefficient")
         
        
if __name__ == '__main__':
    from _testBasics import testUnit    
    testUnit()
