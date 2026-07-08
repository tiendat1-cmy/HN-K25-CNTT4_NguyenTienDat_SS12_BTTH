from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

data = "mysql+pymysql://root:12345678@localhost:3306/learning_document_management"
engine = create_engine(data)

localsession = sessionmaker(autoflush=False, bind=engine, expire_on_commit=False)


def get_db():
    db = localsession()
    try:
        yield db
    finally:
        db.close()