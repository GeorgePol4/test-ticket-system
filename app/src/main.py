from fastapi import FastAPI
from .api.routers import main_router

app = FastAPI()
app.include_router(main_router)

if __name__ == "__main__":
    import uvicorn
    import os

    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host=host, port=port, log_level="info")
