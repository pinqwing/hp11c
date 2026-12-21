# hp11c (HPy11c??) - python rebuild of the famous hp11c RPN calculator

My good old hp11c RPN pocket calculator, now over 40 years old, is still working.
(I only once had to restore the corroded battery contacts). I still love it and can't do without it.
Only, gout is striking in some buttons and I do not know how long it will hold up.
Therefore I decided to recreate it in Python so I can run it on my computer.

## Features:

* visually identical to th original
* all modes and functions work the same as on the original
* fully extensible (it is python, after all...)
* debug window showing stack & registers (press '?' or click logo)

### not (yet?) or differently implemented:
* programming
* prefix keys (f, g, hyp) are canceled when pressed twice
* f-PREFIX does not hold when the key continues to be pressed
* no low-battery indicator
* keyboard shortcuts for all keys; use shift+key for f shifted functions and alt+key for g-shifted functions.
* EEx _will_ operate with a number having more than seven integer digits or a decimal number having more than five zeros
preceding the first significant digit. However, the display may temporarily overflow.

The original calculator had a limited programming memory and an even more limited programming user interface.
Those days it was the state of the art, but at present it seems masochism to create programs that way.
I am not sure whether I will implement the programming interface and executioner.



* The owner's manual is available for download from https://literature.hpcalc.org/community/hp11c-oh-en.pdf


* Development is in progress, but nearing completion of the first phase.

### shortcut keys:

```
        --------   --------   --------   --------   --------   --------   --------   --------   --------   --------
           11    |    12    |    13    |    14    |    15    |    16    |    17    |    18    |    19    |    10    | 
           √x    |   e^-1   |   10^x   |   y^x    |   1/x    |   CHS    |    7     |    8     |    9     |    ÷     | 
  f:       A     |    B     |    C     |    D     |    E     |    π     |   FIX    |   SCI    |   ENG    |   x≤y    | 
  g:       x²    |    LN    |   LOG    |    %     |    Δ%    |   ABS    |   DEG    |   RAD    |   GRD    |   x<0    | 
  key:         a |        b |        c |        d |        e |        n |        7 |        8 |        9 |        / | 
        --------   --------   --------   --------   --------   --------   --------   --------   --------   --------
           21    |    22    |    23    |    24    |    25    |    26    |    27    |    28    |    29    |    20    | 
          SST    |   GTO    |   SIN    |   COS    |   TAN    |   EEX    |    4     |    5     |    6     |    ×     | 
  f:      LBL    |   HYP    |  x↔(i)   |   (i)    |    I     |    →R    |   x↔I    |   DSE    |   ISG    |   x>y    | 
  g:      BST    |  HYP^-1  |  SIN^-1  |  COS^-1  |  TAN^-1  |    →P    |    SF    |    CF    |    F?    |   x>0    | 
  key:         l |        h |        s |        k |        t |        x |        4 |        5 |        6 |        * | 
        --------   --------   --------   --------   --------   --------   --------   --------   --------   --------
           31    |    32    |    33    |    34    |    35    |    36    |    37    |    38    |    39    |    30    | 
          R/S    |   GSB    |    R↓    |   x↔y    |    ←     |  ENTER   |    1     |    2     |    3     |    -     | 
  f:      PSE    |    Σ     |   PRGM   |   REG    |  PREFIX  |  RAN #   |   Px,y   |  →H.MS   |   →RAD   |   x≠y    | 
  g:      P/R    |   RTN    |    R↑    |   RND    |   CLx    |   LSTx   |   Cx,y   |    →H    |   →DEG   |   x≠0    | 
  key:         ; |        q |        r |        y |   delete |    enter |        1 |        2 |        3 |        - | 
        --------   --------   --------   --------   --------   --------   --------   --------   --------   --------
           41    |    42    |    43    |    44    |    45    |          |    47    |    48    |    49    |    40    | 
           ON    |    f     |    g     |   STO    |   RCL    |          |    0     |    .     |    Σ+    |    +     | 
  f:      n/a    |    f     |    g     |   FRAC   |   USER   |          |    x!    |   Ŷ+r    |   L.R.   |   x=y    | 
  g:      n/a    |    f     |    g     |   INT    |   MEM    |          |     x̄    |    s     |    Σ-    |   x=0    | 
  key:         ✖ |        f |        g |        ] |        [ |          |        0 |        . |        = |        + | 
        --------   --------   --------   --------   --------   --------   --------   --------   --------   --------
```
