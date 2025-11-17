from django.test import TestCase
from django.urls import reverse
from .models import Person, Skill

class CVViewTests(TestCase):
    def setUp(self):
        self.person = Person.objects.create(
            name="Olivier Test",
            title="Développeur",
            photo_initials="OT",
            profile_text="Texte de profil de test."
        )
        Skill.objects.create(person=self.person, name="HTML / CSS", level=90, icon="💻")

    def test_cv_page_status_and_content(self):
        url = reverse("cv:cv")
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Olivier Test")
        self.assertContains(resp, "HTML / CSS")
