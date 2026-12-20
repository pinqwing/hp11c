import  math as builtinMath # to avoid cicular refs
from enum import Enum
from decimal import Decimal, getcontext, ROUND_HALF_UP


NUMBER_MODE = "decimal"

match NUMBER_MODE:
    
    case "float":
        # float causes issues when rounding to .9999999 in sexagesimal conversions
        Number = float

    case "decimal":
        getcontext().prec = 10
        getcontext().rounding = ROUND_HALF_UP
        
        def Number(value=0, context=None) -> Decimal:
            if isinstance(value, Decimal):
                return value
            if isinstance(value, float):
                value = Decimal(value) + Decimal(0.0) # alternative: str(value)
            return Decimal(value, context)

    case _:
        raise Exception(f'unsupoorted number mode "{NUMBER_MODE}"')
    

class AngularMode(Enum):
    radians     = "rad",    Number(1.0)
    degrees     = "deg",    Number(180 / builtinMath.pi)
    grades      = "grad",   Number(200 / builtinMath.pi)
    
    def getCaption(self):
        return self.value[0]
    
    def toRadians(self, angle):
        return Number(angle) / self.value[1] 
    
    def fromRadians(self, angle):
        return Number(angle) * self.value[1] 
    
    @classmethod
    def degreesForAll(cls, degrees):
        rad = cls.degrees.toRadians(Number(degrees))
        return rad, degrees, cls.grades.fromRadians(rad)

    
    
class ShiftMode(Enum):
    none        = -1
    plain       = ""
    fMode       = "f"     
    gMode       = "g"
    hyperbole   = "hyp"     # HYP   [function]
    hyper_inv   = "hyp-1"     # HYP-1 [function]
    decimals    = "dec"     # FIX/SCI.ENG [#]
    # store       = "sto"
    # recall      = "rcl"
    
    
    def index(self):
        match self:
            case ShiftMode.fMode: return 0    
            case ShiftMode.plain: return 1    
            case ShiftMode.gMode: return 2    
        return -99999


class DisplayLabel(Enum):
    # labels & info-tems used in the html display
    all   = "*"
    displ = "lblMantissa"
    user  = "lblUser"
    f     = "lblFmod"
    g     = "lblGmod"
    begin = "lblBgin"
    angle = "lblGrad"
    cmpd  = "lblCmpd"
    prog  = "lblPrgm"


