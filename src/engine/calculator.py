from engine.stack import Stack, Memory, MemoryError

from engine import AngularMode
from engine.buttonFunction import ButtonFunctions
from engine.calculatorFunction.statisticalFunctions import StatisticalError
from engine.const import ShiftMode, DisplayLabel
from engine.calculatorFunction import CF_switchOn, ShiftKey
from engine.numberFormat import DisplayMode
from engine.states import Ready



class DisplayFormat:
    def __init__(self, mode = DisplayMode.fixed, decimals = 4, decimalSeparator = '.', thousandGrouper = " "):
        self.sepDec     = decimalSeparator
        self.sep1000    = thousandGrouper
        self.mode       = mode
        self.precision  = decimals



class ErrorCondition(RuntimeError):
    
    def __init__(self, nr, info = ""):
        self.nr     = nr
        self.info   = info
        super().__init__(f"error {nr} ({info})")
        

        
        
class HP11C(Stack):
    QUIT  = "$quit application"
    DEBUG = "$debugger"


    def __init__(self):
        super().__init__()
        self.angularMode    = AngularMode.radians
        self.buttons        = ButtonFunctions()
        self.displayFormat  = DisplayFormat(mode = DisplayMode.fixed)
        self.memory         = Memory(20)
        self.shiftMode      = ShiftMode.plain
        self.state          = Ready(self)
        self._display       = "-----"
        
    

    def execute(self, function):
        if not issubclass(function, ShiftKey):
            self.setShiftMode(ShiftMode.plain) # shift lasts but a single key
        self.state.handleFunction(function)
        

    def __getX(self, input = False):
        if self.receivingInput or input:
            try:    result = float(self.userInput) * 10**int(self.userExpnt)
            except: result = 0.
        else:
            result = super().getX()
        return result
    
    
    def setAngularMode(self, mode: AngularMode):
        self.angularMode = mode
    
    
    def setDisplayMode(self, mode: DisplayMode):
        self.displayFormat.mode  = mode
        self.state.formatter.setFormat(self.displayFormat)
        
        
    def setShiftMode(self, mode: ShiftMode):
        if mode != ShiftMode.none:
            self.shiftMode = mode if mode != self.shiftMode else ShiftMode.plain # toggle

            
    def setMemoryOperator(self, operator: str):
        self.memory.operator = operator


    def setState(self, state):
        self.state = state
        state.formatter.setFormat(self.displayFormat)

        
    def toRadians(self, value):
        return self.angularMode.toRadians(value)
            
            
    def fromRadians(self, value):
        return self.angularMode.fromRadians(value)
            
            
    # def __addToInput(self, s):
    #     match self.shiftMode:
    #
    #         # case ShiftMode.store:
    #         #     if self.memory.handleInput(s):
    #         #         self.memory.store(self.x)
    #         #         self.setShiftMode(ShiftMode.plain)
    #         #
    #         # case ShiftMode.recall:
    #         #     if self.memory.handleInput(s):
    #         #         self.enter(self.memory.recall())
    #         #         self.setShiftMode(ShiftMode.plain)
    #
    #         case _:
    #             self.state.addCharacter(s)
    #             self.setX(self.userInput.value())
     
     
    def store(self, index, value = None, operator = '='):
        if value is None: value = self.x
        self.memory.store(index, value, operator)
        
        
    def recall(self, index):
        self.enter(self.memory[index])
        
        
    def clearReg(self):
        self.memory.clear()
        

    def clearSigma(self):
        for i in range(6):
            self.memory[i] = 0.0
        self.clearStack()
        
    
    def primaryDisplay(self):     
        s = self.state.toString()
        if s is not None:
            self._display = s
        return self._display
    
    
    def currentDisplay(self):
        items = {
                DisplayLabel.displ: self.primaryDisplay(),
                DisplayLabel.user : "",
                DisplayLabel.f:     "f" if self.shiftMode == ShiftMode.fMode else "",
                DisplayLabel.g:     "g" if self.shiftMode == ShiftMode.gMode else "",
                DisplayLabel.begin: self.shiftMode.value,
                DisplayLabel.angle: self.angularMode.getCaption(),
                DisplayLabel.cmpd:  str(self.state),
                DisplayLabel.prog:  ""
                }
            
        return items
    

        
    def _processButton(self, button):
        if button is not None:    
            function = button.getFunction(self.shiftMode)
            if function == CF_switchOn:
                return self.QUIT
            else:
                try: 
                    self.execute(function)
                except ValueError as e:
                    raise ErrorCondition(0, e.args[0])
                except OverflowError as e:
                    raise ErrorCondition(1, e.args[1])
                except StatisticalError as e:
                    raise ErrorCondition(2, e.args[1])
                except MemoryError as e:
                    raise ErrorCondition(3, e.args[0])
        # print(self.primaryDisplay(), self.state)
        


    def inputByTag(self, tag):
        button   = self.buttons.get(tag)
        return self._processButton(button)
    
    
    def inputByKey(self, key, code, shiftKey, ctrlKey, altKey):
        button = self.buttons.fromKey(key)
        if button is not None:
            if shiftKey: self.setShiftMode(ShiftMode.fMode)
            if altKey:   self.setShiftMode(ShiftMode.gMode)
        return self._processButton(button)
        
    
if __name__ == '__main__':
    
    # for tag, bfn in ButtonFunctions().items():
    #     key = tag if len(tag) == 1 else " "
    #     print(bfn.key, bfn)

    try:
        try:
            pass
            # math.sqrt(-1)
            
        except ValueError as e:
            raise ErrorCondition(0, e.args[0])
        except OverflowError as e:
            raise ErrorCondition(1, e.args[1])
        except StatisticalError as e:
            raise ErrorCondition(2, e.args[1])
        except MemoryError as e:
            raise ErrorCondition(3, e.args[0])
    except ErrorCondition as e:
        print(e)
        
    print("done")