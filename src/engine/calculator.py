import string
import numbers

from engine.stack import Stack, Memory, MemoryError
from engine import AngularMode
from engine.buttonFunction import ButtonFunctions
from engine.calculatorFunction.statisticalFunctions import StatisticalError
from engine.const import ShiftMode, DisplayLabel, Number
from engine.calculatorFunction import CF_switchOn, ShiftKey
from engine.numberFormat import DisplayMode
from engine.states import Ready, DISPLAY_SIZE
import random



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
        self.prefixed       = False        
    

    def execute(self, function):
        if not issubclass(function, ShiftKey):
            self.setShiftMode(ShiftMode.plain) # shift lasts but a single key
        self.state.handleFunction(function)
        
        
    def executeSequence(self, functions, *args):
        if args: functions = [functions] + list(args)
        
        for function in functions:
            if isinstance(function, numbers.Number):
                self.enter(function)
            elif isinstance(function, str):
                self.inputByTag(function)
            else:
                self.execute(function)
            
            
    def setAngularMode(self, mode: AngularMode):
        self.angularMode = mode
    
    
    def setDisplayMode(self, mode: DisplayMode, decimals = -1):
        self.displayFormat.mode  = mode
        if decimals >= 0:
            self.displayFormat.precision = decimals
        
        
    def setShiftMode(self, mode: ShiftMode):
        if mode != ShiftMode.none:
            self.shiftMode = mode if mode != self.shiftMode else ShiftMode.plain # toggle

            
    def setMemoryOperator(self, operator: str):
        self.memory.operator = operator


    def setRandomSeed(self):
        random.seed(round(10000000000*self.x))
        

    def setState(self, state):
        self.state = state
        state.formatter.setFormat(self.displayFormat)


    def setPrefixed(self, value = True): # prefixed to show entire mantisse
        self.prefixed = value
        
        
    def toRadians(self, value):
        # interpret <value> in current angular mode, return radians
        return self.angularMode.toRadians(value)
            
            
    def fromRadians(self, value):
        # interpret <value> in radians, return current angular mode 
        return self.angularMode.fromRadians(value)
     
     
    def store(self, index, value = None, operator = '='):
        if value is None: value = self.x
        self.memory.store(index, Number(value), operator)
        
        
    def recall(self, index):
        self.enter(self.memory[index])
        
        
    def clearReg(self):
        self.memory.clear()
        

    def clearSigma(self):
        for i in range(6):
            self.memory[i] = Number(0.0)
        self.clearStack()
        

    def getSigma(self):
        return [self.memory[i] for i in range(6)]
                
                
    def round(self):
        self.setX(round(self.x, self.displayFormat.precision))
        
            
    def primaryDisplay(self):    
        if abs(self.x) >= 1E100: # overflow
            if self.prefixed:
                return "9"*10
            else:
                return (" " if self.x > 0 else "-") + "9.999999 99"
        
        elif self.prefixed: # show mantisse
            self.prefixed = False
            s = [c for c in str(self.x) if c in string.digits][:DISPLAY_SIZE-1]
            s+= ['0'] * max(0, DISPLAY_SIZE -1 - len(s))
            return " " + "".join(s)
        
        else:             
            return self.state.toString()
    
    
    def currentDisplay(self):
        # primary display & annunciators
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
        


    def inputByTag(self, tag):
        button   = self.buttons.get(tag)
        self._processButton(button)
    
    
    def inputByShortcutKey(self, key, code, shiftKey, ctrlKey, altKey):
        button = self.buttons.fromShortcut(key)
        if button is not None:
            if shiftKey: self.setShiftMode(ShiftMode.fMode)
            if altKey:   self.setShiftMode(ShiftMode.gMode)
        self._processButton(button)
        
    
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