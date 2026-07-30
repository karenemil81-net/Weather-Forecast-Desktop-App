import requests
import qtawesome as qta
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QWidget,QMainWindow, QLabel,QLineEdit,QPushButton,QFrame,QVBoxLayout,QHBoxLayout,QSizePolicy,QSpacerItem,QScrollArea)
from get_weather import WeatherAPI
from PyQt5.QtGui import QPixmap
from datetime import datetime

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.is_fahrenheit = False
        self.info = None
        self.setup_window()
        self.create_widgets()
        self.create_layout()
        self.apply_styles()
        self.toggle_button.setText("Switch to Fahrenheit")

    # --------------------------------------------------
    # Window
    # --------------------------------------------------

    def setup_window(self):
        self.setWindowTitle("Weather Forecast")
        self.resize(650, 600)

        screen = self.screen().availableGeometry()

        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2

        self.move(x, y)

    # --------------------------------------------------
    # Widgets
    # --------------------------------------------------

    def create_widgets(self):
        # ---------- Scroll Area ----------

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_widget = QWidget()

        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(30,25,30,25)
        self.main_layout.setSpacing(18)

        self.scroll_widget.setLayout(self.main_layout)
        self.scroll.setWidget(self.scroll_widget)
        self.setCentralWidget(self.scroll)

        # ---------- Title ----------

        self.title = QLabel("Basic Weather App")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setFont(QFont("Arial", 22, QFont.Bold))

        # ---------- Search ----------

        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("Enter a city...")
        self.city_input.setFixedWidth(250)
        self.city_input.setFont(QFont("Arial", 11))

        self.search_button = QPushButton("Get Weather")
        self.search_button.setFixedWidth(140)
        self.search_button.clicked.connect(self.get_weather)

        self.toggle_button =  QPushButton("Switch to Fahrenheit ")
        self.toggle_button.setFixedWidth(180)
        self.toggle_button.clicked.connect(self.switch_to_fahrenheit)

        self.location = QPushButton("Get Your Location")
        self.location.setFixedWidth(160)
        self.location.clicked.connect(self.get_location)

        self.city_input.returnPressed.connect(self.get_weather)

        # ---------- Initial Message ----------

        self.card_message = QLabel("Search for a city")
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setFont(QFont("Arial", 13))

        # ---------- Current Weather Card ----------

        self.current_card = QFrame()
        self.current_card.setObjectName("card")
        self.current_layout = QVBoxLayout()
        self.current_layout.setSpacing(8)
        self.current_card.setLayout(self.current_layout)

        # ---------- Weather Details Card ----------

        self.details_card = QFrame()
        self.details_card.setObjectName("card")
        self.details_layout = QVBoxLayout()
        self.details_layout.setAlignment(Qt.AlignCenter)
        self.details_layout.setSpacing(8)
        self.details_card.setLayout(self.details_layout)

        # ---------- Hourly Forecast ----------

        self.hourly_card = QFrame()
        self.hourly_card.setObjectName("card")
        self.hourly_layout = QVBoxLayout()
        self.hourly_layout.setSpacing(10)
        self.hourly_card.setLayout(self.hourly_layout)

        # ---------- Daily Forecast ----------

        self.daily_card = QFrame()
        self.daily_card.setObjectName("card")

        self.daily_layout = QVBoxLayout()
        self.daily_layout.setAlignment(Qt.AlignCenter)
        self.daily_layout.setSpacing(8)
        self.daily_card.setLayout(self.daily_layout)

        # ---------- Error ----------

        self.error_label = QLabel()
        self.error_label.setAlignment(Qt.AlignCenter)
        self.error_label.setStyleSheet("color:red;")
        self.error_label.setFont(QFont("Arial", 11, QFont.Bold))

        self.current_card.hide()
        self.details_card.hide()
        self.hourly_card.hide()
        self.daily_card.hide()

    # --------------------------------------------------
    # Layout
    # --------------------------------------------------

    def create_layout(self):

        self.main_layout.addWidget(self.title)
        self.main_layout.addSpacing(10)

        search_layout = QHBoxLayout()
        search_layout.addStretch()
        search_layout.addWidget(self.city_input)

        search_layout.addSpacing(8)
        search_layout.addWidget(self.search_button)
        search_layout.addStretch()
        self.main_layout.addLayout(search_layout)

        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignCenter)
        button_layout.setSpacing(20)

        button_layout.addWidget(self.toggle_button)
        button_layout.addWidget(self.location)

        self.main_layout.addLayout(button_layout)
        self.main_layout.addWidget(self.card_message)
        self.main_layout.addWidget(self.current_card)
        self.main_layout.addWidget(self.details_card)
        self.main_layout.addWidget(self.hourly_card)
        self.main_layout.addWidget(self.daily_card)
        self.main_layout.addWidget(self.error_label)

        self.main_layout.addSpacerItem(QSpacerItem(20,20,QSizePolicy.Minimum,QSizePolicy.Expanding))

    # --------------------------------------------------
    # Styles
    # --------------------------------------------------

    def apply_styles(self):

        self.setStyleSheet("""
            QLineEdit{
                background:white;
                border:2px solid #9ec5fe;
                border-radius:12px;
                padding:10px;
            }

            QPushButton{
                background:#1565C0;
                color:white;
                border:none;
                border-radius:12px;
                padding:10px;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#1565C0;
            }

            QPushButton:pressed{
                background:#0D47A1;
            }

            QFrame#card{
                background:white;
                border-radius:18px;
                padding:15px;
            }
        """)

    def clear_layout(self, layout):

        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                self.clear_layout(item.layout())

    def clear_cards(self):

        self.clear_layout(self.current_layout)
        self.clear_layout(self.details_layout)
        self.clear_layout(self.hourly_layout)
        self.clear_layout(self.daily_layout)

    def create_icon(self, icon_name):
        label = QLabel()

        pixmap = qta.icon(icon_name,color="#1565C0").pixmap(22, 22)
        label.setPixmap(pixmap)

        return label

    def create_info_row(self, icon_name, title, value):

        row = QHBoxLayout()
        row.setAlignment(Qt.AlignCenter)
        icon = self.create_icon(icon_name)
        text = QLabel(f"{title}: {value}")

        text.setAlignment(Qt.AlignCenter)

        text.setFont(QFont("Arial", 11))

        row.addStretch()
        row.addWidget(icon)
        row.addSpacing(10)
        row.addWidget(text)
        row.addStretch()

        return row

    # --------------------------------------------------
    # Weather Icon
    # --------------------------------------------------

    def show_weather_icon(self, icon_code):
        response = WeatherAPI.get_weather_icon(icon_code)
        pixmap = QPixmap()

        pixmap.loadFromData(response.content)
        icon = QLabel()
        icon.setAlignment(Qt.AlignCenter)
        icon.setPixmap(pixmap.scaled(70,70,Qt.KeepAspectRatio,Qt.SmoothTransformation))
        self.current_layout.addWidget(icon)

    # --------------------------------------------------
    # Current Weather Card
    # --------------------------------------------------

    def display_weather(self, data):
        self.current_card.show()
        self.details_card.show()
        self.hourly_card.show()
        self.daily_card.show()

        self.clear_cards()
        self.error_label.clear()
        self.info = data

        temperature = round(data["main"]["temp"])
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        description = data["weather"][0]["description"].title()
        icon_code = data["weather"][0]["icon"]
        city = data["name"]

        self.show_weather_icon(icon_code)
        city_label = QLabel(city)
        city_label.setAlignment(Qt.AlignCenter)
        city_label.setFont(QFont("Arial", 14, QFont.Bold))

        self.current_layout.addWidget(city_label)
        self.temperature_label = QLabel(f"{temperature}°C")
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.temperature_label.setFont(QFont("Arial", 28, QFont.Bold))
        self.current_layout.addWidget(self.temperature_label)

        desc = QLabel(description)
        desc.setAlignment(Qt.AlignCenter)
        desc.setFont(QFont("Arial", 12))
        self.current_layout.addWidget(desc)

        # ---------------- Details Card ----------------

        title = QLabel("Weather Details")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 13, QFont.Bold))

        self.details_layout.addWidget(title)
        self.details_layout.addLayout(self.create_info_row("fa5s.temperature-high","Temperature",f"{temperature} °C"))
        self.details_layout.addLayout(self.create_info_row("fa5s.water","Humidity",f"{humidity}%"))
        self.details_layout.addLayout(self.create_info_row("fa5s.wind","Wind",f"{wind} m/s"))
        self.details_layout.addLayout(self.create_info_row("fa5s.cloud-sun","Condition",description))

        forecast = WeatherAPI.get_forecast(city)

        if forecast.status_code == 200:
            forecast_data = forecast.json()

            self.display_hourly_forecast(forecast_data)
            self.display_daily_forecast(forecast_data)

    def display_hourly_forecast(self, forecast_data):

        title = QLabel("Next 6 Hours")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 13, QFont.Bold))

        self.hourly_layout.addWidget(title)

        row = QHBoxLayout()
        row.setSpacing(30)
        row.setAlignment(Qt.AlignCenter)


        for item in forecast_data["list"][:2]:
            column = QVBoxLayout()
            column.setAlignment(Qt.AlignCenter)
            time = QLabel(item["dt_txt"][11:16])

            time.setAlignment(Qt.AlignCenter)
            icon_code = item["weather"][0]["icon"]
            response = WeatherAPI.get_weather_icon(icon_code)

            pixmap = QPixmap()
            pixmap.loadFromData(response.content)
            icon = QLabel()
            icon.setAlignment(Qt.AlignCenter)

            icon.setPixmap(pixmap.scaled(35,35,Qt.KeepAspectRatio,Qt.SmoothTransformation))

            temp = QLabel(f'{round(item["main"]["temp"])}°')
            temp.setAlignment(Qt.AlignCenter)
            temp.setFont(QFont("Arial", 11, QFont.Bold))

            column.addWidget(time)
            column.addWidget(icon)
            column.addWidget(temp)

            row.addLayout(column)

        self.hourly_layout.addLayout(row)

    # --------------------------------------------------
    # Daily Forecast
    # --------------------------------------------------

    def display_daily_forecast(self, forecast_data):

        title = QLabel("Next 5 Days")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 13, QFont.Bold))

        self.daily_layout.addWidget(title)

        shown_dates = set()

        for item in forecast_data["list"]:
            date = item["dt_txt"].split()[0]
            time = item["dt_txt"].split()[1]

            if date in shown_dates:
                continue

            if time != "12:00:00":
                continue

            shown_dates.add(date)

            row = QHBoxLayout()
            row.setAlignment(Qt.AlignCenter)
            day = datetime.strptime(date,"%Y-%m-%d").strftime("%A")
            day_label = QLabel(day)
            day_label.setFixedWidth(90)

            icon_code = item["weather"][0]["icon"]

            response = WeatherAPI.get_weather_icon(icon_code)

            pixmap = QPixmap()
            pixmap.loadFromData(response.content)
            icon = QLabel()
            icon.setPixmap(pixmap.scaled(25,25,Qt.KeepAspectRatio,Qt.SmoothTransformation))

            temp = QLabel(f'{round(item["main"]["temp"])}°C')

            temp.setFixedWidth(50)

            desc = QLabel(item["weather"][0]["main"])

            day_label.setAlignment(Qt.AlignCenter)
            temp.setAlignment(Qt.AlignCenter)
            desc.setAlignment(Qt.AlignCenter)

            row.addStretch()

            row.addWidget(day_label)
            row.addSpacing(20)

            row.addWidget(icon)
            row.addSpacing(20)

            row.addWidget(temp)
            row.addSpacing(20)

            row.addWidget(desc)

            row.addStretch()

            self.daily_layout.addLayout(row)

            if len(shown_dates) == 5:
                break

    # --------------------------------------------------
    # Get Weather
    # --------------------------------------------------

    def get_weather(self):

        city = self.city_input.text().strip()

        if not city:
            return

        self.card_message.hide()
        self.clear_cards()
        self.error_label.clear()

        try:

            response = WeatherAPI.get_current_weather(city)

        except requests.exceptions.RequestException:
            self.error_label.setText("Unable to connect to the weather service.")

            return

        if response.status_code != 200:
            self.show_error(response.status_code)

            return

        self.display_weather(
            response.json()
        )

    # --------------------------------------------------
    # Error Handling
    # --------------------------------------------------

    def show_error(self, status_code):

        self.clear_cards()

        if status_code == 404:
            self.error_label.setText("City not found.")

        elif status_code == 401:
            self.error_label.setText("Invalid API key.")

        else:
            self.error_label.setText("Unable to retrieve weather.")

    def switch_to_fahrenheit(self):

        if self.info is None:
            self.error_label.setText("Please enter a city name first.")
            return

        temp = self.info["main"]["temp"]

        if not self.is_fahrenheit:

            temp_f = (temp * 9 / 5) + 32

            self.temperature_label.setText(f"{round(temp_f)} °F")
            self.toggle_button.setText("Switch to Celsius")
            self.is_fahrenheit = True

        else:

            self.temperature_label.setText(f"{round(temp)} °C")
            self.toggle_button.setText("Switch to Fahrenheit")
            self.is_fahrenheit = False

    # --------------------------------------------------
    # Automatic Location
    # --------------------------------------------------

    def load_current_location(self):

        city = WeatherAPI.detect_city()

        if city:
            self.city_input.setText(city)
            self.get_weather()
    def get_location(self):
        self.load_current_location()