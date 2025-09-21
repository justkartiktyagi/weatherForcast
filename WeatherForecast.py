from tkinter import * 
import requests
from tkinter import messagebox

BASE_URL = "http://api.weatherapi.com/v1/current.json"
API_KEY = "e90129f8de43497a9b1110325251909"
def get_weather():
    city = city_entry.get()
    country = country_entry.get()
    if country:
        city = f"{city},{country}"

    params = {
        "key": API_KEY,
        "q": city,
    }

    response = requests.get(BASE_URL, params=params)
    weather_data = response.json()

    if "error" not in weather_data:
        location = weather_data['location']
        current = weather_data['current']
        result_text.set(
        f"\nWeather Report for {location['name']}, {location['country']}: \n"
        f"Temperature: {current['temp_c']}°C \n"
        f"Condition: {current['condition']['text']} \n"
        f"Humidity: {current['humidity']}% \n"
        f"Wind Speed: {current['wind_kph']} kph \n"
        )
    else:
        messagebox.showerror("Error:", weather_data["error"]["message"])
win = Tk()
win.title("Weather Forecast")
win.geometry("400x300")
win.resizable(False,False)
win.config(bg="lightblue")

#city input
cityname = Label(win,text="City Name:",bg="lightblue",font=("Arial",12)).place(x=20,y=30)
city_entry = Entry(win,width=30)
city_entry.place(x=130,y=30)

#country input
countryname = Label(win,text="Country Name:",bg="lightblue",font=("Arial",12)).place(x=20,y=70)
country_entry = Entry(win,width=30)
country_entry.place(x=130,y=70)

#submit button
submit_btn = Button(win,text="Check Weather",bg="blue",fg="white",font=("Arial",12),command=get_weather)
submit_btn.place(x=150,y=110)

#weather display
result_text = StringVar()
result_label = Label(win,textvariable=result_text,bg="lightblue",font=("Arial",12))
result_label.place(x=20,y=150)
win.mainloop()