from engine.numberFormat import NumberFormat, EnterExponentFormat
from engine.calculatorFunction import CF_enterExponent
from engine.calculatorFunction.arithmeticFunction import CF_changeSign

DISPLAY_SIZE = 11

class CalculatorState: 
    
    def __init__(self, calculator):
        self.calculator = calculator
        self.formatter  = NumberFormat(size = DISPLAY_SIZE)
        self.calculator.setState(self)
        

    def handleFunction(self, function):
        if function is not None:
            function.execute(self.calculator)
        

    def changeState(self, stateClass, function = None):
        # print(f"{type(self).__name__} --> {stateClass.__name__}")
        nextState = stateClass(self.calculator)
        nextState.handleFunction(function)
        return nextState


    def toString(self):
        return self.formatter.toString(self.calculator.x)
    
    
    
 
class Ready(CalculatorState):
    enabled = False
    
    def __init__(self, calculator):
        super().__init__(calculator)


    def value(self):
        raise Exception("not in input mode")


    def addCharacter(self, s):
        raise Exception("not in input mode")


    def handleFunction(self, function):
        if function == CF_enterExponent:
            self.calculator.enter(1)
            self.changeState(EnterExponent)
            
        elif function.numeric:
            self.calculator.enter()
            self.changeState(NormalInput, function)
        
        else:
            super().handleFunction(function)
            
            
        
        
class NormalInput(CalculatorState):
    enabled = True
    
    def __init__(self, calculator):
        super().__init__(calculator)
        # self.formatter = formatter
        self.mantisse  = ""
        
        
    def value(self):
        try:        
            return eval(self.mantisse) 
        except SyntaxError:
            return 1
        
        
    def addToInput(self, s):
        if s == chr(8):
            self.mantisse = self.mantisse[:-1]
        else:
            self.mantisse += str(s)
        self.calculator.setX(self.value())
        

    def handleFunction(self, function):
        if function == CF_enterExponent:
            self.changeState(EnterExponent)
            
        elif function.numeric:
            function.execute(self)
            self.calculator.setX(self.value())
            
        elif function == CF_changeSign:
            if self.mantisse[0] == '-':
                self.mantisse = self.mantisse[1:]
            else:
                self.mantisse = '-' + self.mantisse
            self.calculator.setX(self.value())
                
        else:
            self.changeState(Ready, function)
            
            
        
        
    
        


class EnterExponent(CalculatorState):
    
    def __init__(self, calculator):
        super().__init__(calculator)
        self.mantisse  = calculator.x 
        self.exponent  = 0
        self.formatter = EnterExponentFormat(self.mantisse, size = DISPLAY_SIZE)
        
        
    def value(self):
        return self.mantisse * (10**self.exponent)
        
        
    def addToInput(self, s):
        if s == chr(8):
            self.exponent //= 10
        else:
            self.exponent = (10 * self.exponent + int(s)) % 100
        self.calculator.setX(self.value())


    def handleFunction(self, function):
        if function is None or function == CF_enterExponent:
            return

        elif function == CF_changeSign:
            self.exponent *= -1

        elif function.numeric:
            function.execute(self)
            self.calculator.setX(self.value())
            
        else:
            self.changeState(Ready, function)
            
            
        


