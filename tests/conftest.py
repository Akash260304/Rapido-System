
import pytest

from models import Captain, Customer
from vehicles.bike import Bike
from vehicles.auto import Auto
from vehicles.car import Car


@pytest.fixture
def customer():
    return Customer(
        "Aham",
        "FO112S",
        859676568,
        "aham@gmail.com",
        2000
    )


@pytest.fixture
def bike():
    return Bike("TS09AB1234", "Honda", "Activa", 110)


@pytest.fixture
def auto():
    return Auto("TS09AB5678", "Bajaj", "RE", "CNG")


@pytest.fixture
def car():
    return Car("TS09AB9012", "Toyota", "Innova", "Diesel")


@pytest.fixture
def captain(bike):
    captain = Captain(
        "Akash",
        "123A",
        555555,
        "akash@gmail.com"
    )

    captain.has_helmet = True
    captain.assign_vehicle(bike)

    return captain
