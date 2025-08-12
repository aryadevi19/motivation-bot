from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
MYSQL_URL="mysql+pymysql://root:root@localhost/bot"
engine=create_engine(MYSQL_URL,echo=True)
sessionLocal=sessionmaker(bind=engine)

