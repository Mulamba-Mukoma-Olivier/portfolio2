from django.shortcuts import render, redirect, get_object_or_404
from pages.models import Page
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, Table, TableStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from io import BytesIO
from .models import CV, Experience, Education, Certification, Language, Contact
from .forms import CVForm, ExperienceForm, EducationForm, CertificationForm, LanguageForm, ContactForm
from django.contrib import messages
from django.core.mail import send_mail, EmailMessage
from django.conf import settings
from django.template.loader import render_to_string
from django.contrib.auth.decorators import login_required
from projects.models import Project
from skills.models import Skill
from django.db.models import Count
from datetime import datetime, timedelta
from django.utils import timezone

def home(request):
    # Get statistics for the home page
    context = {}
    
    try:
        # Count projects
        context['total_projects'] = Project.objects.count()
    except:
        context['total_projects'] = 0
    
    try:
        # Count skills
        context['total_skills'] = Skill.objects.count()
    except:
        context['total_skills'] = 0
    
    try:
        # Get recent projects (3 latest)
        context['recent_projects'] = Project.objects.all().order_by('-id')[:3]
    except:
        context['recent_projects'] = []
    
    try:
        # Get featured skills
        context['featured_skills'] = Skill.objects.all().order_by('-level')[:6]
    except:
        context['featured_skills'] = []
    
    try:
        # Check if CV exists
        context['has_cv'] = CV.objects.exists()
        if context['has_cv']:
            cv = CV.objects.first()
            context['cv_name'] = cv.name
            context['cv_title'] = cv.title
    except:
        context['has_cv'] = False
    
    return render(request, 'main/home.html', context)

@login_required
def dashboard(request):
    # Statistiques générales
    total_projects = Project.objects.count()
    total_skills = Skill.objects.count()
    total_messages = Contact.objects.count()
    unread_messages = Contact.objects.filter(is_read=False).count()
    
    # Messages récents
    recent_messages = Contact.objects.all()[:5]
    
    # Projets récents
    recent_projects = Project.objects.all().order_by('-id')[:5]
    
    # Compétences par catégorie
    skills_by_category = Skill.objects.values('category').annotate(count=Count('id'))
    
    # Messages des 7 derniers jours
    seven_days_ago = timezone.now() - timedelta(days=7)
    messages_last_week = Contact.objects.filter(created_at__gte=seven_days_ago).count()
    
    # CV disponible
    cv_exists = CV.objects.exists()
    cv_count = CV.objects.count()
    
    context = {
        'total_projects': total_projects,
        'total_skills': total_skills,
        'total_messages': total_messages,
        'unread_messages': unread_messages,
        'recent_messages': recent_messages,
        'recent_projects': recent_projects,
        'skills_by_category': skills_by_category,
        'messages_last_week': messages_last_week,
        'cv_exists': cv_exists,
        'cv_count': cv_count,
    }
    
    return render(request, 'main/dashboard.html', context)

def about(request):
    try:
        page = Page.objects.get(slug='about', is_published=True)
    except Page.DoesNotExist:
        page = None
    return render(request, 'main/about.html', {'page': page})

def cv(request):
    # Try to get CV from database first
    try:
        cv_obj = CV.objects.first()
        if cv_obj:
            cv_data = {
                'id': cv_obj.id,
                'personal_info': {
                    'name': cv_obj.name,
                    'title': cv_obj.title,
                    'email': cv_obj.email,
                    'phone': cv_obj.phone,
                    'location': cv_obj.location
                },
                'summary': cv_obj.summary,
                'experience': [],
                'education': [],
                'certifications': [],
                'languages': [],
                'skills': {'technical': []}
            }
            
            # Get related experiences
            for exp in cv_obj.experiences.all():
                cv_data['experience'].append({
                    'id': exp.id,
                    'position': exp.position,
                    'company': exp.company,
                    'period': exp.period,
                    'description': exp.description,
                    'location': '',
                    'achievements': []
                })
            
            # Get related education
            for edu in cv_obj.educations.all():
                cv_data['education'].append({
                    'id': edu.id,
                    'degree': edu.degree,
                    'school': edu.school,
                    'period': edu.year,
                    'location': '',
                    'description': ''
                })
            
            # Get certifications
            for cert in cv_obj.certifications.all():
                cv_data['certifications'].append({
                    'id': cert.id,
                    'name': cert.name,
                    'issuer': cert.issuer,
                    'year': cert.year
                })
            
            # Get languages
            for lang in cv_obj.languages.all():
                cv_data['languages'].append({
                    'id': lang.id,
                    'name': lang.name,
                    'level': lang.level
                })
                
            return render(request, 'main/cv.html', {'cv': cv_data})
    except:
        pass
    
    # Fallback to default data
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
    return render(request, 'main/cv.html', {'cv': cv_data})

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

    # Get CV Data from database
    cv_data = {
        'personal_info': {
            'name': 'Olivier',
            'title': 'Développeur Full Stack',
            'email': 'olivier@example.com',
            'phone': '+33 6 12 34 56 78',
            'location': 'Paris, France'
        },
        'summary': 'Développeur passionné avec 3 ans d\'expérience en développement web et mobile.',
        'experience': [],
        'education': [],
        'skills': {'technical': []},
        'projects': []
    }
    
    # Try to get CV from database
    try:
        cv_obj = CV.objects.first()
        if cv_obj:
            cv_data['personal_info'] = {
                'name': cv_obj.name,
                'title': cv_obj.title,
                'email': cv_obj.email,
                'phone': cv_obj.phone,
                'location': cv_obj.location
            }
            cv_data['summary'] = cv_obj.summary
            
            # Get experiences
            for exp in cv_obj.experiences.all():
                cv_data['experience'].append({
                    'position': exp.position,
                    'company': exp.company,
                    'location': '',
                    'period': exp.period,
                    'description': exp.description,
                    'achievements': []
                })
            
            # Get education
            for edu in cv_obj.educations.all():
                cv_data['education'].append({
                    'degree': edu.degree,
                    'school': edu.school,
                    'period': edu.year,
                    'location': '',
                    'description': ''
                })
            
            # Get certifications as part of education
            for cert in cv_obj.certifications.all():
                cv_data['education'].append({
                    'degree': cert.name,
                    'school': cert.issuer,
                    'period': cert.year,
                    'location': '',
                    'description': 'Certification'
                })
    except:
        pass
    
    # Get skills from Skill model
    try:
        skills = Skill.objects.all()
        for skill in skills:
            cv_data['skills']['technical'].append({
                'name': skill.name,
                'level': skill.level
            })
    except:
        # Fallback skills if Skill model is empty
        cv_data['skills']['technical'] = [
            {'name': 'Python', 'level': 90},
            {'name': 'Django', 'level': 85},
            {'name': 'JavaScript', 'level': 80}
        ]
    
    # Get projects from Project model
    try:
        projects = Project.objects.all()[:5]  # Limit to 5 projects
        for project in projects:
            cv_data['projects'].append({
                'name': project.title,
                'description': project.description,
                'technologies': project.technologies if isinstance(project.technologies, list) else []
            })
    except:
        pass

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

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Sauvegarder le message
            contact = form.save()
            
            # Préparer l'email
            subject = f"Nouveau message de contact: {contact.subject}"
            
            # Message en HTML
            html_message = f"""
            <html>
                <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                    <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                        <h2 style="color: #0d6efd; border-bottom: 2px solid #0d6efd; padding-bottom: 10px;">
                            Nouveau message de contact
                        </h2>
                        
                        <div style="background-color: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0;">
                            <p style="margin: 5px 0;"><strong>De:</strong> {contact.name}</p>
                            <p style="margin: 5px 0;"><strong>Email:</strong> <a href="mailto:{contact.email}">{contact.email}</a></p>
                            <p style="margin: 5px 0;"><strong>Sujet:</strong> {contact.subject}</p>
                            <p style="margin: 5px 0;"><strong>Date:</strong> {contact.created_at.strftime('%d/%m/%Y %H:%M')}</p>
                        </div>
                        
                        <div style="background-color: #ffffff; padding: 15px; border-left: 4px solid #0d6efd; margin: 20px 0;">
                            <h3 style="color: #0d6efd; margin-top: 0;">Message:</h3>
                            <p style="white-space: pre-line;">{contact.message}</p>
                        </div>
                        
                        <div style="margin-top: 20px; padding-top: 20px; border-top: 1px solid #ddd; text-align: center; color: #6c757d;">
                            <p style="margin: 5px 0; font-size: 12px;">Ce message a été envoyé depuis votre portfolio</p>
                        </div>
                    </div>
                </body>
            </html>
            """
            
            # Message en texte brut (fallback)
            plain_message = f"""
Nouveau message de contact

De: {contact.name}
Email: {contact.email}
Sujet: {contact.subject}
Date: {contact.created_at.strftime('%d/%m/%Y %H:%M')}

Message:
{contact.message}

---
Ce message a été envoyé depuis votre portfolio
            """
            
            try:
                # Envoyer l'email principal
                email = EmailMessage(
                    subject=subject,
                    body=html_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[settings.ADMIN_EMAIL],
                    reply_to=[contact.email]
                )
                email.content_subtype = "html"
                email.send(fail_silently=False)
                
                # Email de confirmation à l'expéditeur
                confirmation_subject = "Confirmation de réception de votre message"
                confirmation_html = f"""
                <html>
                    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                        <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                            <h2 style="color: #0d6efd;">Merci pour votre message !</h2>
                            
                            <p>Bonjour {contact.name},</p>
                            
                            <p>Nous avons bien reçu votre message et nous vous en remercions. Nous vous répondrons dans les plus brefs délais.</p>
                            
                            <div style="background-color: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0;">
                                <p style="margin: 5px 0;"><strong>Récapitulatif de votre message:</strong></p>
                                <p style="margin: 5px 0;"><strong>Sujet:</strong> {contact.subject}</p>
                                <p style="margin: 5px 0;"><strong>Message:</strong></p>
                                <p style="white-space: pre-line; color: #6c757d;">{contact.message}</p>
                            </div>
                            
                            <p>Cordialement,<br>L'équipe Portfolio</p>
                        </div>
                    </body>
                </html>
                """
                
                confirmation_email = EmailMessage(
                    subject=confirmation_subject,
                    body=confirmation_html,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[contact.email]
                )
                confirmation_email.content_subtype = "html"
                confirmation_email.send(fail_silently=True)
                
                messages.success(request, '✅ Votre message a été envoyé avec succès ! Nous vous répondrons bientôt.')
                
            except Exception as e:
                # En mode console, les emails sont affichés dans le terminal
                # Le message est quand même enregistré en base de données
                messages.warning(request, f'✅ Votre message a été enregistré ! (Mode développement : l\'email s\'affiche dans la console du serveur)')
                print(f"⚠️  Email en mode développement - Erreur ignorée: {e}")
            
            return redirect('contact')
        else:
            messages.error(request, '❌ Erreur dans le formulaire. Veuillez vérifier les champs.')
    else:
        form = ContactForm()
    
    return render(request, 'main/contact.html', {'form': form})

# CV Management Views
def cv_create(request):
    if request.method == 'POST':
        form = CVForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'CV créé avec succès!')
            return redirect('cv')
    else:
        form = CVForm()
    return render(request, 'main/cv_form.html', {'form': form, 'action': 'Créer'})

def cv_edit(request, cv_id):
    cv = get_object_or_404(CV, id=cv_id)
    if request.method == 'POST':
        form = CVForm(request.POST, request.FILES, instance=cv)
        if form.is_valid():
            form.save()
            messages.success(request, 'CV mis à jour avec succès!')
            return redirect('cv')
    else:
        form = CVForm(instance=cv)
    return render(request, 'main/cv_form.html', {'form': form, 'action': 'Modifier', 'cv': cv})

# Experience Management Views
def experience_create(request, cv_id):
    cv = get_object_or_404(CV, id=cv_id)
    if request.method == 'POST':
        form = ExperienceForm(request.POST)
        if form.is_valid():
            experience = form.save(commit=False)
            experience.cv = cv
            experience.save()
            messages.success(request, 'Expérience ajoutée avec succès!')
            return redirect('cv')
    else:
        form = ExperienceForm()
    return render(request, 'main/experience_form.html', {'form': form, 'cv': cv})

def experience_edit(request, experience_id):
    experience = get_object_or_404(Experience, id=experience_id)
    if request.method == 'POST':
        form = ExperienceForm(request.POST, instance=experience)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expérience mise à jour avec succès!')
            return redirect('cv')
    else:
        form = ExperienceForm(instance=experience)
    return render(request, 'main/experience_form.html', {'form': form, 'experience': experience})

# Education Management Views
def education_create(request, cv_id):
    cv = get_object_or_404(CV, id=cv_id)
    if request.method == 'POST':
        form = EducationForm(request.POST)
        if form.is_valid():
            education = form.save(commit=False)
            education.cv = cv
            education.save()
            messages.success(request, 'Formation ajoutée avec succès!')
            return redirect('cv')
    else:
        form = EducationForm()
    return render(request, 'main/education_form.html', {'form': form, 'cv': cv})

def education_edit(request, education_id):
    education = get_object_or_404(Education, id=education_id)
    if request.method == 'POST':
        form = EducationForm(request.POST, instance=education)
        if form.is_valid():
            form.save()
            messages.success(request, 'Formation mise à jour avec succès!')
            return redirect('cv')
    else:
        form = EducationForm(instance=education)
    return render(request, 'main/education_form.html', {'form': form, 'education': education})

# Certification Management Views
def certification_create(request, cv_id):
    cv = get_object_or_404(CV, id=cv_id)
    if request.method == 'POST':
        form = CertificationForm(request.POST)
        if form.is_valid():
            certification = form.save(commit=False)
            certification.cv = cv
            certification.save()
            messages.success(request, 'Certification ajoutée avec succès!')
            return redirect('cv')
    else:
        form = CertificationForm()
    return render(request, 'main/certification_form.html', {'form': form, 'cv': cv})

def certification_edit(request, certification_id):
    certification = get_object_or_404(Certification, id=certification_id)
    if request.method == 'POST':
        form = CertificationForm(request.POST, instance=certification)
        if form.is_valid():
            form.save()
            messages.success(request, 'Certification mise à jour avec succès!')
            return redirect('cv')
    else:
        form = CertificationForm(instance=certification)
    return render(request, 'main/certification_form.html', {'form': form, 'certification': certification})

# Language Management Views
def language_create(request, cv_id):
    cv = get_object_or_404(CV, id=cv_id)
    if request.method == 'POST':
        form = LanguageForm(request.POST)
        if form.is_valid():
            language = form.save(commit=False)
            language.cv = cv
            language.save()
            messages.success(request, 'Langue ajoutée avec succès!')
            return redirect('cv')
    else:
        form = LanguageForm()
    return render(request, 'main/language_form.html', {'form': form, 'cv': cv})

def language_edit(request, language_id):
    language = get_object_or_404(Language, id=language_id)
    if request.method == 'POST':
        form = LanguageForm(request.POST, instance=language)
        if form.is_valid():
            form.save()
            messages.success(request, 'Langue mise à jour avec succès!')
            return redirect('cv')
    else:
        form = LanguageForm(instance=language)
    return render(request, 'main/language_form.html', {'form': form, 'language': language})
