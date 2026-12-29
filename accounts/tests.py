import pytest
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


@pytest.mark.django_db
def test_create_user_stores_hashed_password(django_user_model):
    raw_password = "TestPassword123!"

    user = django_user_model.objects.create_user(
        username="testuser",
        password=raw_password,
    )

    user.refresh_from_db()

    assert user.password != raw_password
    assert user.check_password(raw_password)


def test_anonymous_visitor_redirected_to_admin_login(client):
    response = client.get("/admin/")

    assert response.status_code == 200
    assert response.url == "/admin/login/?next=/admin/"


class AdminAccessTests(TestCase):
    def test_superuser_can_access_user_list(self):
        User = get_user_model()

        admin_user = User.objects.create_superuser(
            username="testadmin",
            email="testadmin@example.com",
            password="TestPassword123!",
        )

        self.client.force_login(admin_user)

        url = reverse("admin:accounts_user_changelist")
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "testadmin")
