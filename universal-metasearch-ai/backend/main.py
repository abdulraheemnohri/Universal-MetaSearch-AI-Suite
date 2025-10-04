import os
import sys

# Add the 'deps' and backend root directory to the Python path
# This allows the app to find the installed packages and local modules
backend_dir = os.path.dirname(os.path.abspath(__file__))
deps_dir = os.path.join(backend_dir, "deps")

if deps_dir not in sys.path:
    sys.path.insert(0, deps_dir)
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import engines as engines_router
from routes import search as search_router
from routes import ai as ai_router
from routes import scheduler as scheduler_router
from routes import workflow as workflow_router
from core.scheduler import start_scheduler, shutdown_scheduler

app = FastAPI(title="Universal MetaSearch AI Suite")

# Add scheduler startup and shutdown events
@app.on_event("startup")
def startup_event():
    start_scheduler()

@app.on_event("shutdown")
def shutdown_event():
    shutdown_scheduler()


# CORS middleware to allow frontend communication
origins = [
    "http://localhost:5173",  # Default Vite dev server port
    "http://localhost:3000",  # Default create-react-app port
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(engines_router.router, prefix="/api", tags=["Engine Management"])
app.include_router(search_router.router, prefix="/api", tags=["Search"])
app.include_router(ai_router.router, prefix="/api", tags=["AI"])
app.include_router(scheduler_router.router, prefix="/api", tags=["Scheduler"])
app.include_router(workflow_router.router, prefix="/api", tags=["Workflow"])


@app.get("/")
def read_root():
    return {"message": "Welcome to the Universal MetaSearch AI Suite API"}