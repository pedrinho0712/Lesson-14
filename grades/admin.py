from django.contrib import admin

from .models import Player, TrainingSession


# Register Player model
admin.site.register(Player)

# Register TrainingSession model
admin.site.register(TrainingSession)