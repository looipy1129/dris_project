# Looi Pei Yi 24071719
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import VolunteerProfileForm
from .models import VolunteerProfile
from Authorities.models import VolunteerAssignment
from django.http import HttpResponseForbidden

@login_required
def complete_task(request, task_id):
    task = get_object_or_404(VolunteerAssignment, id=task_id)

    # Only the assigned volunteer can update the task
    if task.volunteer != request.user:
        return HttpResponseForbidden("You are not authorized to update this task.")

    if request.method == 'POST':
        task.status = 'Completed'
        task.save()

        if task.aid_request:
            task.aid_request.status = 'Completed'
            task.aid_request.save()

        return redirect('volunteer_dashboard')

@login_required
def volunteer_dash(request):
    try:
        assignments = VolunteerAssignment.objects.filter(volunteer=request.user)
        profile = VolunteerProfile.objects.get(user=request.user)
    except VolunteerProfile.DoesNotExist:
        profile = None

    return render(request, 'volunteer_dashboard.html', {'profile': profile,'assignments': assignments})

@login_required
def register_availability(request):
    try:
        profile = VolunteerProfile.objects.get(user=request.user)
    except VolunteerProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':
        form = VolunteerProfileForm(request.POST, instance=profile)
        if form.is_valid():
            volunteer = form.save(commit=False)
            volunteer.user = request.user
            volunteer.save()
            return redirect('volunteer_dashboard')
    else:
        form = VolunteerProfileForm(instance=profile)

    return render(request, 'register_availability.html', {'form': form})

