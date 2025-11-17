from django.test import TestCase
from .models import Project

class ProjectModelTest(TestCase):
    def setUp(self):
        self.project = Project.objects.create(
            title='Test Project',
            description='Test description',
            image='https://example.com/image.jpg',
            technologies=['Python', 'Django'],
            features=['Feature 1', 'Feature 2'],
            github_url='https://github.com/test/project',
            demo_url='https://demo.example.com',
            status='Completed',
            full_description='Full test description',
            challenges=['Challenge 1'],
            learnings=['Learning 1']
        )

    def test_project_creation(self):
        self.assertEqual(self.project.title, 'Test Project')
        self.assertEqual(self.project.status, 'Completed')

    def test_project_str(self):
        self.assertEqual(str(self.project), 'Test Project')

    def test_project_technologies(self):
        self.assertIn('Python', self.project.technologies)
        self.assertIn('Django', self.project.technologies)

    def test_project_features(self):
        self.assertIn('Feature 1', self.project.features)
        self.assertIn('Feature 2', self.project.features)
