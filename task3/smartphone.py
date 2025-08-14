class Phone:
    def __init__(self):
        self.contacts = []

    def add_contact(self, name):
        self.contacts.append(name)
        print(f"Contact '{name}' added.")

    def remove_contact(self, name):
        if name in self.contacts:
            self.contacts.remove(name)
            print(f"Contact '{name}' removed.")
        else:
            print(f"Contact '{name}' not found.")

    def make_call(self, name):
        if name in self.contacts:
            print(f"Calling {name}...")
        else:
            print(f"{name} is not in contacts.")


class Camera:
    def take_pic(self):
        print("The picture was taken successfully")


class Smartphone(Phone, Camera):
    pass


my_phone = Smartphone()
my_phone.add_contact("Ibrahim")
my_phone.make_call("Ibrahim")
my_phone.remove_contact("Ibrahim")
my_phone.take_pic()
