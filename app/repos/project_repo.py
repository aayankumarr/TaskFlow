from sqlalchemy.orm import Session
from app.models.orm_models import Project
from app.schemas.project import ProjectCreate


class ProjectRepository:

    def __init__(self, db:Session):
        self.db = db

    def create_project(self, data: ProjectCreate):
        project = Project(
            name = data.name,
            description = data.description,
            owner_id = data.owner_id,
        )

        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)

        return project
    
    def get_all_projects(self):
        return self.db.query(Project).all()
    
    def get_by_id(self, project_id :id) -> Project | None:
        self.db.query(Project).filter(Project.id == project_id).first()

    def get_by_owner(self, owner_id : int):
        return self.db.query(Project).filter(Project.owner_id == owner_id).all() 


