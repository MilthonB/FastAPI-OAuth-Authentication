from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ =  "users"

    id = Column(String, primary_key=True, index=True)
    name =  Column(String)
    given_name = Column(String)
    family_name = Column(String)
    email =  Column(String, unique=True, index=True)
    email_verified =  Column(Boolean, default=False)
    picture = Column(String)
    