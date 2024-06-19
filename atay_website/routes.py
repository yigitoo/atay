from fastapi import APIRouter
from fastapi.responses import JSONResponse, HTMLResponse

from sqlalchemy.orm.exc import UnmappedInstanceError

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from atay_website.database import SessionLocal, Base, engine
import atay_website.models as models
from atay_website.utils import get_db

models.Base.metadata.create_all(bind=engine)
router = APIRouter()

@router.get('/index')
@router.get('/', response_model=HTMLResponse)
async def index()
