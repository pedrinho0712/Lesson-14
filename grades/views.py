from django.shortcuts import render
from django import forms
from django.http import JsonResponse
from django.http import HttpResponseRedirect
from django.urls import reverse

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .models import Player, TrainingSession


class PlayerForm(forms.Form):
    name = forms.CharField(label="Player Name", max_length=100)
    position = forms.CharField(label="Position", max_length=50)
    age = forms.IntegerField(label="Age")
    goal = forms.CharField(label="Goal", widget=forms.Textarea)


class TrainingSessionForm(forms.Form):
    player = forms.ModelChoiceField(queryset=Player.objects.all(), label="Player")
    title = forms.CharField(label="Session Title", max_length=100)
    category = forms.ChoiceField(choices=[
        ("Strength", "Strength"),
        ("Conditioning", "Conditioning"),
        ("Agility", "Agility"),
        ("Recovery", "Recovery"),
    ])
    duration = forms.IntegerField(label="Duration (minutes)")
    intensity = forms.IntegerField(label="Intensity (1-10)")
    notes = forms.CharField(widget=forms.Textarea, label="Notes")


class RegisterForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)


class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)


@login_required(login_url="grades:login")
def index(request):
    players = Player.objects.filter(coach=request.user)
    sessions = TrainingSession.objects.filter(player__coach=request.user)

    total_players = players.count()
    total_sessions = sessions.count()

    if total_sessions > 0:
        average_intensity = round(
            sum(session.intensity for session in sessions) / total_sessions,
            1
        )
    else:
        average_intensity = 0

    return render(request, "grades/index.html", {
        "players": players,
        "total_players": total_players,
        "total_sessions": total_sessions,
        "average_intensity": average_intensity
    })


@login_required(login_url="grades:login")
def add_player(request):
    if request.method == "POST":
        form = PlayerForm(request.POST)

        if form.is_valid():
            Player.objects.create(
                coach=request.user,
                name=form.cleaned_data["name"],
                position=form.cleaned_data["position"],
                age=form.cleaned_data["age"],
                goal=form.cleaned_data["goal"]
            )

            return HttpResponseRedirect(reverse("grades:index"))
    else:
        form = PlayerForm()

    return render(request, "grades/add_player.html", {
        "form": form
    })


@login_required(login_url="grades:login")
def add_session(request):
    if request.method == "POST":
        form = TrainingSessionForm(request.POST)

        if form.is_valid():
            TrainingSession.objects.create(
                player=form.cleaned_data["player"],
                title=form.cleaned_data["title"],
                category=form.cleaned_data["category"],
                duration=form.cleaned_data["duration"],
                intensity=form.cleaned_data["intensity"],
                notes=form.cleaned_data["notes"]
            )

            return HttpResponseRedirect(reverse("grades:index"))
    else:
        form = TrainingSessionForm()

    return render(request, "grades/add_session.html", {
        "form": form
    })


@login_required(login_url="grades:login")
def player_detail(request, player_id):
    player = Player.objects.get(id=player_id, coach=request.user)

    sessions = TrainingSession.objects.filter(player=player)

    return render(request, "grades/player_detail.html", {
        "player": player,
        "sessions": sessions
    })


@login_required(login_url="grades:login")
def sessions_api(request):
    sessions = list(
        TrainingSession.objects.filter(
            player__coach=request.user
        ).values(
            "title",
            "category",
            "duration",
            "intensity",
            "notes"
        )
    )

    return JsonResponse({
        "sessions": sessions
    })


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"]
            )

            login(request, user)

            return HttpResponseRedirect(reverse("grades:index"))
    else:
        form = RegisterForm()

    return render(request, "grades/register.html", {
        "form": form
    })

# API endpoint that returns session counts by category
@login_required(login_url="grades:login")
def chart_data(request):

    categories = [
        "Strength",
        "Conditioning",
        "Agility",
        "Recovery"
    ]

    data = []

    for category in categories:

        count = TrainingSession.objects.filter(
            player__coach=request.user,
            category=category
        ).count()

        data.append(count)

    return JsonResponse({
        "labels": categories,
        "data": data
    })

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"]
            )

            if user is not None:
                login(request, user)
                return HttpResponseRedirect(reverse("grades:index"))
    else:
        form = LoginForm()

    return render(request, "grades/login.html", {
        "form": form
    })


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("grades:login"))