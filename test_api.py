import unittest
import requests

class TestScriptAPI(unittest.TestCase):
    def setUp(self):
        self.usuario = "user"
        self.contrasena = "pass"
        self.auth = (self.usuario, self.contrasena)

    def test_get(self):
        url = "https://httpbin.org/basic-auth/user/pass"
        respuesta = requests.get(url, auth=self.auth)
        self.assertEqual(respuesta.status_code, 200)
        self.assertTrue(respuesta.json().get("authenticated"))

    def test_post(self):
        url = "https://httpbin.org/post"
        datos = {"nombre": "Cristian"}
        respuesta = requests.post(url, auth=self.auth, json=datos)
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.json()["json"], datos)

    def test_patch(self):
        url = "https://httpbin.org/patch"
        datos = {"nombre": "Nuevo nombre"}
        respuesta = requests.patch(url, auth=self.auth, json=datos)
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.json()["json"], datos)

    def test_delete(self):
        url = "https://httpbin.org/delete"
        respuesta = requests.delete(url, auth=self.auth)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("url", respuesta.json())

if __name__ == '__main__':
    unittest.main()
