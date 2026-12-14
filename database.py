from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import  declarative_base, sessionmaker

Base = declarative_base()
engine = create_engine('mysql+pymysql://alina:Alina_6752@localhost:3307/safety_db')
SessionLocal = sessionmaker(autoflush=False, autocommit=False,bind=engine)


class Log(Base):
    __tablename__ = 'logs'
    id=Column(Integer, primary_key=True)
    id_person = Column(Integer, nullable=False)
    type=Column(String(50), nullable=False)

Base.metadata.create_all(bind=engine)


