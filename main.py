from weather import get_recommendation

weather = input("Какая сегодня погода? (Солнечно, Дождливо, Облачно) ")

recommendation =  get_recommendation(weather)
print(recommendation)