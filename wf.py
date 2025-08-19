a = -0.2
b = 1.5
c = 24
def quadratic_weather_model(time):
    """Predict temperature using quadratic equation."""
    return a * (time ** 2) + b * time + c
print("=== WATERFALL MODE ===")
for hour in range(0, 25, 6): 
    temp = quadratic_weather_model(hour)
    print(f"Time: {hour} hrs -> Predicted Temp: {temp:.2f}°C")
