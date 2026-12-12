
import pytest

from payments.payment import Payment


def test_process_payment(customer):
    payment = Payment()

    initial_balance = customer.get_wallet_balance()

    payment.process_payment(customer, 100)

    assert customer.get_wallet_balance() == initial_balance - 100


def test_refund_payment(customer):
    payment = Payment()

    initial_balance = customer.get_wallet_balance()

    payment.refund_payment(customer, 50)

    assert customer.get_wallet_balance() == initial_balance + 50


def test_insufficient_balance(customer):
    payment = Payment()

    with pytest.raises(ValueError):
        payment.process_payment(customer, 100000)

    assert customer.get_wallet_balance() == 2000


@pytest.mark.parametrize("amount", [0, -1, -100])
def test_invalid_payment_amount(customer, amount):
    payment = Payment()

    with pytest.raises(ValueError):
        payment.process_payment(customer, amount)

    assert customer.get_wallet_balance() == 2000


@pytest.mark.parametrize("amount", [0, -1, -100])
def test_invalid_refund_amount(customer, amount):
    payment = Payment()

    with pytest.raises(ValueError):
        payment.refund_payment(customer, amount)

    assert customer.get_wallet_balance() == 2000
