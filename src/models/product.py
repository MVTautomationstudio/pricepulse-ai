from dataclasses import dataclass
from datetime import datetime
@dataclass
class Product:
    name:str
    price:float
    url:str
    scraped_at:datetime
