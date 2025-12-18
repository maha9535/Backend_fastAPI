from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import caterers, bookings,services



# app = FastAPI(title="Gokula Delights API")
app = FastAPI()

# Automatically create tables in Postgres
Base.metadata.create_all(bind=engine)

# Enable CORS so your HTML files can talk to this backend
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"], # In production, change this to your website URL
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

app.include_router(caterers.router)
app.include_router(services.router)
app.include_router(bookings.router)


@app.get("/")
def read_root():
    return {"status": "Online", "app": "Gokula Delights Backend"}