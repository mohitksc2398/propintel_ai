
from database import SessionLocal
from models import Property, Unit, Amenity, Document


def save_property_data(data, extracted_text):
    db = SessionLocal()

    try:
        property_record = Property(
            project_name=data.get("project_name"),
            developer=data.get("developer"),
            location=data.get("location"),
            land_area=data.get("land_area"),
            total_towers=data.get("total_towers"),
            total_apartments=data.get("total_apartments"),
            unit_types=data.get("unit_types", []),
            specifications=data.get("specifications", []),
            source_pages=data.get("source_pages", [])
        )

        db.add(property_record)
        db.flush()

        for unit in data.get("unit_details", []):
            db.add(Unit(
                property_id=property_record.id,
                unit_type=unit.get("unit_type"),
                area_sqft=unit.get("area_sqft"),
                bedrooms=unit.get("bedrooms"),
                toilets=unit.get("toilets"),
                servant_room=unit.get("servant_room"),
                source_page=unit.get("source_page")
            ))

        for amenity in data.get("amenities", []):
            db.add(Amenity(
                property_id=property_record.id,
                name=amenity
            ))

        db.add(Document(
            property_id=property_record.id,
            filename=data.get("source_document"),
            status="processed",
            extracted_text=extracted_text
        ))

        db.commit()
        return property_record.id

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
