from datetime import date

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models import Contact
from app.schemas import ContactCreate, ContactUpdate


def get_contact(db: Session, contact_id: int) -> Contact | None:
    return db.query(Contact).filter(Contact.id == contact_id).first()


def get_contacts(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    query: str | None = None,
) -> list[Contact]:
    q = db.query(Contact)
    if query:
        pattern = f"%{query}%"
        q = q.filter(
            or_(
                Contact.first_name.ilike(pattern),
                Contact.last_name.ilike(pattern),
                Contact.email.ilike(pattern),
            )
        )
    return q.offset(skip).limit(limit).all()


def _days_until_birthday(birthday: date, today: date) -> int:
    """Days until the next occurrence of birthday (0 = today)."""
    this_year = birthday.replace(year=today.year)
    if this_year < today:
        this_year = birthday.replace(year=today.year + 1)
    return (this_year - today).days


def get_upcoming_birthdays(db: Session, days: int = 7) -> list[Contact]:
    today = date.today()
    contacts = db.query(Contact).all()
    return [
        contact
        for contact in contacts
        if 0 <= _days_until_birthday(contact.birthday, today) <= days
    ]


def create_contact(db: Session, contact_in: ContactCreate) -> Contact:
    contact = Contact(**contact_in.model_dump())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


def update_contact(
    db: Session, contact: Contact, contact_in: ContactUpdate
) -> Contact:
    update_data = contact_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(contact, field, value)
    db.commit()
    db.refresh(contact)
    return contact


def delete_contact(db: Session, contact: Contact) -> None:
    db.delete(contact)
    db.commit()
