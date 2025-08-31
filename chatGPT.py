import requests

inputUser = input("Masukkan teks untuk ChatGPT: ")

api = f"https://api.ryzumi.vip/api/ai/chatgpt?text={inputUser}"
# api = "https://dayoffapi.vercel.app/api?month=7"

response = requests.get(api)

if response.status_code == 200:
    data = response.json()
    print("Jawaban ChatGPT:", data["answer"])
else:
    print("Tidak ada respons dari ChatGPT.")