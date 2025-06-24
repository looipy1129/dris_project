# Looi Pei Yi 24071719
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from Citizens.models import AidRequest, DisasterReport,UserProfile
from Volunteers.models import VolunteerProfile
from .models import VolunteerAssignment, Shelter
from django.contrib.auth.models import User
from django.db.models import Q
from .forms import ShelterForm, UserRoleForm

@login_required
def auth_dash(request):
    aid_requests = AidRequest.objects.all()
    disasters = DisasterReport.objects.all()
    shelters = Shelter.objects.all()
    assignments = VolunteerAssignment.objects.all()
    users = User.objects.filter(is_superuser=False)

    return render(request, 'authority_dashboard.html', {
        'aid_requests': aid_requests,
        'disasters': disasters,
        'shelters': shelters,
        'assignments': assignments,
        'users': users
    })

@login_required
def deactivate_user(request, user_id):
    if request.method == 'POST':
        user = get_object_or_404(User, id=user_id)
        user.is_active = False
        user.save()
    return redirect('authority_dashboard')

@login_required
def activate_user(request, user_id):
    if request.method == 'POST':
        user = get_object_or_404(User, id=user_id)
        user.is_active = True
        user.save()
    return redirect('authority_dashboard')

@login_required
def assign_volunteer(request, aid_id):
    aid_request = get_object_or_404(AidRequest, id=aid_id)
    volunteers = VolunteerProfile.objects.select_related('user').filter(user__userprofile__role='volunteer')

    if request.method == 'POST':
        volunteer_id = request.POST.get('volunteer_id')
        task_description = request.POST.get('task_description')

        volunteer = get_object_or_404(User, id=volunteer_id)

        VolunteerAssignment.objects.create(
            volunteer=volunteer,
            aid_request=aid_request,
            disaster=aid_request.disaster,
            task_description=task_description
        )
        return redirect('authority_dashboard')

    return render(request, 'assign_volunteer.html', {
        'aid_request': aid_request,
        'volunteers': volunteers
    })

@login_required
def add_shelter(request):
    if request.method == 'POST':
        form = ShelterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('authority_dashboard')
    else:
        form = ShelterForm()
    return render(request, 'add_shelter.html', {'form': form})

@login_required
def edit_shelter(request, shelter_id):
    shelter = get_object_or_404(Shelter, id=shelter_id)
    if request.method == 'POST':
        form = ShelterForm(request.POST, instance=shelter)
        if form.is_valid():
            form.save()
            return redirect('authority_dashboard')
    else:
        form = ShelterForm(instance=shelter)
    return render(request, 'edit_shelter.html', {'form': form, 'shelter': shelter})

@login_required
def delete_disaster(request, disaster_id):
    report = get_object_or_404(DisasterReport, id=disaster_id)
    report.delete()
    return redirect('authority_dashboard')

@login_required
def edit_user_role(request, user_id):
    profile = get_object_or_404(UserProfile, user__id=user_id)

    if request.method == 'POST':
        form = UserRoleForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('authority_dashboard')
    else:
        form = UserRoleForm(instance=profile)

    return render(request, 'edit_user_role.html', {'form': form, 'profile': profile})