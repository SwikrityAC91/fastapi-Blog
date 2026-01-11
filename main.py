from fastapi import FastAPI,Depends,status
from models import Blog,User
from config import session,engine
import database_models
from sqlalchemy.orm import Session
import models
from typing import List



app=FastAPI()

database_models.Base.metadata.create_all(bind=engine)







# @app.get("/blog")
# def index(limit,published:bool):
#     if published:
#      return {'data':f'{limit} published blogs from db'}
#     else:
#        return {'data':f'{limit} blogs from db'}


# @app.get("/blog/unpublished")
# def unpublished():
#    return{"data":'unpublished blogs'}

# @app.get("/blog/{id}")
# def show(id:int):
#     # fetching blog with the id = id
#     return{'data':id}


# @app.get("/blog/{id}/comments")
# def comments(id):
#     #fetching comments from blog with id =id 
#     return {'data':{'comments':''}}


def get_db():
   db = session()
   try:
    yield db
   finally:
     db.close() 




@app.post('/blog',status_code=status.HTTP_201_CREATED)
def create_blog(blog:Blog,db:Session=Depends(get_db)):
   new_blog = database_models.Blog(title=blog.title,body=blog.body)
   db.add(new_blog)
   db.commit()
   db.refresh(new_blog)
   return new_blog

@app.delete('/blog/{id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(id:int,db:Session=Depends(get_db)):
   db.query(database_models.Blog).filter(database_models.Blog.id == id).delete(synchronize_session=False)
   db.commit()
   return "Deleted sucessfully "

@app.put('/blog/{id}',status_code=status.HTTP_202_ACCEPTED)
def update(id:int ,blog:Blog,db:Session=Depends(get_db)):
  db.query(database_models.Blog).filter(database_models.Blog.id == id).update({'title':'updated title'})
  db.commit()
  return "updated sucessfully"


@app.get('/blog',response_model= List[models.ShowBlog])
def get_all_blog(db:Session=Depends(get_db)):
  blogs= db.query(database_models.Blog).all()
  return blogs

@app.get('/blog/{id}',status_code=status.HTTP_200_OK,response_model=models.ShowBlog)
def get_blog_byid(id:int ,db:Session=Depends(get_db)):
  blog= db.query(database_models.Blog).filter(database_models.Blog.id == id).first()
  return blog


@app.post('/user')
def create_user(user:User,db:Session=Depends(get_db)):
     new_user = database_models.User(name=user.name,email=user.email,password=user.password)
     db.add(new_user)
     db.commit()
     db.refresh(new_user)
     return new_user

 
  
  