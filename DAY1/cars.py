vehicles = 200
wheels = 540

for cars in range(vehicles + 1):
    bikes = vehicles - cars

    if (4 * cars) + (2 * bikes) == wheels:
        print("Cars:", cars)
        print("Bikes:", bikes)