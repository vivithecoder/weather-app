import requests



val = input('Enter City: ')
url = f'https://wttr.in/{val}'
response = requests.get(url)
weather_data = response.text
print(weather_data)
