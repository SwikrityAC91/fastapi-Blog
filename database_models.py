from sqlalchemy import Column,String,Integer

from sqlalchemy.ext.declarative import declarative_base

Base= declarative_base()

class Blog(Base):
    __tablename__ = "Blog List"

    id = Column(Integer,primary_key=True ,index=True)
    title = Column (String)
    body = Column(String) 


class User(Base)   :
    __tablename__ = "Users"


    id = Column(Integer,primary_key=True ,index=True) 
    name= Column(String)
    email= Column(String)
    password = Column(String)
