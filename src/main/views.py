from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import EventForm
from .models import Event
from .event_list import EventLinkedList
from users.models import Organization

def home(request):
    return render(request, 'home.html')

@login_required
def landing(request):
    return render(request, 'landing.html')

def organizations(request):
    # get only root-level orgs (level = 1)
    roots = Organization.objects.filter(level=1)

    return render(request, "organizations.html", {"roots": roots})

#ADDED
# our global linked list
event_list = EventLinkedList()

@login_required
def create_event(request):
    if not request.user.is_organization:
        return render(request, "not_allowed.html")

    form = EventForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        event = form.save(commit=False)
        event.posted_by = request.user.organization
        event.save()

        # ADD TO LINKED LIST
        event_list.add_event(
            event.title,
            event.date,
            event.time,
            event.description,
            event.posted_by.name
        )

        return redirect('event_list')

    return render(request, 'create_event.html', {"form": form})


def list_events(request):
    events = event_list.get_all_events()
    return render(request, "events.html", {"events": events})
