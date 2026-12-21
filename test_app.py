import unittest
import app


class TestCases(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(app.subtotal([]) == 0)

    def test_case_2(self):
        self.assertTrue(app.subtotal([("a",2,150)]*2) == 300)

    def test_case_3(self):
        self.assertTrue(app.subtotal([("a",1,100),("a",0,100)]) == 0)

    def test_rejection(self):
        with self.assertRaises(ValueError):
            app.subtotal([("a",-1,50)])
