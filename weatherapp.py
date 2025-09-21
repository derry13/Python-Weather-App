#weather app
import PyQt5.QtWidgets
import requests
import sys
import PyQt5
from datetime import datetime

api_key = "9f6dff7e3994362bfd8041b83070440f"
days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

class WeatherApp(PyQt5.QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather App")
        self.setGeometry(360, 200, 1200, 680)
        self.initUI()

    def initUI(self):

        self.day1_section = PyQt5.QtWidgets.QWidget(self)
        self.day2_section = PyQt5.QtWidgets.QWidget(self)
        self.day3_section = PyQt5.QtWidgets.QWidget(self)
        self.day4_section = PyQt5.QtWidgets.QWidget(self)
        self.day5_section = PyQt5.QtWidgets.QWidget(self)

        day_sections = [self.day1_section, self.day2_section, self.day3_section, self.day4_section, self.day5_section]

        

        self.day1_label = PyQt5.QtWidgets.QLabel(self.day1_section)
        self.day2_label = PyQt5.QtWidgets.QLabel(self.day2_section)
        self.day3_label = PyQt5.QtWidgets.QLabel(self.day3_section)
        self.day4_label = PyQt5.QtWidgets.QLabel(self.day4_section)
        self.day5_label = PyQt5.QtWidgets.QLabel(self.day5_section)

        self.day_labels = [self.day1_label, self.day2_label, self.day3_label, self.day4_label, self.day5_label]


        self.day1_weather = PyQt5.QtWidgets.QLabel(self.day1_section)
        self.day2_weather = PyQt5.QtWidgets.QLabel(self.day2_section)
        self.day3_weather = PyQt5.QtWidgets.QLabel(self.day3_section)
        self.day4_weather = PyQt5.QtWidgets.QLabel(self.day4_section)
        self.day5_weather = PyQt5.QtWidgets.QLabel(self.day5_section)

        self.day_weathers = [self.day1_weather, self.day2_weather, self.day3_weather, self.day4_weather, self.day5_weather]

        vertical_layout1 = PyQt5.QtWidgets.QVBoxLayout()
        vertical_layout1.addWidget(self.day1_label)
        vertical_layout1.addWidget(self.day1_weather)

        vertical_layout2 = PyQt5.QtWidgets.QVBoxLayout()
        vertical_layout2.addWidget(self.day2_label)
        vertical_layout2.addWidget(self.day2_weather)

        vertical_layout3 = PyQt5.QtWidgets.QVBoxLayout()
        vertical_layout3.addWidget(self.day3_label)
        vertical_layout3.addWidget(self.day3_weather)

        vertical_layout4 = PyQt5.QtWidgets.QVBoxLayout()
        vertical_layout4.addWidget(self.day4_label)
        vertical_layout4.addWidget(self.day4_weather)

        vertical_layout5 = PyQt5.QtWidgets.QVBoxLayout()
        vertical_layout5.addWidget(self.day5_label)
        vertical_layout5.addWidget(self.day5_weather)

        self.day1_section.setLayout(vertical_layout1)
        self.day2_section.setLayout(vertical_layout2)
        self.day3_section.setLayout(vertical_layout3)
        self.day4_section.setLayout(vertical_layout4)
        self.day5_section.setLayout(vertical_layout5)

        days_layout = PyQt5.QtWidgets.QWidget(self)
        days_layout.setGeometry(0,self.geometry().height() // 2, self.geometry().width(), self.geometry().height() // 2)

        horizontal_layout = PyQt5.QtWidgets.QHBoxLayout()

        for section in day_sections:
            horizontal_layout.addWidget(section)
        

        days_layout.setLayout(horizontal_layout)

        days_layout.setStyleSheet("border: 3px solid")

        for label in self.day_labels:
            label.setStyleSheet("border: 0px")
            label.setWordWrap(True)

        for weather in self.day_weathers:
            weather.setStyleSheet("border: 0px")
            weather.setWordWrap(True)

        self.weather_button = PyQt5.QtWidgets.QPushButton("Get Weather", self)
        self.weather_button.setGeometry(self.geometry().width() - 300, 100, 300, 100)

        self.weather_button.clicked.connect(self.display_weather)

        self.current_weather = PyQt5.QtWidgets.QLabel("Weather Today:", self)
        self.current_weather.setGeometry(0,0,400,400)
        self.current_weather.setWordWrap(True)
        

        self.text_input = PyQt5.QtWidgets.QLineEdit(self)
        self.text_input.setPlaceholderText("Enter a city")
        self.text_input.setGeometry((self.geometry().width() - 300) // 2 , 100, 300, 100)
        

        self.setStyleSheet("""
                            QLabel{font-size: 40px; font-family: Arial; color: #cfcfcf}
                            WeatherApp{background-color: #005cd4;}
                            QPushButton{font-size: 40px; background-color: #3f8cf2; border-radius: 40px; color: #cfcfcf}
                            QPushButton:hover{background-color: #4e94f2;}
                            QLineEdit{font-size: 40px; background-color: #003ea1; border-radius: 20px; color: #cfcfcf}
                           """)

        




    

    def get_location(self, city):
        geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={api_key}"
        response = requests.get(geo_url)
        if response.status_code == 200:
            location_data = response.json()
            if len(location_data) > 0:
                return location_data[0]#the json is wrapped in a list for some reason
            else:
                return False
            
        else:
            return False

    def get_weather(self, city):
        location_data = self.get_location(city)
        if not location_data:
            return False
        name = location_data["name"]
        lat = location_data["lat"]
        lon = location_data["lon"]
        weather_url = f"http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&units=imperial&appid={api_key}"
        response = requests.get(weather_url)
        if response.status_code == 200:
            weather_data = response.json()
            weather_days_list = list()
            for data in weather_data["list"]:
                if not data["dt_txt"].find("15:00:00") == -1:
                    data_to_append = {"temp": data["main"]["temp"], "high": data["main"]["temp_max"], "low": data["main"]["temp_min"],"description": data["weather"][0]["description"].capitalize(), "date": data["dt_txt"][0:10]}
                    night_data = weather_data["list"][weather_data["list"].index(data) + 1]
                    data_to_append["low"] = night_data["main"]["temp_min"]
                    weather_days_list.append(data_to_append)

            
            weather_url2 = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=imperial&appid={api_key}"
            response2 = requests.get(weather_url2)
            if response2.status_code == 200:
                current_day_data = response2.json()
                weather_days_list.append({"temp": current_day_data["main"]["temp"], "feels_like": current_day_data["main"]["feels_like"], "description": current_day_data["weather"][0]["description"].capitalize()})
            else:
                weather_days_list.append({"temp": weather_data["list"]["main"]["temp"], "feels_like": weather_data["list"]["main"]["feels_like"], "description": weather_data["list"]["weather"][0]["description"].capitalize()})


            weather_days_list.append(name)

            return weather_days_list
        else:
            return False
        
            

    
    def display_error(self, message):
        pass

    def display_weather(self):
        weather_data = self.get_weather(self.text_input.text())
        if weather_data:
            

            self.current_weather.setText(f"Weather today in {weather_data[6]}:\n  {weather_data[5]["temp"]:.0f}°F\nFeels like: {weather_data[5]["feels_like"]:.0f}°F\n{weather_data[5]["description"]}")

            for i in range(0,5):
                date = weather_data[i]["date"]
                date_obj = datetime(int(date[0:4]), int(date[5:7]), int(date[8::]))
                weekday_number = date_obj.weekday()
                day_name = days_of_week[weekday_number]
                self.day_labels[i].setText(f"{day_name}\n{weather_data[i]["high"]:.0f}°F/{weather_data[i]["low"]:.0f}°F")
                self.day_weathers[i].setText(weather_data[i]["description"])
        else:
            self.current_weather.setText(f"{self.text_input.text()} is not a valid city.")
        
        



def main():
    app = PyQt5.QtWidgets.QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
