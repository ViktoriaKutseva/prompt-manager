from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.concurrency import asynccontextmanager
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from sqlmodel import Session, select

from src.prompt_manager.databaase.database import create_db_and_tables, engine
from src.prompt_manager.models.prompt_model import PromptCreate, PromptModel


class PromptsResponse(BaseModel):
    data: list[PromptModel]
    message: str

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(PromptModel)).first():
            session.add_all(
                [
                    PromptModel(title="tpu", content="TPU content", tags="TPU"),
                    PromptModel(title="task2", content="Task 2 content", tags="Task 2"),
                    PromptModel(title="task3", content="Task 3 content", tags="Task 3")
                ]
            )
            session.commit()
    yield

app = FastAPI(lifespan=lifespan)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

app.mount("/static", StaticFiles(directory="src/prompt_manager/static"), name="static")  # ✅ Correct
templates = Jinja2Templates(directory="src/prompt_manager/templates")  # ✅ Correct

@app.get("/")
def index(request: Request, session: SessionDep):
    # Get prompts from database instead of hardcoded options
    prompts = session.exec(select(PromptModel)).all()

    # Convert database prompts to the format expected by the template
    options = []
    for prompt in prompts:
        options.append({
            "id": f"prompt_{prompt.prompt_id}",
            "label": prompt.title,
            "value": prompt.content
        })
    return templates.TemplateResponse("index.html", {"request": request, "options": options})

@app.get("/prompts", response_model=PromptsResponse)
async def read_prompts(session: SessionDep):
    prompts = session.exec(select(PromptModel)).all()
    return {"data": prompts, "message": "Prompts retrieved successfully"}

@app.post("/prompts", response_model=PromptsResponse, status_code=201)
async def create_prompt(prompt: PromptCreate, session: SessionDep):
    db_prompt = PromptModel.model_validate(prompt)
    session.add(db_prompt)
    session.commit()
    session.refresh(db_prompt)
    return {"data": [db_prompt], "message": "Prompt created successfully"}