from fastapi import FastAPI

from app.routes.upload import router as upload_router
from app.routes.search import router as search_router

from app.services.elasticsearch_service import create_index
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

app = FastAPI(
    title="Video Search Engine API",
    description="Video Transcript Search using Whisper + Elasticsearch",
    version="1.0.0"
)




@app.on_event("startup")
def startup_event():
    create_index()


@app.get("/")
def root():
    return FileResponse("app/ui/index.html")


app.include_router(
    upload_router,
    tags=["Upload"]
)

app.include_router(
    search_router,
    tags=["Search"]
)

# Serve uploaded video files so they can be accessed via browser URLs
app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)

# Enable CORS so frontend (HTML/JS) can communicate with FastAPI APIs
# from a different origin (e.g., Live Server, browser, or another domain)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)