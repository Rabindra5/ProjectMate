"""Focused activity and upload validation tests."""

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from discovery.models import Category
from projects.models import Project
from .forms import ResourceUploadForm
from .models import ViewedProject


class ActivityTests(TestCase):
    """Verify activity history and resource upload validation."""

    def test_empty_resource_is_rejected(self):
        """Zero-byte files cannot be uploaded."""
        
        form = ResourceUploadForm({"title": "Notes"}, {"file": SimpleUploadedFile("notes.txt", b"")})
        self.assertFalse(form.is_valid())
        self.assertIn("file", form.errors)

    def test_history_shows_only_six_most_recent_projects_as_cards(self):
        """Only the six newest project links appear in styled cards."""
        user = get_user_model().objects.create_user("history-user", password="StrongPassword123!")
        category = Category.objects.create(
            name="History category",
            slug="history-category",
            description="Projects for history tests",
        )
        now = timezone.now()
        projects = []
        for index in range(7):
            project = Project.objects.create(
                owner=user,
                title=f"History project {index}",
                summary="History test project",
                description="A sufficiently long project description for history tests.",
                category=category,
                project_type="course",
            )
            ViewedProject.objects.create(
                user=user,
                project=project,
                last_viewed=now + timedelta(minutes=index),
            )
            projects.append(project)

        self.client.force_login(user)
        response = self.client.get(reverse("activity:history"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Recently viewed projects")
        self.assertContains(response, 'class="card h-100 p-4 text-decoration-none text-reset"')
        for project in projects[1:]:
            self.assertContains(response, f'href="{project.get_absolute_url()}"')
            self.assertContains(response, project.title)
        self.assertNotContains(response, projects[0].title)
        self.assertNotContains(response, "Visits today")
        self.assertEqual(len(response.context["viewed_projects"]), 6)
