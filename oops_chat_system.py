class Message:
    def __init__(self, sender, text):
        self.sender = sender
        self.text = text

    def __str__(self):
        return f"{self.sender.name}: {self.text}"


class User:
    def __init__(self, name):
        self.name = name

    def send_message(self, chat_room, text):
        message = Message(self, text)
        chat_room.add_message(message)


class ChatRoom:
    def __init__(self):
        self.users = []
        self.messages = []

    def enter_room(self, user):
        self.users.append(user)
        print(f"{user.name} entered the chat room.")

    def leave_room(self, user):
        if user in self.users:
            self.users.remove(user)
            print(f"{user.name} left the chat room.")

    def add_message(self, message):
        self.messages.append(message)

    def show_chat_history(self):
        print("\nChat History:")
        for message in self.messages:
            print(message)

    def show_users(self):
        print("\nCurrent Users:")
        for user in self.users:
            print(user.name)


# ---------------- Main ----------------

room = ChatRoom()

user1 = User("Raman")
user2 = User("Naman")
user3 = User("Harsh")
user4 = User("Riya")

room.enter_room(user1)
room.enter_room(user2)
room.enter_room(user3)

user1.send_message(room, "This is cool!")
user2.send_message(room, "Today is Wednesday!")
user3.send_message(room, "He thinks!")

room.leave_room(user1)
room.leave_room(user3)

room.enter_room(user4)
user4.send_message(room, "I am busy today!")

room.leave_room(user2)

room.show_chat_history()
room.show_users()
