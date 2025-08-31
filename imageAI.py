import requests
from PIL import Image
from io import BytesIO


urlImage = input("Link Foto Instagram : ")  # Pastikan input tidak mengandung spasi di awal/akhir

link = f"https://api.ryzumi.vip/api/ai/toanime?url={urlImage}&style=anime"

response = requests.get(link)

if response.status_code == 200:
    data = response.text
    print("Data berhasil diambil:")
    img = Image.open(BytesIO(response.content))
    img.show()
    #  with open("anime_ai.jpg", "wb") as f:
    #     f.write(response.content)
    #     print("Gambar berhasil disimpan.")
else:
    print("Gagal mengambil data. Status code:", response.status_code)
    print("Pesan:", response.text)