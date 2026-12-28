from weather import describe_weather

def test_describe_weather():
    result = describe_weather()
    assert result in ["Freezing", "Cold", "Pleasant", "Hot"]
    