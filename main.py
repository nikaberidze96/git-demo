class user:
    def __init__(self, first_name, last_surname, username, email, location):
        self.first_name = first_name
        self.last_surname = last_surname
        self.username = username
        self.email = email
        self.location = location

    def describe_user(self):
        print(f"\n{self.first_name} {self.last_surname}")
        print(f"username: {self.username}")
        print(f"email = {self.email}")
        print(f"location = {self.location}")

    def greet_user(self):
        print(f"Welcome back, {self.username}!")

eric = user("Eric", "Mattiew", "klichka", "erik@gmail.com", "Alaska")
eric.describe_user()
eric.greet_user()

jondi = user("jondi", "bagaturia", "jondmeni", "jondi@gmail.com", "noqalaqevi")
jondi.describe_user()
jondi.greet_user()
