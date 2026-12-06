from pydantic import BaseModel


class TicketSchema(BaseModel):
    id: int
    title: str
    description: str
    status: str
    priority: str
    created_at: str
    updated_at: str

class TicketSchemaAdd(BaseModel):
    title: str
    description: str
    status: str
    priority: str