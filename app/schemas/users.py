from pydantic import BaseModel


class UserSchema(BaseModel):
    id: int
    name: str
    email: str
    department: str
    position: str
    admin: bool

class UserSchemaCreate(BaseModel):
    name: str
    email: str
    department: str
    position: str

class UserSchemaUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    department: str | None = None
    position: str | None = None 

class UserSchemaDelete(BaseModel):
    id: int 

