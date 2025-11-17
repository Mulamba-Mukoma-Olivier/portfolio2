from django.test import TestCase
from .models import CV, Experience, Education, Certification, Language

class CVModelTest(TestCase):
    def setUp(self):
        self.cv = CV.objects.create(
            name='Test User',
            title='Test Title',
            email='test@example.com',
            phone='123-456-7890',
            location='Test City',
            summary='Test summary'
        )

    def test_cv_creation(self):
        self.assertEqual(self.cv.name, 'Test User')
        self.assertEqual(self.cv.email, 'test@example.com')

    def test_cv_str(self):
        self.assertEqual(str(self.cv), 'Test User')

class ExperienceModelTest(TestCase):
    def setUp(self):
        self.cv = CV.objects.create(
            name='Test User',
            title='Test Title',
            email='test@example.com',
            phone='123-456-7890',
            location='Test City',
            summary='Test summary'
        )
        self.experience = Experience.objects.create(
            cv=self.cv,
            position='Test Position',
            company='Test Company',
            period='2020-2023',
            description='Test description'
        )

    def test_experience_creation(self):
        self.assertEqual(self.experience.position, 'Test Position')
        self.assertEqual(self.experience.company, 'Test Company')

    def test_experience_str(self):
        self.assertEqual(str(self.experience), 'Test Position at Test Company')

class EducationModelTest(TestCase):
    def setUp(self):
        self.cv = CV.objects.create(
            name='Test User',
            title='Test Title',
            email='test@example.com',
            phone='123-456-7890',
            location='Test City',
            summary='Test summary'
        )
        self.education = Education.objects.create(
            cv=self.cv,
            degree='Test Degree',
            school='Test School',
            year='2020'
        )

    def test_education_creation(self):
        self.assertEqual(self.education.degree, 'Test Degree')
        self.assertEqual(self.education.school, 'Test School')

    def test_education_str(self):
        self.assertEqual(str(self.education), 'Test Degree from Test School')

class CertificationModelTest(TestCase):
    def setUp(self):
        self.cv = CV.objects.create(
            name='Test User',
            title='Test Title',
            email='test@example.com',
            phone='123-456-7890',
            location='Test City',
            summary='Test summary'
        )
        self.certification = Certification.objects.create(
            cv=self.cv,
            name='Test Certification',
            issuer='Test Issuer',
            year='2020'
        )

    def test_certification_creation(self):
        self.assertEqual(self.certification.name, 'Test Certification')
        self.assertEqual(self.certification.issuer, 'Test Issuer')

    def test_certification_str(self):
        self.assertEqual(str(self.certification), 'Test Certification')

class LanguageModelTest(TestCase):
    def setUp(self):
        self.cv = CV.objects.create(
            name='Test User',
            title='Test Title',
            email='test@example.com',
            phone='123-456-7890',
            location='Test City',
            summary='Test summary'
        )
        self.language = Language.objects.create(
            cv=self.cv,
            name='English',
            level='Fluent'
        )

    def test_language_creation(self):
        self.assertEqual(self.language.name, 'English')
        self.assertEqual(self.language.level, 'Fluent')

    def test_language_str(self):
        self.assertEqual(str(self.language), 'English - Fluent')
