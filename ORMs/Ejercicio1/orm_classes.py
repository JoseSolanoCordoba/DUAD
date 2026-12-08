from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy import select
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Session

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    fullname: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    addresses: Mapped[List["Address"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    cars: Mapped[List["Car"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    def __repr__(self) -> str:
        return f"User(id={self.id!r}, name={self.name!r}, fullname={self.fullname!r})"

    # CREATE
    @classmethod
    def create(cls, session, name, fullname=None):
        user = cls(name=name, fullname=fullname)
        session.add(user)
        session.commit()
        return user

    # UPDATE
    def update(self, session, name=None, fullname=None):
        if name is not None:
            self.name = name
        if fullname is not None:
            self.fullname = fullname
        session.commit()

    # DELETE
    def delete(self, session):
        session.delete(self)
        session.commit()

    # READ ALL
    @staticmethod
    def get_all(session):
        return session.scalars(select(User)).all()

    
class Address(Base):
    __tablename__ = "address"
    id: Mapped[int] = mapped_column(primary_key=True)
    address: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="addresses")
    def __repr__(self) -> str:
        return f"Address(id={self.id!r}, address={self.address!r})"

    # CREATE
    @classmethod
    def create(cls, session, address, user):
        new_address = cls(address=address, user=user)
        session.add(new_address)
        session.commit()
        return new_address

    # UPDATE
    def update(self, session, address):
        self.address = address
        session.commit()

    # DELETE
    def delete(self, session):
        session.delete(self)
        session.commit()

    # READ ALL
    @staticmethod
    def get_all(session):
        return session.scalars(select(Address)).all()
    
class Car(Base):
    __tablename__ = "cars"
    id: Mapped[int] = mapped_column(primary_key=True)
    brand: Mapped[str]
    model: Mapped[str]
    year:  Mapped[int]
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"))
    user: Mapped[Optional["User"]] =relationship(back_populates="cars")
    def __repr__(self) -> str:
        return f"Address(id={self.id!r}, brand={self.brand!r}, model={self.model!r}, year={self.year!r})"
    
    # CREATE
    @classmethod
    def create(cls, session, brand, model, year):
        car = cls(brand=brand, model=model, year=year)
        session.add(car)
        session.commit()
        return car

    # UPDATE
    def update(self, session, brand=None, model=None, year=None):
        if brand is not None:
            self.brand = brand

        if model is not None:
            self.model = model

        if year is not None:
            self.year = year

        session.commit()

    # DELETE
    def delete(self, session):
        session.delete(self)
        session.commit()

    # ASSOCIATE WITH USER
    def associate_user(self, session, user):
        self.user = user
        session.commit()

    # READ ALL
    @staticmethod
    def get_all(session):
        return session.scalars(select(Car)).all()