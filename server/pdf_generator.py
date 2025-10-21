from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import io
import os

FONT_PATH = os.path.join(os.path.dirname(__file__), 'fonts', 'NotoSansTamil-Regular.ttf')

try:
    pdfmetrics.registerFont(TTFont('TamilFont', FONT_PATH))
    TAMIL_FONT_AVAILABLE = True
except:
    TAMIL_FONT_AVAILABLE = False

def create_baptism_certificate(record):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=20,
        alignment=1,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold'
    )
    
    field_style = ParagraphStyle(
        'FieldStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold',
        textColor=colors.black
    )
    
    value_style = ParagraphStyle(
        'ValueStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica'
    )
    
    title = Paragraph("BAPTISM CERTIFICATE<br/>ஞானஸ்நான சான்றிதழ்", title_style)
    story.append(title)
    story.append(Spacer(1, 0.5*cm))
    
    data = [
        [Paragraph("Field / புலம்", field_style), Paragraph("Information / தகவல்", field_style)]
    ]
    
    def add_row(field_en, field_ta, value_en, value_ta=""):
        field_text = f"{field_en}<br/>{field_ta}" if field_ta else field_en
        value_text = f"{value_en}"
        if value_ta:
            value_text += f"<br/>{value_ta}"
        data.append([
            Paragraph(field_text, field_style),
            Paragraph(value_text, value_style)
        ])
    
    add_row("Child Name", "குழந்தை பெயர்", record.child_name, record.child_name_tamil or "")
    add_row("Date of Birth", "பிறந்த தேதி", record.date_of_birth.strftime('%d/%m/%Y'))
    add_row("Baptism Date", "ஞானஸ்நான தேதி", record.baptism_date.strftime('%d/%m/%Y'))
    add_row("Father Name", "தந்தை பெயர்", record.father_name, record.father_name_tamil or "")
    add_row("Mother Name", "தாய் பெயர்", record.mother_name, record.mother_name_tamil or "")
    add_row("Parish", "திருச்சபை", record.parish, record.parish_tamil or "")
    add_row("Village", "கிராமம்", record.village_name, record.village_name_tamil or "")
    add_row("Diocese", "மறைமாவட்டம்", record.diocese)
    add_row("Priest", "குரு", record.priest_name, record.priest_name_tamil or "")
    
    if record.godfather:
        add_row("Godfather", "பெற்றோர் (ஆண்)", record.godfather, record.godfather_tamil or "")
    if record.godmother:
        add_row("Godmother", "பெற்றோர் (பெண்)", record.godmother, record.godmother_tamil or "")
    
    table = Table(data, colWidths=[7*cm, 10*cm])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 1), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
    ]))
    
    story.append(table)
    story.append(Spacer(1, 1*cm))
    
    footer_text = f"Certificate issued on: {datetime.now().strftime('%d/%m/%Y')} | Record ID: {record.id}"
    footer = Paragraph(footer_text, value_style)
    story.append(footer)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_death_certificate(record):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=20,
        alignment=1,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold'
    )
    
    field_style = ParagraphStyle(
        'FieldStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold',
        textColor=colors.black
    )
    
    value_style = ParagraphStyle(
        'ValueStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica'
    )
    
    title = Paragraph("DEATH CERTIFICATE<br/>இறப்பு சான்றிதழ்", title_style)
    story.append(title)
    story.append(Spacer(1, 0.5*cm))
    
    data = [
        [Paragraph("Field / புலம்", field_style), Paragraph("Information / தகவல்", field_style)]
    ]
    
    def add_row(field_en, field_ta, value_en, value_ta=""):
        field_text = f"{field_en}<br/>{field_ta}" if field_ta else field_en
        value_text = f"{value_en}"
        if value_ta:
            value_text += f"<br/>{value_ta}"
        data.append([
            Paragraph(field_text, field_style),
            Paragraph(value_text, value_style)
        ])
    
    add_row("Deceased Name", "இறந்தவர் பெயர்", record.deceased_name, record.deceased_name_tamil or "")
    add_row("Death Date", "இறப்பு தேதி", record.death_date.strftime('%d/%m/%Y'))
    
    if record.father_name:
        add_row("Father Name", "தந்தை பெயர்", record.father_name, record.father_name_tamil or "")
    if record.mother_name:
        add_row("Mother Name", "தாய் பெயர்", record.mother_name, record.mother_name_tamil or "")
    
    add_row("Parish", "திருச்சபை", record.parish, record.parish_tamil or "")
    add_row("Village", "கிராமம்", record.village_name, record.village_name_tamil or "")
    add_row("Diocese", "மறைமாவட்டம்", record.diocese)
    add_row("Priest", "குரு", record.priest_name, record.priest_name_tamil or "")
    
    table = Table(data, colWidths=[7*cm, 10*cm])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 1), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
    ]))
    
    story.append(table)
    story.append(Spacer(1, 1*cm))
    
    footer_text = f"Certificate issued on: {datetime.now().strftime('%d/%m/%Y')} | Record ID: {record.id}"
    footer = Paragraph(footer_text, value_style)
    story.append(footer)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_monthly_baptism_report(month, year, records):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=15,
        alignment=1,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'NormalStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica'
    )
    
    title = Paragraph(f"Monthly Baptism Summary - {month}/{year}<br/>மாதாந்திர ஞானஸ்நான சுருக்கம் - {month}/{year}", title_style)
    story.append(title)
    story.append(Spacer(1, 0.5*cm))
    
    summary = Paragraph(f"Total Baptisms / மொத்த ஞானஸ்நானங்கள்: <b>{len(records)}</b>", normal_style)
    story.append(summary)
    story.append(Spacer(1, 0.3*cm))
    
    if records:
        data = [[
            Paragraph("<b>Child Name</b>", normal_style),
            Paragraph("<b>Baptism Date</b>", normal_style),
            Paragraph("<b>Parish</b>", normal_style)
        ]]
        
        for record in records:
            data.append([
                Paragraph(record.child_name, normal_style),
                Paragraph(record.baptism_date.strftime('%d/%m/%Y'), normal_style),
                Paragraph(record.parish, normal_style)
            ])
        
        table = Table(data, colWidths=[6*cm, 4*cm, 6*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
            ('TOPPADDING', (0, 0), (-1, 0), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(table)
    else:
        story.append(Paragraph("No records found for this period.", normal_style))
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_parish_annual_report(parish, year, baptism_count, death_count):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=15,
        alignment=1,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold'
    )
    
    field_style = ParagraphStyle(
        'FieldStyle',
        parent=styles['Normal'],
        fontSize=11,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold',
        textColor=colors.black
    )
    
    value_style = ParagraphStyle(
        'ValueStyle',
        parent=styles['Normal'],
        fontSize=11,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica'
    )
    
    title = Paragraph(f"Annual Parish Statistics - {parish} ({year})<br/>வருடாந்திர திருச்சபை புள்ளிவிவரங்கள் - {parish} ({year})", title_style)
    story.append(title)
    story.append(Spacer(1, 0.5*cm))
    
    data = [
        [Paragraph("<b>Statistic / புள்ளிவிவரம்</b>", field_style), Paragraph("<b>Count / எண்ணிக்கை</b>", field_style)],
        [Paragraph("Total Baptisms / மொத்த ஞானஸ்நானங்கள்", value_style), Paragraph(str(baptism_count), value_style)],
        [Paragraph("Total Deaths / மொத்த இறப்புகள்", value_style), Paragraph(str(death_count), value_style)],
    ]
    
    table = Table(data, colWidths=[10*cm, 5*cm])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
    ]))
    
    story.append(table)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_family_report(family_name, baptism_records, death_records):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=15,
        alignment=1,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'HeadingStyle',
        parent=styles['Heading2'],
        fontSize=14,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica-Bold',
        textColor=colors.black,
        spaceAfter=10
    )
    
    normal_style = ParagraphStyle(
        'NormalStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='TamilFont' if TAMIL_FONT_AVAILABLE else 'Helvetica'
    )
    
    title = Paragraph(f"Family Records Report - {family_name}<br/>குடும்ப பதிவுகள் அறிக்கை - {family_name}", title_style)
    story.append(title)
    story.append(Spacer(1, 0.5*cm))
    
    if baptism_records:
        story.append(Paragraph("Baptism Records / ஞானஸ்நான பதிவுகள்", heading_style))
        
        data = [[
            Paragraph("<b>Child Name</b>", normal_style),
            Paragraph("<b>Baptism Date</b>", normal_style),
            Paragraph("<b>Parish</b>", normal_style)
        ]]
        
        for record in baptism_records:
            data.append([
                Paragraph(record.child_name, normal_style),
                Paragraph(record.baptism_date.strftime('%d/%m/%Y'), normal_style),
                Paragraph(record.parish, normal_style)
            ])
        
        table = Table(data, colWidths=[6*cm, 4*cm, 6*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ]))
        story.append(table)
        story.append(Spacer(1, 0.5*cm))
    
    if death_records:
        story.append(Paragraph("Death Records / இறப்பு பதிவுகள்", heading_style))
        
        data = [[
            Paragraph("<b>Deceased Name</b>", normal_style),
            Paragraph("<b>Death Date</b>", normal_style),
            Paragraph("<b>Parish</b>", normal_style)
        ]]
        
        for record in death_records:
            data.append([
                Paragraph(record.deceased_name, normal_style),
                Paragraph(record.death_date.strftime('%d/%m/%Y'), normal_style),
                Paragraph(record.parish, normal_style)
            ])
        
        table = Table(data, colWidths=[6*cm, 4*cm, 6*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ]))
        story.append(table)
    
    if not baptism_records and not death_records:
        story.append(Paragraph("No records found for this family.", normal_style))
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf
