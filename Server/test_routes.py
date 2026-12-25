"""Run Python's unittest with a local in-memory client. No biological inputs."""
import io
from pathlib import Path
import unittest

from srv import create_app


class RouteTests(unittest.TestCase):
    def setUp(self):
        self.seen = []

        def stub(filename):
            self.seen.append(filename)
            self.assertEqual(Path(filename).read_bytes(), b'synthetic fixture')
            return 0.125, None

        self.client = create_app(predict=stub).test_client()

    def test_connection(self):
        self.assertEqual(self.client.get('/').text, 'Successful Connection')

    def test_rejects_missing_image(self):
        self.assertEqual(self.client.post('/x').status_code, 400)
        self.assertEqual(self.client.get('/x').status_code, 405)
        self.assertEqual(self.seen, [])

    def test_rejects_unsupported_filename(self):
        response = self.client.post('/x', data={'image': (io.BytesIO(b''), 'demo.txt')})
        self.assertEqual(response.status_code, 415)
        self.assertEqual(self.seen, [])

    def test_uses_the_uploaded_bytes_and_cleans_up(self):
        for _ in range(2):
            payload = (io.BytesIO(b'synthetic fixture'), 'example.jpg')
            response = self.client.post('/x', data={'image': payload})
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.text, '12.5 %')
        self.assertEqual(len(set(self.seen)), 2)
        for filename in self.seen:
            self.assertFalse(Path(filename).exists())


if __name__ == '__main__':
    unittest.main()
