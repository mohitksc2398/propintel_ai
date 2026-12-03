
from database import engine, Base
import models

print("Registered models:", Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

from sqlalchemy import inspect

print("Created tables:", inspect(engine).get_table_names())
