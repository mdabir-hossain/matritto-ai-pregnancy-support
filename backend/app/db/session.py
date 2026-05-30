from collections.abc import Generator

from sqlmodel import Session, create_engine

from app.core.config import get_settings


def _connect_args(database_url: str) -> dict[str, bool]:
    if database_url.startswith("sqlite"):
        return {"check_same_thread": False}
    return {}


engine = create_engine(
    get_settings().database_url,
    connect_args=_connect_args(get_settings().database_url),
)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
