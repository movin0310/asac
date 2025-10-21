from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import io

def create_baptism_certificate(record):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=30,
        alignment=1
    )
    
    header_style = ParagraphStyle(
        'CustomHeader',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.HexColor('#1F2937')
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=12
    )
    
    title = Paragraph("BAPTISM CERTIFICATE<br/>ஞானஸ்நான சான்றிதழ்", title_style)
    story.append(title)
    story.append(Spacer(1, 1*cm))
    
    certificate_data = [
        ["Field / புலம்", "Information / தகவல்"],
        ["Child Name / குழந்தை பெயர்", f"{record.child_name}<br/>{record.child_name_tamil or ''}"],
        ["Date of Birth / பிறந்த தேதி", record.date_of_birth.strftime('%d/%m/%Y')],
        ["Baptism Date / ஞானஸ்நான தேதி", record.baptism_date.strftime('%d/%m/%Y')],
        ["Father Name / தந்தை பெயர்", f"{record.father_name}<br/>{record.father_name_tamil or ''}"],
        ["Mother Name / தாய் பெயர்", f"{record.mother_name}<br/>{record.mother_name_tamil or ''}"],
        ["Parish / திருச்சபை", f"{record.parish}<br/>{record.parish_tamil or ''}"],
        ["Village / கிராமம்", f"{record.village_name}<br/>{record.village_name_tamil or ''}"],
        ["Diocese / மறைமாவட்டம்", record.diocese],
        ["Priest / குரு", f"{record.priest_name}<br/>{record.priest_name_tamil or ''}"],
        ["Godfather / பெற்றோர் (ஆண்)", f"{record.godfather or ''}<br/>{record.godfather_tamil or ''}"],
        ["Godmother / பெற்றோர் (பெண்)", f"{record.godmother or ''}<br/>{record.godmother_tamil or ''}"],
    ]
    
    table = Table(certificate_data, colWidths=[8*cm, 10*cm])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
    ]))
    
    story.append(table)
    story.append(Spacer(1, 2*cm))
    
    footer = Paragraph(
        f"Certificate issued on: {datetime.now().strftime('%d/%m/%Y')}<br/>"
        f"Record ID: {record.id}",
        normal_style
    )
    story.append(footer)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_death_certificate(record):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=30,
        alignment=1
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=12
    )
    
    title = Paragraph("DEATH CERTIFICATE<br/>இறப்பு சான்றிதழ்", title_style)
    story.append(title)
    story.append(Spacer(1, 1*cm))
    
    certificate_data = [
        ["Field / புலம்", "Information / தகவல்"],
        ["Deceased Name / இறந்தவர் பெயர்", f"{record.deceased_name}<br/>{record.deceased_name_tamil or ''}"],
        ["Death Date / இறப்பு தேதி", record.death_date.strftime('%d/%m/%Y')],
        ["Father Name / தந்தை பெயர்", f"{record.father_name or ''}<br/>{record.father_name_tamil or ''}"],
        ["Mother Name / தாய் பெயர்", f"{record.mother_name or ''}<br/>{record.mother_name_tamil or ''}"],
        ["Parish / திருச்சபை", f"{record.parish}<br/>{record.parish_tamil or ''}"],
        ["Village / கிராமம்", f"{record.village_name}<br/>{record.village_name_tamil or ''}"],
        ["Diocese / மறைமாவட்டம்", record.diocese],
        ["Priest / குரு", f"{record.priest_name}<br/>{record.priest_name_tamil or ''}"],
    ]
    
    table = Table(certificate_data, colWidths=[8*cm, 10*cm])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
    ]))
    
    story.append(table)
    story.append(Spacer(1, 2*cm))
    
    footer = Paragraph(
        f"Certificate issued on: {datetime.now().strftime('%d/%m/%Y')}<br/>"
        f"Record ID: {record.id}",
        normal_style
    )
    story.append(footer)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_monthly_baptism_report(month, year, records):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=20,
        alignment=1
    )
    
    title = Paragraph(
        f"Monthly Baptism Summary - {month}/{year}<br/>"
        f"மாதாந்திர ஞானஸ்நான சுருக்கம் - {month}/{year}",
        title_style
    )
    story.append(title)
    story.append(Spacer(1, 1*cm))
    
    summary = Paragraph(f"Total Baptisms / மொத்த ஞானஸ்நானங்கள்: {len(records)}", styles['Normal'])
    story.append(summary)
    story.append(Spacer(1, 0.5*cm))
    
    if records:
        data = [["Child Name", "Baptism Date", "Parish"]]
        for record in records:
            data.append([
                record.child_name,
                record.baptism_date.strftime('%d/%m/%Y'),
                record.parish
            ])
        
        table = Table(data, colWidths=[6*cm, 4*cm, 6*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        story.append(table)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_parish_annual_report(parish, year, baptism_count, death_count):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=20,
        alignment=1
    )
    
    title = Paragraph(
        f"Annual Parish Statistics - {parish} ({year})<br/>"
        f"வருடாந்திர திருச்சபை புள்ளிவிவரங்கள் - {parish} ({year})",
        title_style
    )
    story.append(title)
    story.append(Spacer(1, 1*cm))
    
    stats_data = [
        ["Statistic / புள்ளிவிவரம்", "Count / எண்ணிக்கை"],
        ["Total Baptisms / மொத்த ஞானஸ்நானங்கள்", str(baptism_count)],
        ["Total Deaths / மொத்த இறப்புகள்", str(death_count)],
    ]
    
    table = Table(stats_data, colWidths=[10*cm, 6*cm])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(table)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf

def create_family_report(family_name, baptism_records, death_records):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#4F46E5'),
        spaceAfter=20,
        alignment=1
    )
    
    title = Paragraph(
        f"Family Records Report - {family_name}<br/>"
        f"குடும்ப பதிவுகள் அறிக்கை - {family_name}",
        title_style
    )
    story.append(title)
    story.append(Spacer(1, 1*cm))
    
    if baptism_records:
        story.append(Paragraph("Baptism Records / ஞானஸ்நான பதிவுகள்", styles['Heading2']))
        story.append(Spacer(1, 0.3*cm))
        
        data = [["Child Name", "Baptism Date", "Parish"]]
        for record in baptism_records:
            data.append([
                record.child_name,
                record.baptism_date.strftime('%d/%m/%Y'),
                record.parish
            ])
        
        table = Table(data, colWidths=[6*cm, 4*cm, 6*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        story.append(table)
        story.append(Spacer(1, 1*cm))
    
    if death_records:
        story.append(Paragraph("Death Records / இறப்பு பதிவுகள்", styles['Heading2']))
        story.append(Spacer(1, 0.3*cm))
        
        data = [["Deceased Name", "Death Date", "Parish"]]
        for record in death_records:
            data.append([
                record.deceased_name,
                record.death_date.strftime('%d/%m/%Y'),
                record.parish
            ])
        
        table = Table(data, colWidths=[6*cm, 4*cm, 6*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        story.append(table)
    
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf
