from pydantic import BaseModel, 

class CustomerOut(BaseModel):
    name: str
    city: str

    class Config:
        from_attributes = True

        