import os
import requests

token = os.getenv("ZENODO_TOKEN")
if not token:
    print("❌ ZENODO_TOKEN no definido")
    exit(1)

headers = {"Authorization": f"Bearer {token}"}

# 1. Probar listado de depósitos (debería devolver 200)
resp = requests.get("https://zenodo.org/api/deposit/depositions", headers=headers)
print(f"Listado: {resp.status_code}")

# 2. Probar búsqueda por título (tu endpoint exacto)
url = "https://zenodo.org/api/deposit/depositions?q=title%3A%22UNIHOLOG+-+Publicaciones%22&status=published"
resp = requests.get(url, headers=headers)
print(f"Búsqueda: {resp.status_code}")
if resp.status_code == 200:
    print("✅ Token funciona correctamente")
else:
    print(f"❌ Error: {resp.text}")