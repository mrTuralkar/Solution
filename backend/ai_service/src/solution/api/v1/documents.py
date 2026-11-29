
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from solution.db.session import get_db
from solution.schemas.document import (
    DocumentCreate,
    DocumentResponse,
)
from solution.services import document_service


router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post(
    "",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_document(
    data: DocumentCreate,
    db: Session = Depends(get_db),
):
    return document_service.create_document(db, data)


@router.get(
    "",
    response_model=list[DocumentResponse],
)
def get_all_documents(
    db: Session = Depends(get_db),
):
    return document_service.get_all_documents(db)


@router.get(
    "/{document_id}",
    response_model=DocumentResponse,
)
def get_document_by_id(
    document_id: UUID,
    db: Session = Depends(get_db),
):
    document = document_service.get_document_by_id(
        db,
        document_id,
    )

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    return document
