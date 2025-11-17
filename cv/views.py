from django.shortcuts import render, get_object_or_404
from .models import Person
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, Table, TableStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from io import BytesIO

# Create your views here.

def cv_view(request):
    # récupère la première personne (ou 404 si aucune)
    person = Person.objects.first()
    if not person:
        # cas de développement : afficher template vide avec placeholders
        context = {
            "name": "Votre Nom",
            "title": "Titre / Spécialité",
            "photo_initials": "NN",
            "profile_text": "Brève présentation professionnelle.",
            "skills": [],
            "experience": [],
            "education": [],
            "projects": [],
            "contact_action": "#",
        }
    else:
        context = {
            "name": person.name,
            "title": person.title,
            "photo_initials": person.photo_initials,
            "profile_text": person.profile_text,
            "skills": list(person.skills.values("name", "level", "icon")),
            "experience": list(person.experience.values("period", "role", "company", "summary")),
            "education": list(person.education.values("degree", "institution", "period", "description")),
            "projects": [
                {
                    "title": p.title,
                    "summary": p.summary,
                    "tech": p.tech_list(),
                    "github": p.github,
                    "demo": p.demo,
                    "image": p.image,
                }
                for p in person.projects.all()
            ],
            "contact_action": "#",
        }
    return render(request, "cv/cv.html", context)

def download_cv(request):
    # Create a PDF buffer
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, leftMargin=36, rightMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        spaceAfter=10,
        textColor=HexColor('#2c3e50'),
        alignment=0  # Left align
    )

    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        spaceAfter=8,
        textColor=HexColor('#3498db')
    )

    section_style = ParagraphStyle(
        'Section',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=12,
        spaceAfter=6,
        textColor=HexColor('#2c3e50'),
        borderWidth=0,
        borderColor=HexColor('#3498db'),
        borderPadding=0
    )

    normal_style = styles['Normal']
    normal_style.fontName = 'Helvetica'
    normal_style.fontSize = 10
    normal_style.leading = 12

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=normal_style,
        leftIndent=15,
        bulletIndent=5,
        spaceAfter=2
    )

    # CV Data
    cv_data = {
        'personal_info': {
            'name': 'Olivier',
            'title': 'Développeur Full Stack',
            'email': 'olivier@example.com',
            'phone': '+33 6 12 34 56 78',
            'location': 'Paris, France'
        },
        'summary': 'Développeur passionné avec 3 ans d\'expérience en développement web et mobile. Spécialisé dans les technologies Python/Django et JavaScript/React, je crée des applications performantes et évolutives.',
        'experience': [
            {
                'position': 'Développeur Full Stack',
                'company': 'TechCorp',
                'location': 'Paris, France',
                'period': '2021 - Présent',
                'description': 'Développement d\'applications web et mobiles avec Django et React. Gestion de projets complexes et optimisation des performances.',
                'achievements': [
                    'Développement de 5 applications web majeures',
                    'Amélioration des performances de 40%',
                    'Mentorat de 2 développeurs juniors'
                ]
            },
            {
                'position': 'Développeur Junior',
                'company': 'StartupXYZ',
                'location': 'Lyon, France',
                'period': '2020 - 2021',
                'description': 'Maintenance et développement de fonctionnalités pour une plateforme e-commerce. Collaboration avec l\'équipe produit.',
                'achievements': [
                    'Migration vers une nouvelle architecture',
                    'Implémentation de nouvelles fonctionnalités',
                    'Résolution de bugs critiques'
                ]
            }
        ],
        'education': [
            {
                'degree': 'Master en Informatique',
                'school': 'Université Paris-Saclay',
                'period': '2018 - 2020',
                'location': 'Paris, France',
                'description': 'Spécialisation en développement logiciel et intelligence artificielle.'
            },
            {
                'degree': 'Licence en Informatique',
                'school': 'Université Paris-Saclay',
                'period': '2015 - 2018',
                'location': 'Paris, France',
                'description': 'Formation de base en programmation et bases de données.'
            }
        ],
        'skills': {
            'technical': [
                {'name': 'Python', 'level': 90},
                {'name': 'Django', 'level': 85},
                {'name': 'JavaScript', 'level': 80},
                {'name': 'React', 'level': 75},
                {'name': 'HTML/CSS', 'level': 95},
                {'name': 'PostgreSQL', 'level': 70}
            ]
        },
        'projects': [
            {
                'name': 'Portfolio Django',
                'description': 'Site web portfolio personnel développé avec Django, Bootstrap et JavaScript.',
                'technologies': ['Django', 'Python', 'HTML', 'CSS', 'JavaScript', 'Bootstrap']
            },
            {
                'name': 'Application E-commerce',
                'description': 'Plateforme e-commerce complète avec panier, paiement et gestion des commandes.',
                'technologies': ['React', 'Node.js', 'MongoDB', 'Stripe', 'Express']
            },
            {
                'name': 'API RESTful',
                'description': 'API REST pour gestion de données avec authentification JWT et documentation.',
                'technologies': ['Django REST Framework', 'PostgreSQL', 'JWT', 'Swagger']
            }
        ]
    }

    story = []

    # Header with name and title
    story.append(Paragraph(cv_data['personal_info']['name'], title_style))
    story.append(Paragraph(cv_data['personal_info']['title'], subtitle_style))
    story.append(Spacer(1, 12))

    # Contact Info
    contact_info = f"""
    <b>Email:</b> {cv_data['personal_info']['email']}<br/>
    <b>Téléphone:</b> {cv_data['personal_info']['phone']}<br/>
    <b>Localisation:</b> {cv_data['personal_info']['location']}
    """
    story.append(Paragraph(contact_info, normal_style))
    story.append(Spacer(1, 15))

    # Summary
    story.append(Paragraph("À propos", section_style))
    story.append(Paragraph(cv_data['summary'], normal_style))
    story.append(Spacer(1, 15))

    # Two-column layout for the rest
    # Left column: Skills
    left_content = []
    left_content.append(Paragraph("Compétences", section_style))
    for skill in cv_data['skills']['technical']:
        skill_text = f"{skill['name']}: {skill['level']}%"
        left_content.append(Paragraph(skill_text, normal_style))
    left_content.append(Spacer(1, 10))

    # Right column: Experience and Education
    right_content = []

    # Experience
    right_content.append(Paragraph("Expérience Professionnelle", section_style))
    for exp in cv_data['experience']:
        right_content.append(Paragraph(f"<b>{exp['position']}</b>", subtitle_style))
        right_content.append(Paragraph(f"{exp['company']}, {exp['location']} | {exp['period']}", normal_style))
        right_content.append(Paragraph(exp['description'], normal_style))

        # Achievements as bullet points
        if exp['achievements']:
            for achievement in exp['achievements']:
                right_content.append(Paragraph(f"• {achievement}", bullet_style))

        right_content.append(Spacer(1, 10))

    # Education
    right_content.append(Paragraph("Formation", section_style))
    for edu in cv_data['education']:
        right_content.append(Paragraph(f"<b>{edu['degree']}</b>", subtitle_style))
        right_content.append(Paragraph(f"{edu['school']}, {edu['location']} | {edu['period']}", normal_style))
        right_content.append(Paragraph(edu['description'], normal_style))
        right_content.append(Spacer(1, 10))

    # Create table for two columns
    col_widths = [doc.width / 2 - 10, doc.width / 2 - 10]
    table_data = [[left_content, right_content]]
    table = Table(table_data, colWidths=col_widths)
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(table)
    story.append(Spacer(1, 15))

    # Projects section (full width)
    story.append(Paragraph("Projets", section_style))
    for project in cv_data['projects']:
        story.append(Paragraph(f"<b>{project['name']}</b>", subtitle_style))
        story.append(Paragraph(project['description'], normal_style))

        # Technologies
        tech_text = f"<i>Technologies: {', '.join(project['technologies'])}</i>"
        story.append(Paragraph(tech_text, normal_style))
        story.append(Spacer(1, 10))

    # Build PDF
    doc.build(story)

    # Get PDF data
    pdf_data = buffer.getvalue()
    buffer.close()

    # Return PDF response
    response = HttpResponse(pdf_data, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="CV_Olivier.pdf"'
    return response
