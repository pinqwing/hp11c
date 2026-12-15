import sys
import unittest

from unittest.suite import TestSuite
from _builder import SuiteBuilder




import tests

testSuite = TestSuite()

builder = SuiteBuilder(testSuite)
builder.addTests(package = tests, recursive = True)
 
runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=20)
runner.run(testSuite)