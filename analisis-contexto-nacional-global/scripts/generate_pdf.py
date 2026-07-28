import os
import sys
import re

def generate_pdf():
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
    except ImportError:
        print("Instalando reportlab...")
        os.system(f'"{sys.executable}" -m pip install reportlab')
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT

    md_path = os.path.join("docs", "informe_final.md")
    pdf_path = os.path.join("docs", "informe_final.pdf")

    if not os.path.exists(md_path):
        print(f"Error: {md_path} no existe.")
        return

    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Estilos personalizados
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1A365D"),
        spaceAfter=12
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#2B6CB0"),
        spaceAfter=16
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#1A365D"),
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11.5,
        leading=15,
        textColor=colors.HexColor("#2B6CB0"),
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )

    h3_style = ParagraphStyle(
        'Heading3_Custom',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#2C5282"),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        alignment=TA_JUSTIFY,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=body_style,
        leftIndent=15,
        bulletIndent=5,
        spaceAfter=4
    )

    code_style = ParagraphStyle(
        'Code_Custom',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#1A202C"),
        backColor=colors.HexColor("#EDF2F7"),
        borderColor=colors.HexColor("#CBD5E0"),
        borderWidth=0.5,
        borderPadding=6,
        spaceBefore=6,
        spaceAfter=6
    )

    story = []
    lines = md_text.splitlines()

    in_code_block = False
    code_lines = []
    in_table = False
    table_rows = []

    def clean_text(text):
        # Escape XML special chars first safely
        text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        # Re-apply bold, italic, inline code markdown
        text = re.sub(r'\*\*\*(.*?)\*\*\*', r'<b><i>\1</i></b>', text)
        text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
        text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
        text = re.sub(r'`(.*?)`', r'<font face="Courier">\1</font>', text)
        return text

    for line in lines:
        stripped = line.strip()

        # Manejo de bloques de código
        if stripped.startswith("```"):
            if in_code_block:
                code_text = "\n".join(code_lines)
                code_text_clean = code_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                story.append(Paragraph(code_text_clean.replace('\n', '<br/>'), code_style))
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
            continue

        if in_code_block:
            code_lines.append(line)
            continue

        # Manejo de Tablas Markdown
        if stripped.startswith("|") and stripped.endswith("|"):
            if "---" in stripped:
                continue
            cells = [clean_text(c.strip()) for c in stripped.split("|")[1:-1]]
            table_rows.append(cells)
            in_table = True
            continue
        elif in_table:
            if table_rows:
                table_data = []
                for row_idx, r in enumerate(table_rows):
                    row_cells = []
                    for c in r:
                        style_to_use = ParagraphStyle(
                            'TableHeader' if row_idx == 0 else 'TableCell',
                            parent=body_style,
                            fontName='Helvetica-Bold' if row_idx == 0 else 'Helvetica',
                            fontSize=8,
                            leading=10,
                            alignment=TA_CENTER if row_idx == 0 else TA_LEFT,
                            textColor=colors.HexColor("#FFFFFF") if row_idx == 0 else colors.HexColor("#2D3748")
                        )
                        row_cells.append(Paragraph(c, style_to_use))
                    table_data.append(row_cells)

                t = Table(table_data, colWidths=None)
                t.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1A365D")),
                    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E0")),
                    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#FFFFFF"), colors.HexColor("#F7FAFC")]),
                    ('TOPPADDING', (0,0), (-1,-1), 4),
                    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ]))
                story.append(t)
                story.append(Spacer(1, 8))
            table_rows = []
            in_table = False

        if not stripped:
            story.append(Spacer(1, 4))
            continue

        if stripped == "---":
            story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#E2E8F0"), spaceBefore=8, spaceAfter=8))
            continue

        # Encabezados
        if stripped.startswith("# "):
            story.append(Spacer(1, 10))
            story.append(Paragraph(clean_text(stripped[2:]), title_style))
        elif stripped.startswith("## "):
            story.append(Paragraph(clean_text(stripped[3:]), subtitle_style))
        elif stripped.startswith("### "):
            story.append(Paragraph(clean_text(stripped[4:]), h1_style))
        elif stripped.startswith("#### "):
            story.append(Paragraph(clean_text(stripped[5:]), h2_style))
        elif stripped.startswith("##### "):
            story.append(Paragraph(clean_text(stripped[6:]), h3_style))
        elif stripped.startswith("- ") or stripped.startswith("* "):
            story.append(Paragraph(f"• {clean_text(stripped[2:])}", bullet_style))
        elif re.match(r'^\d+\.\s', stripped):
            item_text = re.sub(r'^\d+\.\s', '', stripped)
            num = stripped.split('.')[0]
            story.append(Paragraph(f"<b>{num}.</b> {clean_text(item_text)}", bullet_style))
        else:
            story.append(Paragraph(clean_text(stripped), body_style))

    doc.build(story)
    print(f"PDF generado exitosamente en: {pdf_path}")

if __name__ == "__main__":
    generate_pdf()
