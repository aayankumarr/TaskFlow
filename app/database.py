from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import get_settings

class Base(DeclarativeBase):
    pass

class DatabaseManager:

    _instance =None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._setup()
        return cls._instance
    
    def _setup(self):
        settings = get_settings()
        self._engine = create_engine(
            settings.database_url,
            connect_args ={"check_same_thread": False},
            echo =True,
        )

        self._session_factory = sessionmaker(
            bind = self._engine,
            autocommit = False,
            autoflush = False,
        )
        print("Database engine created")
            
    def create_tables(self):
        Base.metadata.create_all(bind = self._engine)
        print("All tables created")

    def get_session(self):
        session = self._session_factory()
        try:
            yield session
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()