import random
def get_temperature():
    return random.randint(-10, 40)

def describe_weather():
    tem = get_temperature()
    if tem < 0:  return "Freezing"
    elif tem < 15:  return "Cold"
    elif  tem < 25: return "Pleasant"
    else:    return "Hot"

def get_temperature():
    return 20

def describe_weather():
    if get_temperature() >= 15:
      return "Pleasant"
    return "Cold"
  