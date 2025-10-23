class ChatMemory():
    def __init__(self, limit=10): # Defaulting to 10 (5 users and 5 bots)
        self.history = []
        self.limit = limit

    def add_message(self, message_dict):
        self.history.append(message_dict) #message_dict is {"role": "user" or "bot", "content": "message"}
        self.slide_window()

    def get_history_list(self):
        return self.history

    def slide_window(self):
        if len(self.history) > self.limit:
            self.history = self.history[2:]