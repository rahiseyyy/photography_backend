from pydantic import BaseModel

class MessageCreate(BaseModel):
    name: str
    email: str
    message: str
