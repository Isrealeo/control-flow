weather = input("whats the weather like today? (sunny, rainy, cold): ").strip().lower()
if weather == "sunny":
    print("wear a t-shirt and sunglasses!")
elif weather == "rainy":
    print("dont forget your unbrella and a raincoat")
elif weather == "cold":
    print("make sure to wear a warm coat and a scarf")
else:
    print("sorry, i dont have any advice for this weather condition")