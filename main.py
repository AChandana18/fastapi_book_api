from fastapi import FastAPI
from routes.book_routes import router as book_router
app= FastAPI(title="Book Managrment API")
app.include_router(book_router)