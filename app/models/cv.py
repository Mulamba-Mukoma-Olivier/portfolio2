from dataclasses import dataclass, asdict
from typing import List

@dataclass
class Skill:
    name: str
    level: int  # pourcentage 0-100
    icon: str = "⚡"

@dataclass
class Experience:
    period: str
    role: str
    company: str
    summary: str
    points: List[str] | None = None

@dataclass
class Education:
    degree: str
    institution: str
    period: str
    description: str | None = None

@dataclass
class Project:
    title: str
    summary: str
    tech: List[str]
    github: str | None = None
    demo: str | None = None
    image: str | None = None

def get_cv_data() -> dict:
    # Exemple de données ; remplacez par vos vraies données ou source
    skills = [
        Skill(name="HTML / CSS", level=90, icon="💻"),
        Skill(name="React", level=80, icon="⚛️"),
        Skill(name="TypeScript", level=75, icon="🧭"),
    ]
    experience = [
        Experience(
            period="2022 — Présent",
            role="Senior Front‑end Developer",
            company="Entreprise XYZ",
            summary="Conception d'UI réactives et optimisation des performances.",
            points=["Lead technique sur la refonte", "Tests et accessibilité"]
        ),
        Experience(
            period="2019 — 2022",
            role="Front‑end Developer",
            company="Startup ABC",
            summary="Développement de composants réutilisables et design system.",
            points=["Création d'un design system", "Intégration CI/CD"]
        ),
    ]
    education = [
        Education(degree="Master Informatique", institution="Université Exemple", period="2016 — 2018", description="Spécialisation développement web et UX.")
    ]
    projects = [
        Project(title="Interface Admin", summary="Interface d'administration avec composants réutilisables.", tech=["React","TypeScript"], github="#", demo="#")
    ]

    return {
        "name": "Olivier Lastname",
        "title": "Développeur Front‑end — UI / UX",
        "photo_initials": "OL",
        "profile_text": "Passionné par la création d'interfaces propres et performantes.",
        "skills": [asdict(s) for s in skills],
        "experience": [asdict(e) for e in experience],
        "education": [asdict(ed) for ed in education],
        "projects": [asdict(p) for p in projects],
        "contact_intro": "Envoyez‑moi un message pour discuter d'un projet.",
        "contact_action": "#"
    }
