_settings_instance = None

class Settings:
    def __init__(self):
        self.app_name ="TaskFlow"
        self.app_version = "1.0.0"
        self.debug = True
        self.database_url = "sqlite:///test.db"
        print("Settings object created")


def get_settings():
    global _settings_instance

    if _settings_instance is None:
        _settings_instance = Settings()
    
    return _settings_instance

# We are implementing a Singleton Design pattern here
# Singleton is a creational design pattern that lets you ensure that a class has only one instance, while providing a global access point to this instance.

# We need to ensure that the settings class has just a single instance, this to control access to the shared resource which is the database access across all the files in the directory.


