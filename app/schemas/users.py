from pydantic import BaseModel


class UserSchema(BaseModel):
    id: int
    name: str
    email: str
    department: str
    position: str
    admin: bool

class UserSchemaAdd(BaseModel):
    name: str
    email: str
    department: str
    position: str