import unittest
from common.driver import Driver

class MyTest(unittest.TestCase):


    def setUp(self):
        pass

    @classmethod
    def setUpClass(cls):
        cls.driver = Driver().startUp()

    def tearDown(self):
        pass

    @classmethod
    def tearDownClass(cls):
        pass



