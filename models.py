from pydantic import BaseModel

class MenuItems(BaseModel):
    id: int 
    name: str 
    category: str
    price: int
    availability: bool

class MenuResponse(BaseModel):
    status : str
    count : int
    items: list[MenuItems]