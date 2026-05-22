from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import ContactCreate, ContactResponse, ContactUpdate

router = APIRouter(prefix="/contacts", tags=["contacts"])


@router.post(
    "/",
    response_model=ContactResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Створити новий контакт",
)
def create_contact(
    contact_in: ContactCreate,
    db: Session = Depends(get_db),
):
    try:
        return crud.create_contact(db, contact_in)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Контакт з такою електронною адресою вже існує",
        )


@router.get(
    "/",
    response_model=list[ContactResponse],
    summary="Отримати список контактів",
)
def list_contacts(
    skip: int = Query(0, ge=0, description="Кількість записів для пропуску"),
    limit: int = Query(100, ge=1, le=500, description="Максимум записів"),
    q: str | None = Query(
        None,
        description="Пошук за ім'ям, прізвищем або email",
    ),
    db: Session = Depends(get_db),
):
    return crud.get_contacts(db, skip=skip, limit=limit, query=q)


@router.get(
    "/birthdays/upcoming",
    response_model=list[ContactResponse],
    summary="Контакти з днями народження на найближчі 7 днів",
)
def upcoming_birthdays(db: Session = Depends(get_db)):
    return crud.get_upcoming_birthdays(db, days=7)


@router.get(
    "/{contact_id}",
    response_model=ContactResponse,
    summary="Отримати контакт за ідентифікатором",
)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = crud.get_contact(db, contact_id)
    if not contact:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Контакт не знайдено",
        )
    return contact


@router.put(
    "/{contact_id}",
    response_model=ContactResponse,
    summary="Оновити контакт",
)
def update_contact(
    contact_id: int,
    contact_in: ContactUpdate,
    db: Session = Depends(get_db),
):
    contact = crud.get_contact(db, contact_id)
    if not contact:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Контакт не знайдено",
        )
    try:
        return crud.update_contact(db, contact, contact_in)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Контакт з такою електронною адресою вже існує",
        )


@router.delete(
    "/{contact_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Видалити контакт",
)
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = crud.get_contact(db, contact_id)
    if not contact:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Контакт не знайдено",
        )
    crud.delete_contact(db, contact)
