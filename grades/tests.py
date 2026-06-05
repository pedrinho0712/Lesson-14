import json

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from .models import Player, TrainingSession


# Tests for the Player and TrainingSession models
class ModelTests(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="coach",
            password="testpass123"
        )

        self.player = Player.objects.create(
            coach=self.user,
            name="Pedro",
            position="Midfielder",
            age=19,
            goal="Improve conditioning"
        )

        self.session = TrainingSession.objects.create(
            player=self.player,
            title="Strength Workout",
            category="Strength",
            duration=60,
            intensity=8,
            notes="Gym session"
        )


    # Test that a player is saved correctly
    def test_player_fields(self):

        self.assertEqual(self.player.name, "Pedro")

        self.assertEqual(self.player.position, "Midfielder")


    # Test the Player __str__ method
    def test_player_string_method(self):

        self.assertEqual(
            str(self.player),
            "Pedro - Midfielder"
        )


    # Test the ForeignKey relationship between Player and TrainingSession
    def test_training_session_relationship(self):

        self.assertEqual(
            self.session.player.name,
            "Pedro"
        )


# Tests for views and authentication behavior
class ViewTests(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="coach",
            password="testpass123"
        )

        self.player = Player.objects.create(
            coach=self.user,
            name="Pedro",
            position="Midfielder",
            age=19,
            goal="Improve conditioning"
        )

        TrainingSession.objects.create(
            player=self.player,
            title="Agility Drills",
            category="Agility",
            duration=45,
            intensity=7,
            notes="Cone drills"
        )


    # Unauthenticated users should be redirected to login
    def test_home_requires_login(self):

        response = self.client.get(
            reverse("grades:index")
        )

        self.assertEqual(
            response.status_code,
            302
        )


    # Logged-in users should be able to view the dashboard
    def test_home_logged_in_status_code(self):

        self.client.login(
            username="coach",
            password="testpass123"
        )

        response = self.client.get(
            reverse("grades:index")
        )

        self.assertEqual(
            response.status_code,
            200
        )


    # API should return JSON data with labels and data keys
    def test_chart_data_api_shape(self):

        self.client.login(
            username="coach",
            password="testpass123"
        )

        response = self.client.get(
            reverse("grades:chart_data")
        )

        self.assertEqual(
            response.status_code,
            200
        )

        data = json.loads(response.content)

        self.assertIn("labels", data)

        self.assertIn("data", data)


    # Sessions API should return a sessions list
    def test_sessions_api_returns_sessions(self):

        self.client.login(
            username="coach",
            password="testpass123"
        )

        response = self.client.get(
            reverse("grades:sessions_api")
        )

        self.assertEqual(
            response.status_code,
            200
        )

        data = json.loads(response.content)

        self.assertIn("sessions", data)
        