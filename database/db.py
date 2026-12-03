from sqlalchemy import create_engine, Column, String, Integer, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


engine = create_engine("sqlite:///Halvoria_Pharma_Campaign.db", echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

