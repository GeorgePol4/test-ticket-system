from fastapi import APIRouter

router = APIRouter()

@router.get("/tickets")
async def get_tickets():
    return {"message": "List of tickets"}

@router.post("/tickets")
async def create_ticket(ticket: dict):
    return {"message": "Ticket created", "ticket": ticket}


@router.get("/tickets/{ticket_id}")
async def get_ticket(ticket_id: int):
    return {"message": f"Details of ticket {ticket_id}"}

@router.put("/tickets/{ticket_id}")
async def update_ticket(ticket_id: int, ticket: dict):
    return {"message": f"Ticket {ticket_id} updated", "ticket": ticket}

@router.delete("/tickets/{ticket_id}")
async def delete_ticket(ticket_id: int):
    return {"message": f"Ticket {ticket_id} deleted"}
