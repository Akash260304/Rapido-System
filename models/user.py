class User:
    def __init__(self,name,id,phone,email):
        self.name = name
        self.id = id
        self.phone = phone
        self.email = email

    def display_user_details(self):
        print(f"User Name: {self.name}")
        print(f"User ID: {self.id}")
        print(f"Phone Number: {self.phone}")
        print(f"Email: {self.email}")
