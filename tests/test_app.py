import unittest
from app.app import AppHandler

class AppTests(unittest.TestCase):
    def test_handler_exists(self):
        self.assertTrue(callable(AppHandler.do_GET))

    def test_handler_name(self):
        self.assertEqual(AppHandler.__name__, "AppHandler")

    def test_health_route_is_defined(self):
        import inspect
        source = inspect.getsource(AppHandler.do_GET)
        self.assertIn("/health", source)
        self.assertIn("healthy", source)

if __name__ == "__main__":
    unittest.main()
