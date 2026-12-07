from pydantic import BaseModel


class TicketSchema(BaseModel):
    id: int
    title: str
    description: str
    status: str
    priority: str
    created_at: str
    updated_at: str

class TicketSchemaCreate(BaseModel):
    title: str
    description: str
    status: str
    priority: str

class TicketSchemaUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    priority: str | None = None

class TicketSchemaDelete(BaseModel):
    id: int 
