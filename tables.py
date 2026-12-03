from database import engine, Base
from models import Property, Unit, Amenity, Document

Base.metadata.create_all(bind=engine)

print("All database tables created successfully!")