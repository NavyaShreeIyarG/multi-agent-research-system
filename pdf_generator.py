from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph


def generate_pdf(report, filename):

    styles = getSampleStyleSheet()

    pdf = SimpleDocTemplate(filename)

    story = []

    for line in report.split("\n"):

        if line.strip() == "":
            continue

        story.append(
            Paragraph(
                line.replace(" ", "&nbsp;"),
                styles["BodyText"]
            )
        )

    pdf.build(story)