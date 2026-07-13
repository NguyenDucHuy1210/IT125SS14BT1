from sqlalchemy import Column, Integer, String, Float
from my_fastapi_project.app.database import Base

class tablestudent(Base):
    __tablename__ = "products"
    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50), nullable=False)
    price = Column(Float,nullable=False)

