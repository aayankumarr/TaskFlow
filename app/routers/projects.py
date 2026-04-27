from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.project import ProjectCreate, ProjectResponse
from app.repos.project_repo import ProjectRepository
from app.database import DatabaseManager

router = APIRouter(
    prefix="/projects",
    tags=["Projects"],
)

def get_db():
    yield from DatabaseManager().get_session()

def get_project_repo(db : Session = Depends(get_db)):
    return ProjectRepository(db)


@router.post("/", response_model = ProjectResponse, status_code = 201)
def create_project(
    data: ProjectCreate,
    repo: ProjectRepository = Depends(get_project_repo),
):
    return repo.get_all_projects()


@router.get("/", response_model =list[ProjectResponse])
def get_all_projects(
    repo : ProjectRepository = Depends(get_project_repo)
):
    return repo.get_all_projects()

@router.get("/{project_id}",response_model = ProjectResponse)
def get_project_id(
    project_id: int,
    repo: ProjectRepository = Depends(get_project_repo),
):
    project = repo.get_by_id(project_id)
    if project is None:
        raise HTTPException(status_code =404, detail= "Project not found")
    
    return project

@router.get("/owner/{owner_id}", response_model = list[ProjectResponse])
def get_projects_by_owner(
    owner_id:int,
    repo: ProjectRepository = Depends(get_project_repo)
):
    return repo.get_by_owner(owner_id)



    