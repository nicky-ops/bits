from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    '''
    This class sets variables from the envirnment file
    '''
    APP_NAME: str = os.getenv("TITLE")
    VERSION : str = os.getenv("API_VERSION")
    DEBUG: str = os.getenv("DEBUG")
    DESCRIPTION: str = os.getenv("DESCRIPTION")
    DOCS_URL: str = os.getenv('DOCS_URL')
    REDOC_URL: str = os.getenv("REDOC_URL")


settings = Settings()