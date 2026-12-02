from enum import Enum


class Weather(Enum):
    SUNNY = "Солнечно"
    CLOUDY = "Облачно"
    RAINY = "Дождливо"


def get_recommendation(weather: str):
    weather = weather.strip()

    for member in Weather:
        if member.value == weather:
            match member:
                case Weather.SUNNY:
                    return "Солнечно - возьмите очки"
                case Weather.CLOUDY:
                    return "Облачно - возьмите шапку"
                case Weather.RAINY:
                    return "Дождливо - возьмите зонтик"

    return "Неизвестная погода"
