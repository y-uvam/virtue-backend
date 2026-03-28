# utils/constant.py
from enum import Enum

class ResponseCode(Enum):
    SUCCESS = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    INTERNAL_ERROR = 500
    
    def __int__(self):
        return self.value

class ResponseMessage(Enum):
    successMsg = "Success"
    invalidCredentials = "Invalid email or password"
    regSuccess = "User registered successfully"
    loginSuccess = "User logged in successfully"
    usernameTaken = "Username already registered"
    emailTaken = "Email already registered"
    passwordChanged = "Password changed successfully"
    oldPasswordNot = "old Password is not correct"
    serverError = "Internal Server Error"
    
    def __int__(self):
        return self.value



