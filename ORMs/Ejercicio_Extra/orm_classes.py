from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy import select
from sqlalchemy import func
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "lyfter_car_rental"}
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    fullname: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    addresses: Mapped[List["Address"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    cars: Mapped[List["Car"]] = relationship(back_populates="user")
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
    
    #Return users with more than one car
    @staticmethod
    def get_user_with_more_than_one_car(session):
        return session.scalars(
            select(User)
            .join(User.cars)
            .group_by(User.id)
            .having(func.count(Car.id) > 1)
        ).all()

    #Print cars and addresses for an user id
    @staticmethod
    def print_user_information(session, user_id):
        user = session.get(User, user_id)

        if user is None:
            print(f"User with ID {user_id} was not found.")
            return

        print(f"User: {user.name}")

        print("\nCars:")
        for car in user.cars:
            print(f"- {car.brand} {car.model}")

        print("\nAddresses:")
        for address in user.addresses:
            print(f"- {address.address}")

    
class Address(Base):
    __tablename__ = "address"
    __table_args__ = {"schema": "lyfter_car_rental"}
    id: Mapped[int] = mapped_column(primary_key=True)
    address: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey("lyfter_car_rental.users.id"))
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

    @staticmethod
    def get_by_substring(session, substring):
        if isinstance(substring, str):
            return session.scalars(
                select(Address).where(Address.address.contains(substring))
            ).all()
        else:
            print("Enter the indicated substring to look for")
    
class Car(Base):
    __tablename__ = "cars"
    __table_args__ = {"schema": "lyfter_car_rental"}
    id: Mapped[int] = mapped_column(primary_key=True)
    brand: Mapped[str]
    model: Mapped[str]
    year:  Mapped[int]
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("lyfter_car_rental.users.id"))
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
    
    #Return cars with no user
    @staticmethod
    def get_cars_with_no_user(session):
        return session.scalars(select(Car).where(Car.user == None)).all()