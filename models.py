
from sqlalchemy import (
    Column, Integer, String, Float, ForeignKey,
    Text, Boolean, JSON
)
from sqlalchemy.orm import relationship
from database import Base


class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String(255))
    developer = Column(String(255))
    location = Column(String(500))
    land_area = Column(String(100))
    total_towers = Column(Integer)
    total_apartments = Column(Integer)

    unit_types = Column(JSON)
    specifications = Column(JSON)
    source_pages = Column(JSON)

    units = relationship("Unit", back_populates="property")
    amenities = relationship("Amenity", back_populates="property")
    documents = relationship("Document", back_populates="property")


class Unit(Base):
    __tablename__ = "units"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    unit_type = Column(String(100))
    area_sqft = Column(Float)
    bedrooms = Column(Integer)
    toilets = Column(Integer)
    servant_room = Column(Boolean)
    source_page = Column(Integer)

    property = relationship("Property", back_populates="units")


class Amenity(Base):
    __tablename__ = "amenities"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    name = Column(String(255))

    property = relationship("Property", back_populates="amenities")


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    filename = Column(String(255))
    status = Column(String(50))
    extracted_text = Column(Text)

    property = relationship("Property", back_populates="documents")
