from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import (
    Column,
    Integer,
    Text,
    DateTime,
    VARCHAR,
    UUID,
    func,
    create_engine,
)
from sqlalchemy.orm import sessionmaker, Mapped, mapped_column
from datetime import datetime

engine = create_engine("sqlite:/// MJ.db", echo=True)
Session = sessionmaker(bind=engine)


def get_db():
    session = Session()
    try:
        yield session
    finally:
        session.close()


Base = declarative_base()


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id = Column(Integer(), nullable=False, primary_key=True)
    public_id = Column(UUID(), nullable=False)
    username = Column(Text())
    email = Column(VARCHAR(), nullable=False)
    password_hash = Column(VARCHAR(), nullable=False)


class Conversation(Base, TimestampMixin):
    _tablename_ = "conversations"

    id = Column(Integer(), nullable=False, primary_key=True)
    public_id = Column(UUID(), nullable=False)
    user_id = Column(Integer(), nullable=False)
    title = Column(Text(), nullable=False)
    file_path = Column(VARCHAR(), nullable=False)


class Document(Base, TimestampMixin):
    __tablename__ = "documents"

    id = Column(Integer(), nullable=False, primary_key=True)
    user_id = Column(Integer(), nullable=False)
    filename = Column(Text(), nullable=False)
    file_type = Column(VARCHAR(), nullable=False)
    size = Column(VARCHAR(), nullable=False)
