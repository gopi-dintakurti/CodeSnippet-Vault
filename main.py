from fastapi import FastAPI,Depends,Body,HTTPException
from sqlalchemy.orm  import Session
from database import Base,engine
from models import Categories,Snippets
from dependencies import get_connection

app=FastAPI()
Base.metadata.create_all(bind=engine)
@app.get("/")
def home():
    return "HOME PAGE"

@app.post("/categories")
def create_a_category(data:dict=Body(),db:Session=Depends(get_connection)):
    new_data=Categories(
        category_name=data["category_name"],
        description=data["description"]
    )
    
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return{
        "msg":"Created Categories Successfully!!",
        "data":new_data
        
    }
    
@app.get("/categories")
def all_categories(db:Session=Depends(get_connection)):
    categories = db.query(Categories).all()
    
    return{
        "msg": "Categories fetched successfully",
        "data":categories
    }
    
@app.get("/categories/{cat_id}")
def single_categories(cat_id:int,db:Session=Depends(get_connection)):
    category=db.query(Categories).filter(
        Categories.id==cat_id
    ).first()
    
    if not category:
        raise HTTPException (status_code=404,detail="No Categories Are Available")
    
    snippets = db.query(Snippets).filter(
        Snippets.category_id==cat_id
    ).all()
    return{
        "msg": "Category details fetched successfully",
        "data":category,
        "related_snippets":snippets,
    }

@app.delete("/categories/{cat_id}")
def delete_categories(cat_id:int,db:Session=Depends(get_connection)):
    category=db.query(Categories).filter(
        Categories.id==cat_id
    ).first()
    
    if not category:
        raise HTTPException (status_code=404,detail="No Categories Are Available")
    
    snippets = db.query(Snippets).filter(
        Snippets.category_id==cat_id
    ).all()
    for snippet in snippets:
        db.delete(snippet)
    
    # if category.snippets:
    #     raise HTTPException(
    #         status_code=400,
    #         detail="Cannot delete category because snippets are available"
    #     )
    
    db.delete(category)
    db.commit()

    
    return{
        "msg":"Category deleted successfully",
        "data":category
    }
    
@app.put("/categories/{cat_id}")
def category_update(cat_id:int,data:dict=Body(),db:Session=Depends(get_connection)):
    category = db.query(Categories).filter(
        Categories.id==cat_id
    ).first()
    
    if not category:
        raise HTTPException (status_code=404,detail="No Categories Are Available")
    category.category_name=data["category_name"]
    category.description=data["description"]
    
    db.commit()
    db.refresh(category)
    
    return {
        "msg": "Category updated successfully",
        "data": category
    }
    
@app.patch("/categories/{cat_id}")
def category_partially_update(cat_id:int,data:dict=Body(),db:Session=Depends(get_connection)):
    category = db.query(Categories).filter(
        Categories.id==cat_id
    ).first()
    
    if not category:
        raise HTTPException (status_code=404,detail="No Categories Are Available")
    if "category_name" in data:
        category.category_name=data["category_name"]
    if "description" in data:
        category.description=data["description"]
    
    db.commit()
    db.refresh(category)
    
    return{
        "msg":"Category updated Succesfully !!",
        "data":category
    }
    
@app.post("/snippets")
def create_snippets(data:dict=Body(),db:Session=Depends(get_connection)):
    category = db.query(Categories).filter(
        Categories.category_name == data["category_name"]
    ).first()
    
    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )
    
    new_snippet=Snippets(
        title=data["title"],
        code =data["code"],
        language=data["language"],
        description=data["description"],
        category_id = category.id
    )

    db.add(new_snippet)
    db.commit()
    db.refresh(new_snippet)
    return{
        "msg":"Snippet Added Succesfully !!",
        "data":new_snippet
    }
    
@app.get("/snippets")
def all_snippets(db:Session=Depends(get_connection)):
    all_snippets = db.query(Snippets).all()
    return {
        "msg":"All Snippets",
        "data":all_snippets
    }

@app.get("/snippets/search")
def get_snippet_by_title(title:str,db:Session=Depends(get_connection)):
    snippets=db.query(Snippets).filter(
        Snippets.title.ilike(f"%{title}%")
    ).all()
    
    if not snippets:
        raise HTTPException(status_code=404,detail="There No Snippets on These Title")
    
    return{
        "msg":"Related Snippets",
        "data":snippets
    }
    
@app.get("/snippets/language")
def get_snippet_by_language(language:str,db:Session=Depends(get_connection)):
    snippets=db.query(Snippets).filter(
        Snippets.language==language
    ).all()
    
    if not snippets:
        raise HTTPException(status_code=404,detail="No snippets found for this language")
    
    return{
        "msg":"Related Snippets",
        "data":snippets
    }
    
    
@app.get("/snippets/category")
def get_snippet_by_category(category_name:str,db:Session=Depends(get_connection)):
    category=db.query(Categories).filter(
        Categories.category_name==category_name
    ).first()
    
    if not category:
        raise HTTPException (status_code=404,detail="No Categories Are Available")
    
    snippets = db.query(Snippets).filter(
        Snippets.category_id==category.id
    ).all()

    return{
        "msg":"Related Snippets",
        "data":snippets
    }
    
@app.get("/snippets/{snpt_id}")
def single_snippets(snpt_id:int,db:Session=Depends(get_connection)):
    snippet = db.query(Snippets).filter(
        Snippets.id==snpt_id
    ).first()
    if not snippet:
        raise HTTPException(
            status_code=404,
            detail="No Snippet Found"
        )
    return {
        "msg":"Single Snippets",
        "data":snippet
    }

@app.delete("/snippets/{snpt_id}")
def delete_snippets(snpt_id:int,db:Session=Depends(get_connection)):
    snippet = db.query(Snippets).filter(
        Snippets.id==snpt_id
    ).first()
    if not snippet:
        raise HTTPException(
            status_code=404,
            detail="No Snippet Found"
        )
        
    db.delete(snippet)
    db.commit()
    
    return {
        "msg":" Snippet Deleted Succesfully !!!",
        "data":snippet
    }

@app.put("/snippets/{snpt_id}")
def update_snippet(snpt_id:int,data:dict=Body() , db:Session=Depends(get_connection)):
    snippet = db.query(Snippets).filter(
        Snippets.id == snpt_id
    ).first()
    if not snippet:
            raise HTTPException(
                status_code=404,
                detail="No Snippet Found"
            )
    
    snippet.title=data["title"]
    snippet.code=data["code"]
    snippet.language=data["language"]
    snippet.description=data["description"]  

    if "category_name" in data:
        category = db.query(Categories).filter(
            Categories.category_name == data["category_name"]
        ).first()

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

        snippet.category_id = category.id

    db.commit()
    db.refresh(snippet)

    return {
        "msg": "Snippet Updated Successfully",
        "data": snippet
    }

    
@app.patch("/snippets/{snpt_id}")
def update_partially_snippet(snpt_id:int,data:dict=Body() , db:Session=Depends(get_connection)):
    snippet = db.query(Snippets).filter(
        Snippets.id == snpt_id
    ).first()
    if not snippet:
            raise HTTPException(
                status_code=404,
                detail="No Snippet Found"
            )
    if "title"in data:
        snippet.title=data["title"]
    if "code" in data:
        snippet.code=data["code"]
    if "language" in data:
        snippet.language=data["language"]
    if "description" in data:
        snippet.description=data["description"]  

    if "category_name" in data:
        category = db.query(Categories).filter(
            Categories.category_name == data["category_name"]
        ).first()

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

        snippet.category_id = category.id

    db.commit()
    db.refresh(snippet)

    return {
        "msg": "Snippet Updated Successfully",
        "data": snippet
    }
    

    

