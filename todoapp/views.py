from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django import forms
from django.http import HttpResponseRedirect
from django.urls import reverse


# This form creates the input field for a new task
class NewTaskForm(forms.Form):
    task = forms.CharField(label="New Task", max_length=100)


# Home page view
def index(request):

    # If the user has no tasks yet, create an empty list
    if "tasks" not in request.session:
        request.session["tasks"] = []

    return render(request, "todoapp/index.html", {
        "tasks": request.session["tasks"]
    })


# Add task page
def add(request):

    # If the form was submitted
    if request.method == "POST":

        form = NewTaskForm(request.POST)

        # Check if the form is valid
        if form.is_valid():

            task = form.cleaned_data["task"]

            # Save the task in the session
            tasks = request.session.get("tasks", [])
            tasks.append(task)

            request.session["tasks"] = tasks

            # Redirect back to home page
            return HttpResponseRedirect(reverse("todoapp:index"))

    else:

        # Show empty form
        form = NewTaskForm()

    return render(request, "todoapp/add.html", {
        "form": form
    })