class LoginRequestDTO:
    def __init__(self, username, password):
        self.username = username
        self.password = password

class LoginResponseDTO:
    def __init__(self, message, status_code):
        self.message = message
        self.status_code = status_code

    def to_dict(self):
        return {
            "message": self.message
        }
class LoginResponseDTO:
    def __init__(self, message, status_code):
        self.message = message
        self.status_code = status_code
        self.dto_test = "DTO Çalışıyor"   # <--- Bu satır test için

    def to_dict(self):
        return {"message": self.message, "dto_test": self.dto_test}

