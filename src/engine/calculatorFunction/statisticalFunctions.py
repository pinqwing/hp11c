from engine.calculatorFunction import CalculatorFunction
from math import sqrt


class StatisticalError(ValueError):
    
    def __init__(self, error):
        super().__init__(*error.args)
        
        
class StatisticalFunction(CalculatorFunction):

    @classmethod
    def execute(cls, this, *args):
        try:
            super().execute(this, *args)
        except Exception as e:
            raise StatisticalError(e)


    @classmethod
    def _getSoSqs(cls, this):
        n, x, xx, y, yy, xy = [round(this.memory[i],6) for i in range(6)] 
        return n, x, xx, y, yy, xy, (this.x, this.y) 
    
     
    @classmethod
    def debug(cls, this):
        n, x, xx, y, yy, xy, _ = cls._getSoSqs(this) 
        for k, v in locals().items():
            if len(k) < 3:
                print(f"{k:2} = {v}") 
        print()


        


class CF_statisticsAdd(StatisticalFunction):
    argCount = 1
    "Σ+"
    operator = '+'
    
    @classmethod
    def __exec__(cls, this, x):
        y = this.x # non destructive getY, y becam x after x.pop
        this.store(0, 1,     cls.operator)
        this.store(1, x,     cls.operator)
        this.store(2, x * x, cls.operator)
        this.store(3, y,     cls.operator)
        this.store(4, y * y, cls.operator)
        this.store(5, x * y, cls.operator)
        this.recall(0)
        

class CF_statisticsSubtract(CF_statisticsAdd):
    "Σ-"
    operator = '-'




class SoSFunction(StatisticalFunction):
    argCount = 2

    @classmethod
    def __exec__(cls, this, *args):
        n, x, xx, y, yy, xy = [this.memory[i] for i in range(6)]
        stack  = args 
        rx, ry = cls.getXY(n, x, xx, y, yy, xy, stack)
        this.enter(ry)
        this.enter(rx)
    
    
    @classmethod
    def getXY(cls, n, x, xx, y, yy, xy, *arg): ...



    
class CF_linearEstimateAndCoC(SoSFunction):
    "Ŷ+r"
    @classmethod
    def getXY(cls, n, x, xx, y, yy, xy, stack):
        intcp, slope = CF_linearRegression.getXY(n, x, xx, y, yy, xy, None)
        
        r2 = ((n * xy - x*y)**2) / ((n*xx - x*x) * (n*yy - y*y))
        rc = sqrt(r2) * (1 if slope > 0 else -1)
        
        est = intcp + slope * stack[0]
        return est, rc


class CF_linearRegression(SoSFunction):
    "L.R."
    @classmethod
    def getXY(cls, n, x, xx, y, yy, xy, _): 
        slope = (n * xy - x*y)  / (n*xx - x*x)
        intcp = (y * xx - x*xy) / (n*xx - x*x)
        return intcp, slope


class CF_standardDeviation(SoSFunction):
    "s"
    @classmethod
    def getXY(cls, n, x, xx, y, yy, xy, *arg): 
        sd= lambda s, ss: sqrt((n * ss - s*s) / (n * (n - 1)))
        return sd(x, xx), sd(y, yy)
                


class CF_average(SoSFunction):
    "x̄"

    @classmethod
    def getXY(cls, n, x, xx, y, yy, xy, *arg): 
        return x / n, y / n


CalculatorFunction.registerSubclasses()
