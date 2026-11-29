
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from solution.models.document import Document
from solution.schemas.document import DocumentCreate


def create_document(
    db: Session,
    data: DocumentCreate,
) -> Document:

    document = Document(
        title=data.title,
        description=data.description,
        status="draft",
    )

    db.add(document)
    db.flush()

    return document


def get_all_documents(
    db: Session,
) -> list[Document]:

    statement = select(Document)

    return list(db.scalars(statement).all())


def get_document_by_id(
    db: Session,
    document_id: UUID,
) -> Document | None:

    return db.get(Document, document_id)
