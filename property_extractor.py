
import os
import re


def extract_property_data(input_file):
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File not found: {input_file}")

    source_document = os.path.basename(input_file).replace(
        ".txt", ".pdf"
    )

    with open(input_file, "r", encoding="utf-8") as file:
        brochure_text = file.read()

    normalized_text = re.sub(r"\s+", " ", brochure_text)

    property_data = {
        "project_name": None,
        "developer": None,
        "location": None,
        "land_area": None,
        "total_towers": None,
        "total_apartments": None,
        "unit_types": [],
        "unit_details": [],
        "amenities": [],
        "specifications": [],
        "source_document": source_document,
        "source_pages": []
    }

    # Split extracted text into individual pages
    page_sections = re.split(
        r"--- PAGE\s+(\d+)\s+---",
        brochure_text
    )

    pages = {}
    for i in range(1, len(page_sections), 2):
        pages[int(page_sections[i])] = page_sections[i + 1].strip()

    def find(pattern, text):
        return re.search(pattern, text, re.IGNORECASE)

    def record_source(field, page_number):
        entry = {"field": field, "page": page_number}
        if entry not in property_data["source_pages"]:
            property_data["source_pages"].append(entry)

    # Project name
    match = find(r"\bATS\s+Greens\s+Village\b", normalized_text)
    if match:
        property_data["project_name"] = match.group(0).strip()

    # Developer
    match = find(
        r"\b[A-Z][A-Za-z&., ]{2,60}\b"
        r"(?:Limited|Ltd\.?|Pvt\.?\s*Ltd\.?)\b",
        normalized_text
    )
    if match:
        property_data["developer"] = match.group(0).strip()

    # Location
    match = find(
        r"1\s*,?\s*Expressway\s*,?\s*Sector\s*93[- ]?A"
        r"\s*(?:at\s*)?Noida",
        normalized_text
    )
    if match:
        property_data["location"] = match.group(0).strip()

    # Land area
    match = find(r"(\d+(?:\.\d+)?)\s*(acres?|acre)", normalized_text)
    if match:
        property_data["land_area"] = (
            match.group(1) + " " + match.group(2)
        )

    # Tower count
    match = find(r"(\d+)\s+towers\b", normalized_text)
    if match:
        property_data["total_towers"] = int(match.group(1))

    # Apartment count
    match = find(r"(\d+)\s+apartments\b", normalized_text)
    if match:
        property_data["total_apartments"] = int(match.group(1))

    # Apartment configurations
    bedroom_numbers = re.findall(
        r"\b(\d+)\s*(?:,|and)?\s*(\d+)?\s*bedrooms?\b",
        normalized_text,
        re.IGNORECASE
    )

    for first, second in bedroom_numbers:
        for number in (first, second):
            if number:
                value = number + " BHK"
                if value not in property_data["unit_types"]:
                    property_data["unit_types"].append(value)

    if find(r"\bpenthouse\b", normalized_text):
        property_data["unit_types"].append("Penthouse")

    # Unit details, extracted page by page
    for page_number, page_text in pages.items():
        text = re.sub(r"\s+", " ", page_text)

        type_match = find(r"\bType\s*([A-Z])\b", text)
        if not type_match:
            continue

        unit = {
            "unit_type": "Type " + type_match.group(1).upper(),
            "source_page": page_number
        }

        area_match = find(
            r"\b(\d[\d,]*)\s*"
            r"(?:sq\.?\s*ft\.?|sqft|square\s+feet|FT)\b",
            text
        )
        if area_match:
            unit["area_sqft"] = int(
                area_match.group(1).replace(",", "")
            )

        bedroom_match = find(
            r"\b(\d+)\s*(?:bedrooms?|bed\s*rooms?|BHK)\b",
            text
        )
        if bedroom_match:
            unit["bedrooms"] = int(bedroom_match.group(1))

        toilet_match = find(
            r"\b(\d+)\s*(?:toilets?|bathrooms?)\b",
            text
        )
        if toilet_match:
            unit["toilets"] = int(toilet_match.group(1))

        if find(r"\bservant\s+room\b", text):
            unit["servant_room"] = True
        elif find(r"\bno\s+servant\s+room\b", text):
            unit["servant_room"] = False

        if len(unit) > 2:
            property_data["unit_details"].append(unit)

    # Amenity vocabulary: values are added only when found in the PDF
    amenity_keywords = [
        "Swimming Pool", "Gymnasium", "Squash", "Tennis",
        "Putting Greens", "Club House", "Shopping Arcade",
        "Cafe", "Café", "Joggers Track", "Community Hall",
        "Library", "24 Hours Treated Water",
        "100 % Power Backup", "24 Hrs Security",
        "CCTV", "Fire Fighting Systems"
    ]

    for amenity in amenity_keywords:
        if find(re.escape(amenity), normalized_text):
            if amenity not in property_data["amenities"]:
                property_data["amenities"].append(amenity)

    # Record pages supporting the extracted fields
    fields_to_check = [
        "project_name", "developer", "location", "land_area",
        "total_towers", "total_apartments"
    ]

    for page_number, page_text in pages.items():
        normalized_page = re.sub(r"\s+", " ", page_text)

        for field in fields_to_check:
            value = property_data[field]
            if value is not None and find(
                re.escape(str(value)), normalized_page
            ):
                record_source(field, page_number)

        for unit_type in property_data["unit_types"]:
            pattern = (
                r"\bPenthouse\b"
                if unit_type == "Penthouse"
                else rf"\b{unit_type.split()[0]}\s*bedrooms?\b"
            )
            if find(pattern, normalized_page):
                record_source("unit_types", page_number)

        for amenity in property_data["amenities"]:
            if find(re.escape(amenity), normalized_page):
                record_source("amenities", page_number)

    for unit in property_data["unit_details"]:
        record_source("unit_details", unit["source_page"])

    print("\n========== EXTRACTED PROPERTY DATA ==========")
    for field, value in property_data.items():
        print(f"\n{field}:")
        print(value)

    print("\nPages processed:", len(pages))
    print("Unit records extracted:", len(property_data["unit_details"]))

    return property_data, brochure_text
