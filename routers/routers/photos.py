# routers/photos.py
import os
import shutil
from typing import List

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from fastapi.security import HTTPBearer
from sqlmodel import Session, select

from database import get_db
from security import get_current_user
from sql_models import Photo, User

router = APIRouter(tags=["Photos"])
MEDIA_DIR = "media"

# Configure Bearer token for OpenAPI documentation
bearer_scheme = HTTPBearer()

@router.post(
    "/upload",
    response_model=Photo,
    status_code=status.HTTP_201_CREATED,
    summary="Upload a new photo",
    responses={401: {"description": "Unauthorized"}},
    dependencies=[Depends(bearer_scheme)],
)
def upload_photo(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    file_path = os.path.join(MEDIA_DIR, f"{current_user.id}_{file.filename}")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    if current_user.id is None:
        raise HTTPException(status_code=400, detail="User ID is missing.")

    db_photo = Photo(filename=file_path, owner_id=current_user.id)
    db.add(db_photo)
    db.commit()
    db.refresh(db_photo)
    return db_photo

@router.get(
    "/my-photos",
    response_model=List[Photo],
    summary="Get all photos for the current user",
    responses={401: {"description": "Unauthorized"}},
    dependencies=[Depends(bearer_scheme)],
)
def get_my_photos(
    current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    photos = db.exec(select(Photo).where(Photo.owner_id == current_user.id)).all()
    return photos

@router.get(
    "/{photo_id}",
    response_class=FileResponse,
    summary="Get a single photo file",
    responses={
        401: {"description": "Unauthorized"},
        404: {"description": "Photo not found"},
    },
    dependencies=[Depends(bearer_scheme)],
)
def get_photo_file(
    photo_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    photo = db.exec(
        select(Photo).where(Photo.id == photo_id, Photo.owner_id == current_user.id)
    ).first()
    if not photo:
        raise HTTPException(
            status_code=404, detail="Photo not found or you don't have permission"
        )

    return FileResponse(photo.filename)

@router.delete(
    "/{photo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a photo",
    responses={
        401: {"description": "Unauthorized"},
        404: {"description": "Photo not found"},
    },
    dependencies=[Depends(bearer_scheme)],
)
def delete_photo(
    photo_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    photo = db.exec(
        select(Photo).where(Photo.id == photo_id, Photo.owner_id == current_user.id)
    ).first()
    if not photo:
        raise HTTPException(
            status_code=404, detail="Photo not found or you don't have permission"
        )

    if os.path.exists(photo.filename):
        os.remove(photo.filename)

    db.delete(photo)
    db.commit()
    return {"message": "Photo deleted successfully"}
