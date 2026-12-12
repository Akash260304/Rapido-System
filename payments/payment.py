
class Payment:

    def process_payment(self, customer, fare):

        if fare <= 0:
            raise ValueError("Fare must be greater than zero")

        if customer.get_wallet_balance() < fare:
            raise ValueError("Insufficient wallet balance")

        new_balance = customer.get_wallet_balance() - fare
        customer.set_wallet_balance(new_balance)

        print(f"Payment successful: ₹{fare}")
        print(f"Remaining balance: ₹{new_balance}")

    def refund_payment(self, customer, amount):

        if amount <= 0:
            raise ValueError("Refund amount must be greater than zero")

        new_balance = customer.get_wallet_balance() + amount
        customer.set_wallet_balance(new_balance)

        print(f"Refund successful: ₹{amount}")
        print(f"Updated balance: ₹{new_balance}")
