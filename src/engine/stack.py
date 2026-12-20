from collections import deque
from engine.const import Number, ShiftMode
import string
from _py_warnings import deprecated

"""
There are four functions — [ENTER], [CLx], [Σ+], and [Σ-] — which
disable the stack. They do not provide for the lifting of the stack
when the next number is keyed in. Following the execution of one
of these functions, keying in a new number will simply write over
the currently displayed number instead of causing the stack to lift.
(Although the stack lifts when [ENTER] is pressed, it will not lift
when the next number is keyed in. TODO!!
"""
class Stack(deque): 
    
    def __init__(self):
        super().__init__(maxlen = 4)
        self.clearStack()
        self._lastX  = 0.0
        self._lifted = True


    def __str__(self):
        return str(list(self))

        
    def clearStack(self):
        self.clear()
        self.extend([0.0] *4)
        

    def lift(self, newX = None, forceExecution = False):
        if forceExecution or not self._lifted:
            super().pop()
            self.insert(0, self.x if newX is None else Number(newX))
            self.lifted = True


    def enter(self, newX = None):
        self.lift(newX, forceExecution = True)


    def push(self, v):
        match v:
            case None:
                return
            case tuple()|list():
                for r in reversed(v):
                    self.enter(r)
            case _:
                self.enter(v)


    def enterSequence(self, *newValues):
        for nv in newValues:
            self.enter(nv)
            
             
    def lastX(self):
        self.enter(self._lastX)


    def getX(self):
        return self[0]
    
    
    def setX(self, value):
        self[0]     = Number(value)

        
    def insertX(self, value):
        self.lift() # effective only if required
        self.replaceX(value)


    def saveX(self):        
        self._lastX = self.x
        
        
    def setY(self, value):
        self[1]     = Number(value)
        
        
    def joinXY(self, newXvalue):
        self.pop()
        self.setX(newXvalue)

    
    def pop(self, n=1) -> list:
        result = []
        for _ in range(n):
            result.append(self.popleft())
            self.append(self.z)
        return result


    def rollDown(self):
        self.rotate(-1)

        
    def rollUp(self):
        self.rotate(+1)


    def swap(self):
        self.insert(1, self.popleft())


    x = property(getX, setX)
    y = property(lambda s: s[1])
    z = property(lambda s: s[2])
    t = property(lambda s: s[3])


class MemoryError(KeyError): pass

class Memory():
    def __init__(self, size = 100):
        self.__items__ = {i: Number(0.000) for i in range(size)}
        # self.setIntention(ShiftMode.none)
        

    def __setitem__(self, key, value):
        if key not in self.__items__:
            raise MemoryError(f"Not a memory register: '{key}'")
        else:
            self.__items__[key] = Number(value)    
            
            
    def __getitem__(self, key):
        if key not in self.__items__:
            raise MemoryError(f"Not a memory register: '{key}'")
        else:
            return self.__items__[key]    
            
            
    def clear(self):
        for k in self.__items__:
            self.__items__[k] = Number(0.000)
    
    
    def recall(self):
        index = self.index
        self.setIntention(ShiftMode.none)
        return self[index]
            
    
    def store(self, index, x, operator = '='):
        match operator:
            case '=':       self[index]  = x
            case '+':       self[index] += x
            case '-':       self[index] -= x
            case '*'|'×':   self[index] *= x
            case '÷'|'/':   self[index] /= x
            
        # print(f"reg[{index}] {t} --> {self[index]}")
    
    
    
    
    
    #