from sqlalchemy.orm import DeclarativeBase

# ORM stands for Object Relational Mapping.

# It allows us to work with database tables using Python classes and objects instead of writing every database operation manually in SQL.

# Base class for all SQLAlchemy ORM models
class Base(DeclarativeBase):
    pass