import inspect
from engine.numberFormat import NumberFormat, EnterExponentFormat, DisplayMode
from engine.calculatorFunction import (CF_enterExponent, CF_decimalPoint,
    CF_storeValue, CF_recallValue, CF_notationModeFix, CF_notationModeEng, CF_notationModeSci,
    CF_backarrow, CF_shiftF)
from engine.calculatorFunction.arithmeticFunction import (CF_changeSign,
    CF_operatorPlus, CF_operatorMin, CF_operatorMul, CF_operatorDiv,
    CF_randomNumber)
from engine.const import ShiftMode, Number


DISPLAY_SIZE = 11

class CalculatorState: 
    label        = None
    trigger      = None
    stateChanges = {}
        
    @classmethod
    def registerSubclasses(cls):
        module = inspect.getmodule(inspect.stack()[1].frame)
        for _, stateClass in inspect.getmembers(module, inspect.isclass):
            if issubclass(stateClass, cls):
                function = getattr(stateClass, "trigger", None)
                if function is not None:
                    cls.stateChanges[function] = stateClass

    
    def __init__(self, calculator):
        self.calculator = calculator
        self.formatter  = NumberFormat(size = DISPLAY_SIZE)
        self.calculator.setState(self)
        

    def __str__(self):
        return self.label
    
    
    def __call__(self, function):
        if function is not None:
            self.handleFunction(function)
            
    
    def toString(self):
        return self.formatter.toString(self.calculator.x)
    
    
    def handleFunction(self, function):
        state = self.stateChanges.get(function, False)
        if state:
            self.changeState(state)
        else:
            function.execute(self.calculator)
        

    def changeState(self, stateClass, function = None):
        # print(f"{type(self).__name__} --> {stateClass.__name__}")
        nextState = stateClass(self.calculator)
        nextState(function)
        return nextState


    
 
class Ready(CalculatorState):
    label = "ready"    
    
    def __init__(self, calculator):
        super().__init__(calculator)


    def value(self):
        raise Exception("not in input mode")


    def addCharacter(self, s):
        raise Exception("not in input mode")


    def handleFunction(self, function):
        if function.numeric:
            if function == CF_backarrow:
                self.calculator.setX(0)
                function = None # handeled = True
            else:
                self.calculator.enter()
            self.changeState(NormalInput, function)
        
        else:
            super().handleFunction(function)
            
            
# --------------------------------------------------------------------------------------------------
        
        
class NormalInput(CalculatorState):
    label = "123"
    
    def __init__(self, calculator):
        super().__init__(calculator)
        self.mantisse  = ""
        
        
    def toString(self):
        return self.mantisse        

    
    def value(self):
        try:        
            return eval(self.mantisse) 
        except SyntaxError:
            return 1
        
        
    def negate(self):
        if self.mantisse[0] == '-':
            self.mantisse = self.mantisse[1:]
        else:
            self.mantisse = '-' + self.mantisse
        self.calculator.setX(self.value())
        
        
    def addToInput(self, s):
        mnt = self.mantisse
        if s == chr(8):     mnt = mnt[:-1]
        else:               mnt += str(s)
        try:
            eval(mnt)
            self.mantisse = mnt
        except: pass
        self.calculator.setX(self.value())
        

    def handleFunction(self, function):
        if function.numeric:
            function.execute(self)
            self.calculator.setX(self.value())
        
        elif function == CF_changeSign:
            self.negate()
                        
        else:
            state = self.stateChanges.get(function, Ready)
            self.changeState(state, function)




class EnterExponent(CalculatorState):
    label   = "10^x"
    trigger = CF_enterExponent
    
    def __init__(self, calculator):
        super().__init__(calculator)
        self.mantisse   = calculator.x 
        self.exponent   = 0
        self.factorEx   = 1
        self.formatter  = EnterExponentFormat(self.mantisse, size = DISPLAY_SIZE)
        
        
    def toString(self):
        return self.formatter.toString(self.getExponent()) # mantisse alread known from __init__()
        
        
    def value(self):
        return self.mantisse * Number(10**(self.getExponent()))
        
        
    def getExponent(self):
        return self.factorEx * self.exponent
        
        
    def addToInput(self, s):
        if s == chr(8):
            self.exponent //= 10
        else:
            self.exponent = (10 * self.exponent + int(s)) % 100
        self.calculator.setX(self.value())


    def handleFunction(self, function):
        if function == CF_enterExponent:
            return

        elif function == CF_changeSign:
            self.factorEx *= -1

        elif function.numeric:
            function.execute(self)
            self.calculator.setX(self.value())
            
        else:
            state = self.stateChanges.get(function, Ready)
            self.changeState(state, function)
            
           
           
# --------------------------------------------------------------------------------------------------
            
class _MemoryState(NormalInput):        
    label = "memo"
    
    def __init__(self, calculator):
        super().__init__(calculator)
        self.register = 0

    def run(self): ...


    def toString(self):
        return
    
    
    def handleFunction(self, function):
        if function.numeric:
            if function == CF_decimalPoint:
                self.register = 10
                return 
            
            if function.isFigure():
                self.register += function.numValue()
                self.run()
                
            function = None
                
        self.changeState(Ready, function)



class StoreMemory(_MemoryState):
    label   = "store"
    trigger = CF_storeValue
    
    def __init__(self, calculator):
        super().__init__(calculator)
        self.operator = '='

        
    def run(self):
        self.calculator.store(self.register, operator = self.operator)


    def handleFunction(self, function):
        if function in (CF_operatorPlus,
                        CF_operatorMin,
                        CF_operatorMul,
                        CF_operatorDiv):
            self.operator = function.getCaption()
            self.label = f"sto{self.operator}"

        elif function == CF_shiftF:
            self.calculator.setShiftMode(ShiftMode.fMode)
            
        elif function == CF_randomNumber:
            self.calculator.setRandomSeed()
            self.changeState(Ready)
        else:
            super().handleFunction(function)


class RecallMemory(_MemoryState):        
    label   = "recall"
    trigger = CF_recallValue
    
    def run(self):
        self.calculator.recall(self.register)



# --------------------------------------------------------------------------------------------------

class SetDisplay(CalculatorState):
    label   = "displ"
    # trigger = CF_storeValue
    
    def __init__(self, calculator):
        super().__init__(calculator)
        

    def handleFunction(self, function):
        if function.numeric and function.isFigure():
            self.calculator.setDisplayMode(self.mode, decimals = function.numValue())
                
        self.changeState(Ready)


class SetFixedDisplay(SetDisplay):
    label   = "fix"
    trigger = CF_notationModeFix
    mode    = DisplayMode.fixed
    
        
class SetScientificDisplay(SetDisplay):
    label   = "sci"
    trigger = CF_notationModeSci
    mode    = DisplayMode.scientific
    
        
class SetEngineeringDisplay(SetDisplay):
    label   = "eng"
    trigger = CF_notationModeEng
    mode    = DisplayMode.engineering
    
        

                


CalculatorState.registerSubclasses()
    