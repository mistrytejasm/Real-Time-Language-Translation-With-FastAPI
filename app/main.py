from fastapi import FastAPI, Request, BackgroundTasks, HTTPException, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import os

# Change ALL imports to absolute imports (remove the dots)
from app import schemas
from app.storage import InMemoryStorage, get_storage
from app.utils import perform_translation

# Initialize FastAPI application
app = FastAPI(title="Translation Service", version="1.0.0")
templates = Jinja2Templates(directory="app/templates")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Serves the main HTML page"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/translate", response_model=schemas.TaskResponse)
async def create_translation(
    request: schemas.TranslationRequest,
    background_tasks: BackgroundTasks,
    storage: InMemoryStorage = Depends(get_storage)
):
    """
    Creates a new translation task.
    Now uses in-memory storage instead of database.
    """
    
    # Validate input
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    if not request.languages:
        raise HTTPException(status_code=400, detail="At least one language is required")
    
    # Create translation task in memory (replaces database creation)
    task = storage.create_task(
        text=request.text, 
        languages=request.languages
    )
    
    # Start background translation process
    background_tasks.add_task(
        perform_translation,
        task.id,
        request.text,
        request.languages
    )
    
    return schemas.TaskResponse(task_id=task.id)

@app.get("/translate/{task_id}", response_model=schemas.TranslationStatus)
async def get_translation_status(
    task_id: int, 
    storage: InMemoryStorage = Depends(get_storage)
):
    """
    Checks the status of a translation task.
    Now uses in-memory storage instead of database.
    """
    task = storage.get_task(task_id)
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return schemas.TranslationStatus(
        task_id=task.id,
        status=task.status,
        translations=task.translations if task.status == "completed" else None
    )

@app.get("/health")
async def health_check():
    """Simple health check endpoint"""
    return {"status": "healthy"}

# Optional: Debug endpoint to see all tasks
@app.get("/debug/tasks")
async def get_all_tasks(storage: InMemoryStorage = Depends(get_storage)):
    """Debug endpoint to see all tasks in memory"""
    tasks = storage.get_all_tasks()
    return {
        "total_tasks": len(tasks),
        "tasks": [
            {
                "id": task.id,
                "text": task.text[:50] + "..." if len(task.text) > 50 else task.text,
                "languages": task.languages,
                "status": task.status,
                "created_at": task.created_at.isoformat()
            }
            for task in tasks
        ]
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, reload=False)