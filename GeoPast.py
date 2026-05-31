#Перед запуском скачать requests в терминале

import requests # Подключение библиотеки requests для запросов в интернет прямиком Python

city = input("Введите название вашего города: ") # Ввод данных

url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1" # Переменная с ссылкой

response = requests.get(url) # Получение url и отправление запроса
data = response.json()

print(data)

try: #
    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]
except KeyError:
    print("Город не найден")
    exit()

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,precipitation" #Переменная с ссылкой

response = requests.get(url)
data = response.json()
data["current"]["precipitation"]

rain = data["current"]["precipitation"]

if rain > 0: #
    print("Идет дождь, возьмите зонт")
else:
    print("Дождя нет")

print(data["current"]["temperature_2m"])

temp = data["current"]["temperature_2m"]
if temp > 20:
    print("Хотите позагорать?")
elif temp > 10:
    print("Можно гулять без куртки, но стоит взять её на всякий случай :)")
else:
    print("Холодно")

url = f"https://api.ipify.org" 
response = requests.get(url)
data = response.text
print(f"IP с которого идет запрос: {data}")