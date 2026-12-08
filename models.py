from database import Base
from sqlalchemy import Column,Integer,String,Text,ForeignKey,DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
class Categories(Base):
    __tablename__="category"
    id=Column(Integer,primary_key=True,index=True)
    category_name=Column(String(50),nullable=False,unique=True)
    description=Column(String(800),nullable= True)
    snippets = relationship("Snippets", back_populates="category")
    
class Snippets(Base):
    __tablename__="snippets"
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String(100),nullable=False)
    code=Column(Text,nullable=False)
    language=Column(String(100),nullable=False)
    description=Column(String(1000),nullable=False)
    category_id=Column(Integer,ForeignKey("category.id"))
    category = relationship("Categories", back_populates="snippets")
    created_at = Column(DateTime, server_default=func.now())