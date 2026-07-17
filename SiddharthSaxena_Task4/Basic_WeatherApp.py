import sys
import customtkinter as ctk
import requests

# Set the window theme and styling
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class WeatherApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # --- Configure Window ---
        self.title("Skyline Weather")
        self.geometry("400x550")
        self.resizable(False, False)

        # ⚠️ APNI REAL KEY YAHA DALO (https://openweathermap.org/api)
        # Agar ye default rahegi, toh app automatic "Demo Mode" me chalegi
        self.API_KEY = "YOUR_API_KEY_HERE"

        self.setup_ui()

    def setup_ui(self):
        # 1. Search Bar Frame
        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.pack(fill="x", padx=30, pady=(30, 20))

        self.city_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Enter city name...",
            height=45,
            font=("Helvetica", 14),
            corner_radius=12,
        )
        self.city_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        # Bind the Enter key to trigger search instantly
        self.city_entry.bind("<Return>", lambda event: self.get_weather())

        search_btn = ctk.CTkButton(
            search_frame,
            text="Search",
            width=80,
            height=45,
            font=("Helvetica", 14, "bold"),
            corner_radius=12,
            command=self.get_weather,
        )
        search_btn.pack(side="right")

        # 2. Main Weather Display Card
        self.card_frame = ctk.CTkFrame(self, corner_radius=24, fg_color="#1e293b")
        self.card_frame.pack(fill="both", expand=True, padx=30, pady=(0, 30))

        # City & Country Label
        self.location_label = ctk.CTkLabel(
            self.card_frame,
            text="Welcome",
            font=("Helvetica", 24, "bold"),
            text_color="#f8fafc",
        )
        self.location_label.pack(pady=(40, 5))

        # Temperature Display
        self.temp_label = ctk.CTkLabel(
            self.card_frame,
            text="--°C",
            font=("Helvetica", 64, "bold"),
            text_color="#38bdf8",
        )
        self.temp_label.pack(pady=10)

        # Weather Condition Description
        self.desc_label = ctk.CTkLabel(
            self.card_frame,
            text="Search a city to see live conditions",
            font=("Helvetica", 14, "italic"),
            text_color="#94a3b8",
        )
        self.desc_label.pack(pady=5)

        # Separator Line
        separator = ctk.CTkFrame(
            self.card_frame, height=2, fg_color="#334155", width=280
        )
        separator.pack(pady=30)

        # 3. Metrics Grid (Humidity & Wind)
        metrics_frame = ctk.CTkFrame(self.card_frame, fg_color="transparent")
        metrics_frame.pack(fill="x", padx=40)

        # Humidity Column
        hum_frame = ctk.CTkFrame(metrics_frame, fg_color="transparent")
        hum_frame.pack(side="left", expand=True)
        self.humidity_val = ctk.CTkLabel(
            hum_frame,
            text="--",
            font=("Helvetica", 18, "bold"),
            text_color="#f1f5f9",
        )
        self.humidity_val.pack()
        hum_lbl = ctk.CTkLabel(
            hum_frame, text="Humidity", font=("Helvetica", 12), text_color="#64748b"
        )
        hum_lbl.pack()

        # Wind Speed Column
        wind_frame = ctk.CTkFrame(metrics_frame, fg_color="transparent")
        wind_frame.pack(side="right", expand=True)
        self.wind_val = ctk.CTkLabel(
            wind_frame,
            text="--",
            font=("Helvetica", 18, "bold"),
            text_color="#f1f5f9",
        )
        self.wind_val.pack()
        wind_lbl = ctk.CTkLabel(
            wind_frame, text="Wind Speed", font=("Helvetica", 12), text_color="#64748b"
        )
        wind_lbl.pack()

    def get_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            return

        # --- Automatic Demo Mode Check ---
        if self.API_KEY == "YOUR_API_KEY_HERE":
            # Real key nahi hone par dummy working state data dikhayega
            self.location_label.configure(text=f"{city.title()}, IN")
            self.temp_label.configure(text="27°C")
            self.desc_label.configure(text="Demo Mode (Add Real API Key)")
            self.humidity_val.configure(text="62%")
            self.wind_val.configure(text="4.1 m/s")
            return

        # --- Live API Implementation ---
        url = f"https://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": self.API_KEY, "units": "metric"}

        try:
            response = requests.get(url, params=params, timeout=5)
            data = response.json()

            if response.status_code == 200:
                # Target items variables extracted from response body json
                city_name = data["name"]
                country = data["sys"]["country"]
                temp = round(data["main"]["temp"])
                desc = data["weather"][0]["description"].title()
                humidity = data["main"]["humidity"]
                wind_speed = data["wind"]["speed"]

                # UI Components update logic execution
                self.location_label.configure(text=f"{city_name}, {country}")
                self.temp_label.configure(text=f"{temp}°C")
                self.desc_label.configure(text=desc)
                self.humidity_val.configure(text=f"{humidity}%")
                self.wind_val.configure(text=f"{wind_speed} m/s")
            elif response.status_code == 401:
                self.location_label.configure(text="Invalid API Key")
                self.desc_label.configure(text="Check your OpenWeather key details.")
            elif response.status_code == 404:
                self.location_label.configure(text="City Not Found")
                self.temp_label.configure(text="--°C")
                self.desc_label.configure(text="Check spelling and try again.")
                self.humidity_val.configure(text="--")
                self.wind_val.configure(text="--")
            else:
                self.location_label.configure(text="API Error")
                self.desc_label.configure(text=f"Server code: {response.status_code}")

        except requests.exceptions.RequestException:
            self.location_label.configure(text="Network Error")
            self.desc_label.configure(text="Unable to connect to weather server.")


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()