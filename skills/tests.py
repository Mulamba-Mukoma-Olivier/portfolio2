from django.test import TestCase
from .models import Skill

class SkillModelTest(TestCase):
    def setUp(self):
        self.skill = Skill.objects.create(
            name='Python',
            icon='fab fa-python',
            level=90,
            category='Programming Language',
            description='Python is a high-level programming language.',
            experience_years='3+ years',
            projects_count='10+ projects',
            key_features=['Easy to learn', 'Versatile'],
            use_cases=['Web development', 'Data analysis'],
            certifications=['Python Certification'],
            related_skills=['Django', 'Flask']
        )

    def test_skill_creation(self):
        self.assertEqual(self.skill.name, 'Python')
        self.assertEqual(self.skill.level, 90)

    def test_skill_str(self):
        self.assertEqual(str(self.skill), 'Python')

    def test_skill_key_features(self):
        self.assertIn('Easy to learn', self.skill.key_features)
        self.assertIn('Versatile', self.skill.key_features)

    def test_skill_use_cases(self):
        self.assertIn('Web development', self.skill.use_cases)
        self.assertIn('Data analysis', self.skill.use_cases)
