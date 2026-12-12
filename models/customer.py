from .user import User
class Customer(User):
    def __init__(self,name: str,id :str,phone : int,email: str,balance: float):
        super().__init__(name,id,phone,email)
        self.wallet_balance = balance

    def display_customer_details(self):
        self.display_user_details()
    
    def get_name(self):
        return self.name
    
    def get_customer_id(self):
        return self.id
    
    def get_customer_phone_number(self):
        return self.phone
    
    def get_customer_email(self):
        return self.email
    
    def get_wallet_balance(self):
        return self.wallet_balance
    
    def set_wallet_balance(self, amount):
        if amount < 0:
            raise ValueError("Wallet balance cannot be negative")

        self.wallet_balance = amount