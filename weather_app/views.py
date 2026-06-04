from django.shortcuts import render
import requests
import datetime

# Create your views here.
def index(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'hyderabad'
    API_KEY = '85cf5221325d0c261fec8785f641b6ec'
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}'
    PARAMS = {'units':'metric'}
    response = requests.get(url, params=PARAMS).json()
    temperature = response['main']['temp']
    icon = response['weather'][0]['icon']
    description = response['weather'][0]['description']
    date = datetime.date.today()
    return render(request, 'index.html', {'temperature': temperature, 'icon': icon, 'description': description, 'date': date, 'city': city})