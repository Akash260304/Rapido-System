
import pytest

from rides.ride import Ride


def make_ride(customer, distance=10):
    return Ride(customer, "Sattva", "Ayappa Society", distance)


def test_successful_ride(customer, captain):
    ride = make_ride(customer)
    initial_balance = customer.get_wallet_balance()

    captain.go_online()

    ride.assign_captain(captain)
    ride.start_ride()
    ride.complete_ride()

    assert ride.status == "COMPLETED"
    assert ride.distance == 10
    assert ride.fare == 100
    assert customer.get_wallet_balance() == initial_balance - 100
    assert captain.is_available is True


def test_cancel_before_assignment(customer):
    ride = make_ride(customer)

    ride.cancel_ride()

    assert ride.status == "CANCELLED"
    assert ride.captain is None


def test_cancel_after_assignment(customer, captain):
    ride = make_ride(customer)

    captain.go_online()
    ride.assign_captain(captain)

    ride.cancel_ride()

    assert ride.status == "CANCELLED"
    assert ride.captain is None
    assert captain.is_available is True


def test_reject_ride(customer, captain):
    ride = make_ride(customer)

    captain.go_online()
    ride.assign_captain(captain)

    ride.reject_ride()

    assert ride.status == "REQUESTED"
    assert ride.captain is None
    assert captain.is_available is True


def test_reassign_after_rejection(customer, captain):
    ride = make_ride(customer)

    captain.go_online()
    ride.assign_captain(captain)
    ride.reject_ride()

    captain.go_online()
    ride.assign_captain(captain)

    assert ride.status == "ASSIGNED"
    assert captain.is_available is False


def test_assign_unavailable_captain(customer, captain):
    ride = make_ride(customer)

    captain.go_offline()

    with pytest.raises(ValueError):
        ride.assign_captain(captain)


def test_start_without_assignment(customer):
    ride = make_ride(customer)

    with pytest.raises(ValueError):
        ride.start_ride()


def test_complete_without_starting(customer, captain):
    ride = make_ride(customer)

    captain.go_online()
    ride.assign_captain(captain)

    with pytest.raises(ValueError):
        ride.complete_ride()

    assert ride.status == "ASSIGNED"


def test_insufficient_wallet_balance(customer, captain):
    customer.set_wallet_balance(10)

    ride = make_ride(customer)

    captain.go_online()
    ride.assign_captain(captain)
    ride.start_ride()

    with pytest.raises(ValueError):
        ride.complete_ride()

    assert ride.status == "ONGOING"
    assert customer.get_wallet_balance() == 10
    assert captain.is_available is False
