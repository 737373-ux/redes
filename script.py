import requests

usuario = "user"
contrasena = "pass"

print("\n--- GET ---")
url_get = "https://httpbin.org/basic-auth/user/pass"
respuesta_get = requests.get(url_get, auth=(usuario, contrasena))
print("Código de estado:", respuesta_get.status_code)
print("Respuesta:", respuesta_get.json() if respuesta_get.status_code == 200 else respuesta_get.text)

print("\n--- POST ---")
url_post = "https://httpbin.org/post"
datos_post = {"nombre": "Cristian"}
respuesta_post = requests.post(url_post, auth=(usuario, contrasena), json=datos_post)
print("Código de estado:", respuesta_post.status_code)
print("Respuesta:", respuesta_post.json())

print("\n--- PATCH ---")
url_patch = "https://httpbin.org/patch"
datos_patch = {"nombre": "Nuevo nombre"}
respuesta_patch = requests.patch(url_patch, auth=(usuario, contrasena), json=datos_patch)
print("Código de estado:", respuesta_patch.status_code)
print("Respuesta:", respuesta_patch.json())

print("\n--- DELETE ---")
url_delete = "https://httpbin.org/delete"
respuesta_delete = requests.delete(url_delete, auth=(usuario, contrasena))
print("Código de estado:", respuesta_delete.status_code)
print("Respuesta:", respuesta_delete.json())
