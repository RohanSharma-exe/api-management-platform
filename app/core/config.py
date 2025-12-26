from pydantic import BaseModel

class Settings(BaseModel):
    app_name: str = "API Management Platform"
    environment: str = "development"
    api_prefix: str = "/api"

settings = Settings()
