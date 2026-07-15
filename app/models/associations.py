from sqlalchemy import Table, Column

from .base import Base

student_course = Table(
    "student_course",
    Base.metadata,
    Column()
)