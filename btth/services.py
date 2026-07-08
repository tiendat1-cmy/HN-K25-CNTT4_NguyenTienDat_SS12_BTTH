      
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from fastapi import HTTPException
from models import DocumentModel


def create_document_service(
    db: Session, title: str, subject: str, document_type: str, file_url: str
):
    new_document = DocumentModel(
        title=title, subject=subject, document_type=document_type, file_url=file_url
    )
    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return new_document


def get_all_document_service(db: Session):
    return db.query(DocumentModel).all()


def delete_document_service(db: Session, document_id: int):
    document = db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")
    db.delete(document)
    db.commit()
    return True
