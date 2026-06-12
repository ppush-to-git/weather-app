import requests
from flask import Flask,request,render_template
def getWeather(name):
    parageo={'name':name,
            'count':1}
    reqgeocode=requests.get(r'https://geocoding-api.open-meteo.com/v1/search',params=parageo)
    if reqgeocode.status_code==200:
        geodata=reqgeocode.json()
        if 'results' in geodata and len(geodata['results'])>0:
            lat=geodata['results'][0]['latitude']
            lon=geodata['results'][0]['longitude']
            parameters={'latitude':lat,
                        'longitude':lon,
                        'daily':'apparent_temperature_mean,apparent_temperature_max,apparent_temperature_min,precipitation_probability_mean',
                        'current':'temperature_2m'}
            r=requests.get(r"https://api.open-meteo.com/v1/forecast",params=parameters)
            response=r.status_code
            data=r.json()
            if response==200:
                return{"current": f"{data['current']['temperature_2m']}{data['current_units']['temperature_2m']}",
                        "feels": f"{data['daily']['apparent_temperature_mean'][0]}{data['daily_units']['apparent_temperature_mean']}",
                        "max": f"{data['daily']['apparent_temperature_max'][0]}{data['daily_units']['apparent_temperature_max']}",
                        "min": f"{data['daily']['apparent_temperature_min'][0]}{data['daily_units']['apparent_temperature_min']}",
                        "precipitation": f"{data['daily']['precipitation_probability_mean'][0]}{data['daily_units']['precipitation_probability_mean']}"
                }
            else:
                return("Error Occured")
        else:
            return None
    else:
        return("Error Occured")   


app = Flask(__name__)
@app.route("/")
def home():
    return "Home Page I Suppose"
@app.route("/weather",methods=['GET','POST'])
def weather():
    if request.method=='POST':
        city=(request.form["city"]).capitalize()
        weath=getWeather(city)
        return render_template('weather.html',city=city.capitalize(),Weather=weath)
    return render_template('index.html')
app.run(debug=True)
