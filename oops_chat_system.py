class ChatRoom:
    messages = []
    users = []
    
    class User:
        def __init__(self, user):
            self.user = user
            ChatRoom.users.append(self.user)

        def send_message(self, new_message):
            ChatRoom.messages.append(new_message)
            
        def enter_room(self):
            print(f"User {self.user} enters the Chat Room")
            # print(f"User enters the Chat Room")

        def leave_room(self):
            print(f"User {self.user} leaves the Chat Room")
            # print(f"User leaves the Chat Room")
    
    class Message:
        def view_chat_history(self):
            for msg in ChatRoom.messages:
                print(msg)

    @classmethod
    def show_all_users(cls):
        for user in cls.users:
            print(user)

    
user1 = ChatRoom.User("Raman")
# user1.enter_room()
user1.send_message("This is cool!")

user2 = ChatRoom.User("Naman")
# user2.enter_room()
user2.send_message("Today is Wednesday!")

user3 = ChatRoom.User("Harsh")
# user3.enter_room()
user3.send_message("He thinks!")

user1.leave_room()
user3.leave_room()

user4 = ChatRoom.User("Riya")
# user4.enter_room()
user4.send_message("I am busy today!")

user2.leave_room()

msgs = ChatRoom.Message()
print("Messages:")
msgs.view_chat_history()

room = ChatRoom()
print("List of all users:")
room.show_all_users()
