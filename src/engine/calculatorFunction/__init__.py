import inspect
import re
from engine import math
from engine.const import AngularMode, ShiftMode
from engine.numberFormat import DisplayMode



class fancytype(type):
    
    def __str__(cls):  # @NoSelf
        # class to string behaviour
        try:
            return cls.__className__()
        except AttributeError:            
            return cls.__name__            

    
    def __className__(cls): # @NoSelf
        return f"{cls.__name__}"            
        

    def spawn(cls, name, **kwargs):  # @NoSelf
        # quickly create simple subclass
        kwargs.update(dict(className = name))
        return type(f"{name}", (cls,), kwargs)
        return type(f"{cls} -> {name}", (cls,), kwargs) # alternative name




class CalculatorFunction(metaclass = fancytype):
    _subclasses_ = {}
    argCount     = 0 # number of operands to pull from the stack = nr of args offered to __exec__
    numeric      = False
    # returnMode   = ShiftMode.none
    affectsLastX = False     
    
    @classmethod
    def registerSubclasses(cls):
        module = inspect.getmodule(inspect.stack()[1].frame)
        for _, member in inspect.getmembers(module, inspect.isclass):
            if issubclass(member, cls):
                cls._subclasses_[member.getCaption().upper()] = member
        
        
    @classmethod
    def bareCaption(cls):
        caption = cls.caption if hasattr(cls, "caption") else cls.__doc__
        return str("" if caption is None else caption) 
        
        
    @classmethod
    def getCaption(cls):
        caption = cls.bareCaption()
        return str(re.sub(r"\^(.+)", r"<sup>\1</sup>", str(caption)))

        
    @classmethod
    def _execute(cls, this):
        if cls.affectsLastX:
            this.saveX()
        cls.__exec__(this)
        # print(cls)
        
    @classmethod
    def execute(cls, this):
        # save last X:
        if cls.affectsLastX:
            this.saveX()
            
        # pull operands from the stack:
        args = this.pop(cls.argCount)
        
        # call specific execution:
        ret = cls.__exec__(this, *args)
        
        # push result back onto the stack:
        this.push(ret)

        
        
        
    @classmethod
    def checkExecParams(cls):
        x = getattr(cls, "__exec__", None)
        if x is not None:
            sig     = inspect.signature(x)
            params  = set(sig.parameters)
            params.remove("this")
            return (len(params) == cls.argCount), cls.argCount, params 
        return True, cls.argCount, set()
    
                
    @classmethod
    def subclassesWithWrongParamCount(cls):
        for sub in cls.all():
            if "CF_" in sub.__name__:
                ok, n, params = sub.checkExecParams()
                if not ok:
                    yield (sub)

    
    @classmethod
    def subclassesWithoutExec(cls):
        
        def definingClass(meth):
            for cls in inspect.getmro(meth.__self__):
                if meth.__name__ in cls.__dict__: 
                    return cls
                
        for sub in cls.all():
            if "CF_" in sub.__name__:
                try:        x = getattr(sub, "__exec__")
                except:     yield (sub)
    
    # @classmethod
    # def __exec__(cls, this): ... s. subclassesWithoutExec()


    @classmethod
    def all(cls):
        for sub in cls._subclasses_.values():
            yield sub
            
            
    @classmethod
    def find(cls, caption):
        return cls._subclasses_.get(caption.upper())
            
            
    @classmethod
    def check(cls):
        if not cls.getCaption():
            print(f"class '{cls}' doesn't have its caption defined ")


# ---------------------------------------------------------------------------------------------------------------------

class NumberKey(CalculatorFunction): 
    numeric = True
    
    @classmethod
    def numValue(cls):
        try:                return int(cls.caption) 
        except ValueError:  return math.nan
        
    @classmethod
    def isFigure(cls):
        return not math.isnan(cls.numValue())
            
            
    @classmethod
    def execute(cls, this):
        # 'this' in NumberKeys points to an InputState that does not
        # conform the interface of stack. 
        cls.__exec__(this)

    
    @classmethod
    def __exec__(cls, this):
        value = cls.value if hasattr(cls, "value") else cls.caption 
        this.addToInput(value)

    
CF_number_0     = NumberKey.spawn("CF_number_0",        caption = "0")
CF_number_1     = NumberKey.spawn("CF_number_1",        caption = "1")
CF_number_2     = NumberKey.spawn("CF_number_2",        caption = "2")
CF_number_3     = NumberKey.spawn("CF_number_3",        caption = "3")
CF_number_4     = NumberKey.spawn("CF_number_4",        caption = "4")
CF_number_5     = NumberKey.spawn("CF_number_5",        caption = "5")
CF_number_6     = NumberKey.spawn("CF_number_6",        caption = "6")
CF_number_7     = NumberKey.spawn("CF_number_7",        caption = "7")
CF_number_8     = NumberKey.spawn("CF_number_8",        caption = "8")
CF_number_9     = NumberKey.spawn("CF_number_9",        caption = "9")
CF_decimalPoint = NumberKey.spawn("CF_decimalPoint",    caption = ".")
CF_backarrow    = NumberKey.spawn("CF_backarrow",       caption = "←", value = chr(8))
    

class UserKey(CalculatorFunction): pass
CF_userKeyA = UserKey.spawn("CF_userKeyA", caption = "A")
CF_userKeyB = UserKey.spawn("CF_userKeyB", caption = "B")
CF_userKeyC = UserKey.spawn("CF_userKeyC", caption = "C")
CF_userKeyD = UserKey.spawn("CF_userKeyD", caption = "D")
CF_userKeyE = UserKey.spawn("CF_userKeyE", caption = "E")
    

class ShiftKey(CalculatorFunction): 
    @classmethod
    def __exec__(cls, this):
        if cls.mode != ShiftMode.none:
            this.setShiftMode(cls.mode)
    
        
CF_shiftF               = ShiftKey.spawn("CF_shiftF",           caption = "f",      mode = ShiftMode.fMode)
CF_shiftG               = ShiftKey.spawn("CF_shiftG",           caption = "g",      mode = ShiftMode.gMode)
CF_hyperbolic           = ShiftKey.spawn("CF_hyperbolic",       caption = "HYP",    mode = ShiftMode.hyperbole)
CF_hyperbolicInv        = ShiftKey.spawn("CF_hyperbolicInv",    caption = "HYP^-1", mode = ShiftMode.hyper_inv)



class SetAngularMode(CalculatorFunction):
    @classmethod
    def __exec__(cls, this): this.setAngularMode(cls.mode)
    
CF_angleModeDegrees     = SetAngularMode.spawn("CF_angleModeDegrees", caption = "DEG", mode = AngularMode.degrees)
CF_angleModeRadians     = SetAngularMode.spawn("CF_angleModeRadians", caption = "RAD", mode = AngularMode.radians)
CF_angleModeGrades      = SetAngularMode.spawn("CF_angleModeGrades",  caption = "GRD", mode = AngularMode.grades)



class _HBC_(CalculatorFunction):
    lastX              = lambda this: this.lastX()
    clearX             = lambda this: this.setX(0)
    clearReg           = lambda this: this.clearReg()
    clearStat          = lambda this: this.clearSigma()
    enter              = lambda this: this.enter()
    round              = lambda this: this.round()
    Pass               = lambda this: None
    
    
class HandledByCalculator(_HBC_):
    implementation      = _HBC_.Pass
    
    @classmethod
    def __exec__(cls, this): 
        cls.implementation(this)
    

CF_NOP                  = HandledByCalculator.spawn("CF_NOP",                caption = "")
CF_switchOn             = HandledByCalculator.spawn("CF_switchOn",           caption = "ON")
CF_enterExponent        = HandledByCalculator.spawn("CF_enterExponent",      caption = "EEX")
CF_storeValue           = HandledByCalculator.spawn("CF_storeValue",         caption = "STO")
CF_recallValue          = HandledByCalculator.spawn("CF_recallValue",        caption = "RCL")
CF_notationModeEng      = HandledByCalculator.spawn("CF_notationModeEng",    caption = "ENG")
CF_notationModeFix      = HandledByCalculator.spawn("CF_notationModeFix",    caption = "FIX")
CF_notationModeSci      = HandledByCalculator.spawn("CF_notationModeSci",    caption = "SCI")

CF_enter                = HandledByCalculator.spawn("CF_enter",              caption = "ENTER", implementation = _HBC_.enter)
CF_lastX                = HandledByCalculator.spawn("CF_lastX",              caption = "LSTx",  implementation = _HBC_.lastX)
CF_clearX_Register      = HandledByCalculator.spawn("CF_clearX_Register",    caption = "CLx",   implementation = _HBC_.clearX)
CF_clearRegisters       = HandledByCalculator.spawn("CF_clearRegisters",     caption = "REG",   implementation = _HBC_.clearReg)
CF_clearStatistics      = HandledByCalculator.spawn("CF_clearStatistics",    caption = "Σ",     implementation = _HBC_.clearStat)
CF_round                = HandledByCalculator.spawn("CF_round",              caption = "RND",   implementation = _HBC_.round)



class CF_showMantissa(CalculatorFunction):
    caption = "PREFIX"

    @classmethod
    def __exec__(cls, this):
        this.prefixed = True
         
        
CalculatorFunction.registerSubclasses()

if __name__ == '__main__':
    from engine import *
    from _collections import defaultdict
    
    def reportSubclasses(Functions, category = "reported"):
        modules = defaultdict(list)
        for cls in Functions:
            modules[inspect.getmodule(cls).__name__].append(cls)        
                    
        if any(modules):
            print(f"----- {category} ---------------:")
            
        for mod, subs in modules.items():
            print(f"\n* in {mod}: ----- ")
            for sub in sorted(subs, key = lambda sub: str(sub)): 
                print(f"    - {sub}")
        print("\n\n")
                
                
    reportSubclasses(CalculatorFunction.subclassesWithoutExec(), "missing __exec__()")
    reportSubclasses(CalculatorFunction.subclassesWithWrongParamCount(), "__exec__() parameter mistmatch")


