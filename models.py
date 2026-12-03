from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base
import os
from dotenv import load_dotenv


load_dotenv()

URL = os.getenv("DATABASE_URL")

engine = create_engine(URL)


# metadata = MetaData()
Base = declarative_base()

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(50), nullable=False)
    phone = Column(String(50), nullable=True)
    city = Column(String(50), nullable=True)


if __name__ == "__main__":   
    Base.metadata.create_all(bind=engine)
    print("successful")





