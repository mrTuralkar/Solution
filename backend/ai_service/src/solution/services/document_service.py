
from uuid import UUID

from sqlalchemy.orm import Session

from solution.repositories import document_repository
from solution.schemas.document import DocumentCreate


def create_document(
    db: Session,
    data: DocumentCreate,
):
    try:
        document = document_repository.create_document(
            db,
            data,
        )

        db.commit()
        db.refresh(document)

        return document

    except Exception:
        db.rollback()
        raise


def get_all_documents(db: Session):
    return document_repository.get_all_documents(db)


def get_document_by_id(
    db: Session,
    document_id: UUID,
):
    return document_repository.get_document_by_id(
        db,
        document_id,
    )
