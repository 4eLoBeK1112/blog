import unittest

from app import app, db


class AuthFlowTest(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = app.test_client()

        with app.app_context():
            db.drop_all()
            db.create_all()

    def test_register_and_login(self):
        register_response = self.client.post(
            '/register',
            data={'username': 'alice', 'password': 'secret123', 'confirm_password': 'secret123'},
            follow_redirects=True,
        )
        self.assertEqual(register_response.status_code, 200)
        self.assertIn(b'Welcome, alice', register_response.data)

        login_response = self.client.post(
            '/login',
            data={'username': 'alice', 'password': 'secret123'},
            follow_redirects=True,
        )
        self.assertEqual(login_response.status_code, 200)
        self.assertIn(b'Welcome', login_response.data)


if __name__ == '__main__':
    unittest.main()
