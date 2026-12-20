import random 
from engine.calculatorFunction import CalculatorFunction
from engine import math, conversions
from engine.const import Number, ShiftMode, AngularMode






class ArithmeticFunction(CalculatorFunction):
    argCount        = -1
    # returnMode      = ShiftMode.plain
    fn              = lambda *args: 0.0
    affectsLastX    = True
    
    @classmethod
    def check(cls):
        super().check()
        if cls.fn is ArithmeticFunction.fn:
            print(f"class '{cls}' doesn't have its function defined")
        

class GenerativeFunction(ArithmeticFunction):    
    argCount = 0
    @classmethod
    def __exec__(cls, this):
        return cls.fn()
    
    
class UnaryFunction(ArithmeticFunction):    
    argCount = 1
    @classmethod
    def __exec__(cls, this, x):
        return cls.fn(x)
    
    
class BinaryFunction(ArithmeticFunction):   
    argCount = 2
    @classmethod
    def __exec__(cls, this, x, y):
        return cls.fn(y, x) # yes, reverse order
    


ffactorial = lambda x: math.gamma(x + Number(1.))
operatorClass = type(Number(0))

CF_randomNumber          = GenerativeFunction.spawn("CF_randomNr",  caption = "RAN #",  fn = random.random)
CF_pi                    = GenerativeFunction.spawn("CF_pi",        caption = "π",      fn = lambda: math.pi)

CF_absoluteValue         = UnaryFunction.spawn("CF_absoluteValue",  caption = "ABS",    fn = abs)
CF_changeSign            = UnaryFunction.spawn("CF_changeSign",     caption = "CHS",    fn = lambda x: -x)
CF_convertToDecimalHours = UnaryFunction.spawn('CF_convertToDecHrs',caption = "→H",     fn = conversions.decimalHours)
CF_convertToMinuteHours  = UnaryFunction.spawn('CF_convertToMinHrs',caption = "→H.MS",  fn = conversions.minuteHours)
CF_exponentOf10          = UnaryFunction.spawn('CF_exponentOf10',   caption = '10^x',   fn = lambda x: math.pow(10, x))
CF_fraction              = UnaryFunction.spawn('CF_fraction',       caption = 'FRAC',   fn = lambda x: math.modf(x)[0])
CF_integer               = UnaryFunction.spawn('CF_integer',        caption = 'INT',    fn = operatorClass.__trunc__)
CF_reciprokeValue        = UnaryFunction.spawn('CF_reciprokeValue', caption = '1/x',    fn = lambda x: 1/x)
CF_logarithmNatural      = UnaryFunction.spawn('CF_logarithmBaseE', caption = 'LN',     fn = math.log)
CF_logarithmBase10       = UnaryFunction.spawn('CF_logarithmBase10',caption = 'LOG',    fn = math.log10)
CF_factorial             = UnaryFunction.spawn('CF_factorial',      caption = 'x!',     fn = ffactorial)
CF_square                = UnaryFunction.spawn('CF_square',         caption = 'x²',     fn = lambda x: x*x)
CF_squareRoot            = UnaryFunction.spawn('CF_squareRoot',     caption = '√x',     fn = math.sqrt)
CF_exponent              = UnaryFunction.spawn('CF_exponent',       caption = 'e^-1',   fn = math.exp)

CF_operatorPlus          = BinaryFunction.spawn('CF_operatorPlus',  caption = '+',      fn = operatorClass.__add__)
CF_operatorMin           = BinaryFunction.spawn('CF_operatorMin',   caption = '-',      fn = operatorClass.__sub__)
CF_operatorMul           = BinaryFunction.spawn('CF_operatorMul',   caption = '×',      fn = operatorClass.__mul__)
CF_operatorDiv           = BinaryFunction.spawn('CF_operatorDiv',   caption = '÷',      fn = operatorClass.__truediv__)
CF_operatorPower         = BinaryFunction.spawn('CF_operatorPower', caption = 'y^x',    fn = lambda y, x: y.__pow__(x))
CF_percentage            = BinaryFunction.spawn('CF_percentage',    caption = '%',      fn = lambda y, x: x * y / 100)
CF_deltaPercent          = BinaryFunction.spawn('CF_deltaPercent',  caption = 'Δ%',     fn = lambda y, x: 100 * (x - y) / y)

fpermutations            = lambda y, x: ffactorial(y)/ffactorial(y-x)
fcombinations            = lambda y, x: fpermutations(y, x)/ffactorial(x)
CF_combinations          = BinaryFunction.spawn('CF_combinations',  caption = 'Cx,y',   fn = fcombinations)
CF_permutations          = BinaryFunction.spawn('CF_permutations',  caption = 'Px,y',   fn = fpermutations)

class MemoryOperator(CalculatorFunction):
    
    @classmethod
    def execute(cls, this):
        this.setMemoryOperator(cls.operator)
        return ShiftMode.none
    

CF_memOpPlus            = BinaryFunction.spawn('CF_memOpPlus',  operator = '+')
CF_memOpMin             = BinaryFunction.spawn('CF_memOpMin',   operator = '-')
CF_memOpMul             = BinaryFunction.spawn('CF_memOpMul',   operator = '×')
CF_memOpDiv             = BinaryFunction.spawn('CF_memOpDiv',   operator = '÷')




CalculatorFunction.registerSubclasses()



if __name__ == '__main__':
    
            
    for i in range(24*3600):
        dt = Number(i/3600)
        # assert abs(dt - 0.48333333333333334) < 0.0000001 
        
        mt = conversions.minuteHours(dt)
        # assert mt == 0.29
        
        dh = conversions.decimalHours(mt)
        # assert abs(dh - 0.48333333333333334) < 0.0000001, f"{i}: dt = {dt}   mt = {mt}   dH(mt) = {dh}"
         
        assert abs(dt - dh) < 0.000001, f"{i}: dt = {dt}   mt = {mt}   dH(mt) = {dh}" 
        # print(f"{i}: dt = {dt}   mt = {mt}   dH(mt) = {dh}")
            
    print("done.")