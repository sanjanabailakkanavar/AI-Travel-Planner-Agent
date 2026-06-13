from graph import app
from pdf_generator import generate_pdf

query = input("Enter trip request: ")

result = app.invoke(
    {
        "query": query
    }
)

print("\n")
print("=" * 50)
print("FINAL ITINERARY")
print("=" * 50)

print(result["itinerary"])

# Generate PDF
pdf_path = generate_pdf(
    result["itinerary"]
)

print("\n")
print("=" * 50)
print("PDF GENERATED")
print("=" * 50)
print(f"Saved as: {pdf_path}")