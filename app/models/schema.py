from pydantic import BaseModel

class NavigateRequest(BaseModel):
    url:str
    browser:str
    