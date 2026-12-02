from engine.calculatorFunction import CalculatorFunction


class StatisticalError(ValueError):
    
    def __init__(self, error):
        super(*error.args)
        
        
class StatisticalFunction(CalculatorFunction):

    @classmethod
    def execute(cls, this):
        try:
            cls.__exec__(this)
        except Exception as e:
            raise StatisticalError(e)
        
        return cls.retVal()
    


class CF_linearEstimateAndCoC(StatisticalFunction):
    "Ŷ+r"


class CF_statisticsAdd(StatisticalFunction):
    "Σ+"


class CF_statisticsSubtract(StatisticalFunction):
    "Σ-"


class CF_linearRegression(StatisticalFunction):
    "L.R."


class CF_combinations(StatisticalFunction):
    "Cy,x"


class CF_permutations(StatisticalFunction):
    "Py,x"


class CF_standardDeviation(StatisticalFunction):
    "s"


class CF_average(StatisticalFunction):
    "x̄"


