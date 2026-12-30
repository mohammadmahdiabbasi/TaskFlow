
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    CheckConstraint
)
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "length(trim(username)) > 0",
            name="ck_users_username_not_empty"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)

    tasks = relationship(
        "Task",
        back_populates="user",
        cascade="all, delete-orphan"
    )


class Task(Base):
    __tablename__ = "tasks"

    __table_args__ = (
        CheckConstraint(
            "length(trim(title)) > 0",
            name="ck_tasks_title_not_empty"
        ),
        CheckConstraint(
            "status IN ('Pending', 'In_Progress', 'Completed')",
            name="ck_tasks_valid_status"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(500), nullable=False)
    status = Column(String(30), default="Pending", nullable=False)

    user_id = Column(
        Integer,
    ForeignKey("users.id", ondelete="CASCADE"),
    nullable=False,
    index=True
    )

    user = relationship(
        "User",
        back_populates="tasks"
    )
