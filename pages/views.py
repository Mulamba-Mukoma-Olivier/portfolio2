from django.shortcuts import render
from .models import Page

def home(request):
    return render(request, 'pages/home.html')

def about(request):
    try:
        page = Page.objects.get(slug='about', is_published=True)
    except Page.DoesNotExist:
        # Fallback to default content if page doesn't exist
        page = None
    return render(request, 'main/about.html', {'page': page})

def contact(request):
    return render(request, 'pages/contact.html')

def cv(request):
    cv_data = {
        'personal_info': {
            'name': 'Votre Nom',
            'title': 'Développeur Full Stack',
            'email': 'votre.email@example.com',
            'phone': '+33 6 XX XX XX XX',
            'location': 'Paris, France',
            'linkedin': 'https://linkedin.com/in/votreprofil',
            'github': 'https://github.com/votreusername',
            'website': 'https://votresite.com'
        },
        'summary': 'Développeur passionné avec plus de 5 ans d\'expérience dans le développement web full-stack. Spécialisé dans Django, React et les technologies modernes. Passionné par la création d\'applications web performantes et user-friendly.',
        'experience': [
            {
                'position': 'Développeur Full Stack Senior',
                'company': 'Tech Company SA',
                'period': '2022 - Présent',
                'location': 'Paris',
                'description': 'Développement et maintenance d\'applications web complexes. Leadership technique d\'une équipe de 4 développeurs.',
                'achievements': [
                    'Migration d\'une architecture monolithique vers microservices',
                    'Amélioration des performances de 40%',
                    'Implémentation de CI/CD pipelines'
                ]
            },
            {
                'position': 'Développeur Backend',
                'company': 'Startup Innovante',
                'period': '2020 - 2022',
                'location': 'Lyon',
                'description': 'Développement d\'APIs REST avec Django REST Framework. Travail en méthodologie Agile.',
                'achievements': [
                    'Développement de 15+ APIs',
                    'Réduction des temps de réponse de 60%',
                    'Mentorat de développeurs juniors'
                ]
            },
            {
                'position': 'Développeur Web Junior',
                'company': 'Agence Digitale',
                'period': '2019 - 2020',
                'location': 'Marseille',
                'description': 'Développement de sites web responsive et optimisation SEO.',
                'achievements': [
                    'Création de 20+ sites web',
                    'Amélioration du score SEO moyen de 35%',
                    'Formation en React et Node.js'
                ]
            }
        ],
        'education': [
            {
                'degree': 'Master en Informatique',
                'school': 'Université de Technologie',
                'period': '2017 - 2019',
                'location': 'Paris',
                'description': 'Spécialisation en développement logiciel et intelligence artificielle.'
            },
            {
                'degree': 'Licence en Informatique',
                'school': 'Université de Technologie',
                'period': '2014 - 2017',
                'location': 'Paris',
                'description': 'Bases solides en programmation et algorithmique.'
            }
        ],
        'skills': {
            'technical': [
                {'name': 'Python', 'level': 95},
                {'name': 'Django', 'level': 90},
                {'name': 'JavaScript', 'level': 85},
                {'name': 'React', 'level': 80},
                {'name': 'PostgreSQL', 'level': 85},
                {'name': 'Docker', 'level': 75},
                {'name': 'AWS', 'level': 70},
                {'name': 'Git', 'level': 90}
            ],
            'soft': [
                'Travail d\'équipe',
                'Communication',
                'Résolution de problèmes',
                'Apprentissage continu',
                'Leadership',
                'Adaptabilité'
            ]
        },
        'certifications': [
            {
                'name': 'AWS Certified Solutions Architect',
                'issuer': 'Amazon Web Services',
                'date': '2023',
                'url': '#'
            },
            {
                'name': 'Django Certified Developer',
                'issuer': 'Django Software Foundation',
                'date': '2022',
                'url': '#'
            }
        ],
        'languages': [
            {'name': 'Français', 'level': 'Langue maternelle'},
            {'name': 'Anglais', 'level': 'Courant (C1)'},
            {'name': 'Espagnol', 'level': 'Intermédiaire (B2)'}
        ],
        'projects': [
            {
                'name': 'Application E-commerce',
                'description': 'Plateforme complète avec panier, paiement et gestion des stocks',
                'technologies': ['Django', 'React', 'PostgreSQL'],
                'url': '#'
            },
            {
                'name': 'App Mobile de Gestion',
                'description': 'Application mobile pour la gestion des tâches quotidiennes',
                'technologies': ['React Native', 'Firebase'],
                'url': '#'
            }
        ]
    }
    return render(request, 'pages/cv.html', {'cv': cv_data})
