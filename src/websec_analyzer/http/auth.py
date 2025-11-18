class Authenticator:
    def __init__(self):
        self.credentials = {}

    def add_credentials(self, username, password):
        self.credentials[username] = password

    def authenticate(self, username, password):
        if username in self.credentials:
            return self.credentials[username] == password
        return False

    def clear_credentials(self):
        self.credentials.clear()