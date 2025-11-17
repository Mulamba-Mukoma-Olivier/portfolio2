from django.test import TestCase
from .models import Page

class PageModelTest(TestCase):
    def setUp(self):
        self.page = Page.objects.create(
            title='Test Page',
            slug='test-page',
            content='This is a test page content.',
            is_published=True
        )

    def test_page_creation(self):
        self.assertEqual(self.page.title, 'Test Page')
        self.assertEqual(self.page.slug, 'test-page')
        self.assertTrue(self.page.is_published)

    def test_page_str(self):
        self.assertEqual(str(self.page), 'Test Page')

    def test_page_unpublished(self):
        unpublished_page = Page.objects.create(
            title='Unpublished Page',
            slug='unpublished-page',
            content='This page is not published.',
            is_published=False
        )
        self.assertFalse(unpublished_page.is_published)
