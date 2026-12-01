import string
from engine.stack import Stack, Memory
from engine.arithmeticFunction import *
from engine.stackFunction import *
from enum import Enum

from engine.calculatorFunction import CF_switchOn
from engine.buttonFunction import ButtonFunctions
from engine import AngularMode
from engine.numberFormat import NumberFormat, DisplayMode
from engine.states import NormalInput, EnterExponent, Ready


class DisplayFormat:
    def __init__(self, mode = DisplayMode.fixed, decimals = 4, decimalSeparator = '.', thousandGrouper = " "):
        self.sepDec     = decimalSeparator
        self.sep1000    = thousandGrouper
        self.mode       = mode
        self.precision  = decimals


        
        
class HP11C(Stack):
    QUIT  = "$quit application"
    DEBUG = "$debugger"


    def __init__(self):
        super().__init__()
        self.angularMode    = AngularMode.radians
        self.buttons        = ButtonFunctions()
        self.display        = "None"
        self.displayFormat  = DisplayFormat(mode = DisplayMode.fixed)
        self.memory         = Memory(20)
        self.shiftMode      = ShiftMode.plain
        self.state          = Ready(self)
        

    def execute(self, function):
        self.state.handleFunction(function)
        self.setShiftMode(function.retVal())
        

    def __getX(self, input = False):
        if self.receivingInput or input:
            try:    result = float(self.userInput) * 10**int(self.userExpnt)
            except: result = 0.
        else:
            result = super().getX()
        return result
    
    
    def setX(self, value):
        super().setX(value)
        self.display = self.state.toString()
    
    
    def setAngularMode(self, mode: AngularMode):
        self.angularMode = mode
    
    
    def setDisplayMode(self, mode: DisplayMode):
        self.displayFormat.mode  = mode
        self.state.formatter.setFormat(self.displayFormat)
        
        
    def setShiftMode(self, mode: ShiftMode):
        if mode != ShiftMode.none:
            self.shiftMode = mode if mode != self.shiftMode else ShiftMode.plain # toggle
            
        if self.shiftMode in (ShiftMode.store, ShiftMode.recall):
            self.memory.setIntention(self.shiftMode) 

    
    def setMemoryOperator(self, operator: str):
        self.memory.operator = operator


    def setState(self, state):
        self.state = state
        state.formatter.setFormat(self.displayFormat)

        
    def toRadians(self, value):
        return self.angularMode.toRadians(value)
            
            
    def fromRadians(self, value):
        return self.angularMode.fromRadians(value)
            
            
    def addToInput(self, s):
        match self.shiftMode:
            
            case ShiftMode.store:
                if self.memory.handleInput(s):
                    self.memory.store(self.x)
                    self.setShiftMode(ShiftMode.plain)
                    
            case ShiftMode.recall:
                if self.memory.handleInput(s):
                    self.enter(self.memory.recall())
                    self.setShiftMode(ShiftMode.plain)
                    
            case _:
                self.state.addCharacter(s)
                self.setX(self.userInput.value())
     
     
    def store(self, index):
        self.memory[index] = self.x
        
        
    def recall(self, index):
        self.enter(self.memory[index])
        
        
    def clearReg(self):
        self.memory.clear()
        

    def clearSigma(self):
        for i in range(6):
            self.memory[i] = 0.0
        self.clearStack()
        
         
    def currentDisplay(self):   
        return self.display

    
    def calculatorKey(self, tag):
        button   = self.buttons.get(tag)
        function = button.getFunction(self.shiftMode)
        if function == CF_switchOn:
            return self.QUIT
        else: 
            self.execute(function)
            return self.currentDisplay()

    
    def keyboardKey(self, key, code, shiftKey, ctrlKey, altKey):
        if key in string.digits + ".":
            return self.calculatorKey(key)
        
        else:
            function = CalculatorFunction.find(key) # todo: shiftmode
            if function is not None:
                self.execute(function)
                return self.currentDisplay()
    
    
        

        