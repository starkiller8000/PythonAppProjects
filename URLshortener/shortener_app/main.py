import secrets

import validators
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .database import SessionLocal, engine
from starlette.datastructures import URL
from .config import get_settings

app = FastAPI()
models.Base.metadata.create_all(bind=engine)
# binds the database engine with models.Base.metadata.create_all().
# If the database defined in engine doesn’t exist yet,
# then it’ll be created with all modeled tables 
# once app is run the first time.

def get_db(): #create and yield new database sessions with each request
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close() #close the session anyway

def raise_bad_request(message):
    raise HTTPException(status_code=400, detail=message)

def raise_not_found(request):
    message = f"URL '{request.url}' doesn't exist"
    raise HTTPException(status_code=404, detail=message)

# Makes sure that the create_url() function below responds 
# to any POST requests at the /url path
@app.post("/url", response_model=schemas.URLInfo) 
def create_url(url: schemas.URLBase, db: Session = Depends(get_db)):
    # establish a database session for the request 
    # and close the session when the request is finished
    if not validators.url(url.target_url):
        raise_bad_request(message="Your provided URL is not valid")
    
    db_url = crud.create_db_url(db=db, url=url)
    db_url.url = db_url.key
    db_url.admin_url = db_url.secret_key
    return get_admin_info(db_url)
# pydantic: makes sure the URL is a string
# validators package: check if url.target_url is a valid URL


# @app.get() decorator:
# allow GET requests for the URL provided as an argument. 
#  "/{url_key}" argument: the forward_to_target_url() function will be called 
# any time a client requests a URL that matches the host and key pattern
@app.get("/{url_key}")
def forward_to_target_url(
    url_key: str,
    request: Request,
    db: Session = Depends(get_db)
):
    if db_url := crud.get_db_url_by_key(db=db, url_key=url_key): #assignment expression (:=)
        crud.update_db_clicks(db=db, db_url=db_url)
        return RedirectResponse(db_url.target_url)
    else:
        raise_not_found(request)
    # look for an active URL entry with the provided url_key in database.
    # If a database entry is found, return the RedirectResponse with 
    # target_url. 
    # If no matching database entry is found, raise the HTTPException.


def get_admin_info(db_url: models.URL) -> schemas.URLInfo:
    base_url = URL(get_settings().base_url)
    admin_endpoint = app.url_path_for(
        "administration info", secret_key=db_url.secret_key
    )
    db_url.url = str(base_url.replace(path=db_url.key))
    db_url.admin_url = str(base_url.replace(path=admin_endpoint))
    return db_url

@app.get(
    "/admin/{secret_key}",
    name="administration info", # making it easier to refer to it later
    response_model=schemas.URLInfo,
)
def get_url_info(
    secret_key: str, request: Request, db: Session = Depends(get_db)
): 
    if db_url := crud.get_db_url_by_secret_key(db, secret_key=secret_key):
        db_url.url = db_url.key
        db_url.admin_url = db_url.secret_key
        return get_admin_info(db_url)
    else:
        raise_not_found(request)

@app.delete("/admin/{secret_key}")
def delete_url(
    secret_key: str, request: Request, db: Session = Depends(get_db)
):
    if db_url := crud.deactivate_db_url_by_secret_key(db, secret_key=secret_key):
        message = f"Successfully deleted shortened URL for '{db_url.target_url}'"
        return {"detail": message}
    else:
        raise_not_found(request)