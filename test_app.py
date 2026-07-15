import unittest
from app import app


class AuthenticatorTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], 'ok')

    def test_register_and_login(self):
        response = self.client.post('/api/register', json={
            'name': 'Test User',
            'email': 'test@example.com',
            'password': 'secret123'
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json()['ok'])

        login_response = self.client.post('/api/login', json={
            'email': 'test@example.com',
            'password': 'secret123'
        })
        self.assertEqual(login_response.status_code, 200)
        self.assertTrue(login_response.get_json()['ok'])

    def test_verify_seed(self):
        response = self.client.post('/api/verify', json={'code': 'SEED-1001'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json()['ok'])


if __name__ == '__main__':
    unittest.main()
