# HOSPITAL MEDICATIONS DATABASE

medications = [
    {"id": 1, "name": "Paracetamol", "category": "Painkiller", "form": "Tablet"},
    {"id": 2, "name": "Ibuprofen", "category": "Anti-inflammatory", "form": "Tablet"},
    {"id": 3, "name": "Amoxicillin", "category": "Antibiotic", "form": "Capsule"},
    {"id": 4, "name": "Metformin", "category": "Antidiabetic", "form": "Tablet"},
    {"id": 5, "name": "Atorvastatin", "category": "Cholesterol", "form": "Tablet"},
    {"id": 6, "name": "Omeprazole", "category": "Gastric", "form": "Capsule"},
    {"id": 7, "name": "Amlodipine", "category": "Antihypertensive", "form": "Tablet"},
    {"id": 8, "name": "Cetirizine", "category": "Antihistamine", "form": "Tablet"},
    {"id": 9, "name": "Loratadine", "category": "Antihistamine", "form": "Tablet"},
    {"id": 10, "name": "Salbutamol", "category": "Bronchodilator", "form": "Inhaler"},
    {"id": 11, "name": "Azithromycin", "category": "Antibiotic", "form": "Tablet"},
    {"id": 12, "name": "Ciprofloxacin", "category": "Antibiotic", "form": "Tablet"},
    {"id": 13, "name": "Doxycycline", "category": "Antibiotic", "form": "Capsule"},
    {"id": 14, "name": "Losartan", "category": "Antihypertensive", "form": "Tablet"},
    {"id": 15, "name": "Ramipril", "category": "Antihypertensive", "form": "Capsule"},
    {"id": 16, "name": "Bisoprolol", "category": "Beta blocker", "form": "Tablet"},
    {"id": 17, "name": "Furosemide", "category": "Diuretic", "form": "Tablet"},
    {"id": 18, "name": "Prednisolone", "category": "Corticosteroid", "form": "Tablet"},
    {"id": 19, "name": "Levothyroxine", "category": "Thyroid", "form": "Tablet"},
    {"id": 20, "name": "Fluoxetine", "category": "Antidepressant", "form": "Capsule"},
    {"id": 21, "name": "Sertraline", "category": "Antidepressant", "form": "Tablet"},
    {"id": 22, "name": "Warfarin", "category": "Anticoagulant", "form": "Tablet"},
    {"id": 23, "name": "Aspirin", "category": "Antiplatelet", "form": "Tablet"},
    {"id": 24, "name": "Ondansetron", "category": "Antiemetic", "form": "Tablet"},
    {"id": 25, "name": "Lansoprazole", "category": "Gastric", "form": "Capsule"},
    {"id": 26, "name": "Gabapentin", "category": "Anticonvulsant", "form": "Capsule"},
    {"id": 27, "name": "Tramadol", "category": "Painkiller", "form": "Capsule"},
    {"id": 28, "name": "Clopidogrel", "category": "Antiplatelet", "form": "Tablet"},
    {"id": 29, "name": "Insulin Glargine", "category": "Antidiabetic", "form": "Injection"},
    {"id": 30, "name": "Vitamin D3", "category": "Vitamin", "form": "Capsule"}
]

# Display all medications
print("\nHOSPITAL MEDICATIONS")
print("-" * 75)
print(f"{'ID':<5} {'MEDICATION':<22} {'CATEGORY':<22} {'FORM':<15}")
print("-" * 75)

for medicine in medications:
    print(f"{medicine['id']:<5} {medicine['name']:<22} {medicine['category']:<22} {medicine['form']:<15}")

print("-" * 75)
print("Total medications:", len(medications))

# Search for a medication
search_name = input("\nEnter a medication name to search: ")

found = False

for medicine in medications:
    if medicine["name"].lower() == search_name.lower():
        print("Medication found:", medicine)
        found = True

if not found:
    print("Medication not found.")
