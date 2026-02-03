import requests


proxy_url = "socks5://P7FQ8t:v9bpPd@168.81.236.73:8000"

mda = {
    'http': proxy_url,
    'https': proxy_url
}
response = requests.get("https://www.skiddle.com/whats-on/Birmingham/LAB11/TRMNL-2025-Closing-Party/41361869/", proxies=mda, timeout=10)

if response.status_code == 200:
    print("Прокси работают, соединение установлено успешно")
    print(response.text)
else:
    print(f"Ошибка {response.status_code}")
    


