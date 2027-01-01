from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.db.session import Database


def get_session(request: Request) -> Iterator[Session]:
    database: Database | None = request.app.state.database

    if database is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database is not configured",
        )

    with database.session_factory() as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
