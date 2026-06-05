from django.db import models
from django.contrib.auth.models import User


# This model represents a soccer player managed by a coach
class Player(models.Model):
    coach = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="players"
    )
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=50)
    age = models.IntegerField()
    goal = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.position}"


# This model represents one training session for a player
class TrainingSession(models.Model):
    CATEGORY_CHOICES = [
        ("Strength", "Strength"),
        ("Conditioning", "Conditioning"),
        ("Agility", "Agility"),
        ("Recovery", "Recovery"),
    ]

    player = models.ForeignKey(
        Player,
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    title = models.CharField(max_length=100)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )
    duration = models.IntegerField()
    intensity = models.IntegerField()
    notes = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.player.name}"