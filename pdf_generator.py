from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(itinerary):

    pdf_file = "trip_itinerary.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "Travel Itinerary",
            styles["Title"]
        )
    )

    story.append(
        Spacer(1, 12)
    )

    for line in itinerary.split("\n"):

        story.append(
            Paragraph(
                line,
                styles["BodyText"]
            )
        )

    doc.build(story)

    return pdf_file