import unittest
import warnings
from pathlib import Path



class CustomTestCase(unittest.TestCase):

    currentTest     = "(unknown)"
    skippingReason  = None
    warnings        = []

    
    def __str__(self):
        return f"  \u25AA {self._testMethodName:30s}"
        return f"{type(self).__name__}.{self._testMethodName}"

    
    def _callTestMethod(self, method):
        # we don't need those deprecation warnings
        method()


    def assertSameMethods(self, meth1: callable, meth2: callable, msg = None):
        if None in (meth1, meth2):
            self.assertIs(meth1, meth2, msg)
        else:
            self.assertIs(meth1.__func__, meth2.__func__, msg)


    def assertNotSameMethods(self, meth1: callable, meth2: callable, msg = None):
        if None in (meth1, meth2):
            self.assertIsNot(meth1, meth2, msg)
        else:
            self.assertIsNot(meth1.__func__, meth2.__func__, msg)


    # === skipping tests: =====    
    @classmethod
    def allowedToRun(cls): 
        return not bool(CustomTestCase.skippingReason)

    @classmethod
    def skipRemainingTests(cls, reason = "canceled"):
        CustomTestCase.skippingReason = reason
        
        
    def _callSetUp(self):
        method = self._testMethodName
        type(self).currentTest = method

        if getattr(method, "rollbackRequired", False):
            if not self.allowedToRun():
                self.skipTest(self.skippingReason)
        super()._callSetUp()

        
    @classmethod
    def setUpClass(cls):
        print(f"\n{'-'*60}\n    case: {cls.__name__}\n{'-'*60}")
        # === manage warnings: =====
        cls.warnings = []
        cls.warningsProc = warnings.showwarning
        warnings.showwarning = cls.addWarning
    
    
    @classmethod
    def tearDownClass(cls):
        warnings.showwarning = cls.warningsProc
        for args, kwargs in cls.warnings:
            warnings.showwarning(*args, **kwargs)
           
            
    @classmethod
    def addWarning(cls, *args, **kwargs):
        args[0].source = cls.currentTest
        cls.warnings.append((args, kwargs))
        
        
    # === other: =====
    def nyi(self):
        warnings.warn("test not yet implemented'", stacklevel=2) #, category=Informing)        



