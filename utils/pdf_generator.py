import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


def generate_pdf(df, quality, score, insights):

    os.makedirs("reports", exist_ok=True)

    filename = "reports/report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    # ------------------------
    # Title
    # ------------------------

    story.append(Paragraph("<b><font size=22>ReportFlow AI</font></b>", styles["Title"]))

    story.append(
        Paragraph(
            "Intelligent Data Analysis Report",
            styles["Heading2"],
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"<b>Generated On:</b> {datetime.now().strftime('%d %B %Y %H:%M')}",
            styles["Normal"],
        )
    )

    story.append(Spacer(1, 20))

    # ------------------------
    # Dataset Summary
    # ------------------------

    story.append(Paragraph("<b>Dataset Overview</b>", styles["Heading2"]))

    data = [
        ["Metric", "Value"],
        ["Rows", quality["rows"]],
        ["Columns", quality["columns"]],
        ["Missing Values", quality["missing"]],
        ["Duplicate Rows", quality["duplicates"]],
        ["Quality Score", f"{score}%"],
    ]

    table = Table(data, colWidths=[220, 120])

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

                ("GRID", (0, 0), (-1, -1), 1, colors.grey),

                ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),

                ("ALIGN", (0, 0), (-1, -1), "CENTER"),

                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

                ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
            ]
        )
    )

    story.append(table)

    story.append(Spacer(1, 25))

    # ------------------------
    # AI Insights
    # ------------------------

    story.append(Paragraph("<b>AI Insights</b>", styles["Heading2"]))

    for item in insights:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    story.append(Spacer(1, 20))

    # ------------------------
    # Statistics
    # ------------------------

    story.append(Paragraph("<b>Statistical Summary</b>", styles["Heading2"]))

    summary = df.describe().round(2)

    stat_data = [summary.columns.tolist()]

    for row in summary.values:
        stat_data.append(list(row))

    stat_table = Table(stat_data)

    stat_table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ]
        )
    )

    story.append(stat_table)

    doc.build(story)

    return filename