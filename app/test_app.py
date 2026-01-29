import unittest
from app.main import app


class TestIndex(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_home_status(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Containerized Application Deployment on Cloud", response.data)


if __name__ == '__main__':
    unittest.main()
