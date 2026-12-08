from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base,sessionmaker

url=URL.create (
    drivername="mysql+pymysql",
    username="root",
    password="*********",
    host="localhost",
    port=3306,
    database="code_db"
)
engine = create_engine(url)

Base = declarative_base()


SessionLocal = sessionmaker(bind=engine)
