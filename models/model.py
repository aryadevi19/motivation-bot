from sqlalchemy import Column,String,Integer
from models.base import Base
class Quotes(Base):
    __tablename__="quote"
    id=Column(Integer,primary_key=True)
    quote=Column(String(255))
    