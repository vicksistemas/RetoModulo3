from pydantic import BaseModel, validator

class UserSchema(BaseModel):
    username: str
    password: str

    @validator('username')
    def username_valid(cls, v):
        if not v or len(v) < 4:
            raise ValueError('El usuario debe tener al menos 4 caracteres')
        return v
    @validator('password')
    def password_valid(cls, v):
        if not v or len(v) < 8:
            raise ValueError('La contraseña debe tener al menos 8 caracteres')
        return v
