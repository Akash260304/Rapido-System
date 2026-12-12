
def test_bike_pricing(bike):
    assert bike.vehicle_type.lower() == "bike"
    assert bike.base_fare == 20
    assert bike.per_km_rate == 8
    assert bike.requires_helmet is True


def test_auto_pricing(auto):
    assert auto.vehicle_type.lower() == "auto"
    assert auto.base_fare == 30
    assert auto.per_km_rate == 12
    assert auto.requires_helmet is False


def test_car_pricing(car):
    assert car.vehicle_type.lower() == "car"
    assert car.base_fare == 50
    assert car.per_km_rate == 18
    assert car.requires_helmet is False


def test_captain_vehicle_assignment(captain, bike):
    assert captain.vehicle is bike
