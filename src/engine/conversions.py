from engine import math
from engine.const import Number, AngularMode



def radToDeg(radians):
    return AngularMode.degrees.fromRadians(radians)  # @UndefinedVariable


def degToRad(degrees):
    return AngularMode.degrees.toRadians(degrees)  # @UndefinedVariable    


def minuteHours(hd):
    f, h = math.modf(hd)
    s, m = math.modf(f * 60)
    return h + (m + Number(0.6) * s) /100



def decimalHours(hms):
    f, h = math.modf(hms)
    s, m = math.modf(f * 100)
    return h + m / 60 + s / 36

