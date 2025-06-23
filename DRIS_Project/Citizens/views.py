# Looi Pei Yi 24071719
from django.views import generic
from .models import DisasterReport,AidRequest
from .forms import UserForm,UserProfileForm,DisasterReportForm,AidRequestForm
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,mixins
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User

def register(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        profile_form = UserProfileForm(request.POST)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            try:
                validate_password(user.password)
            except ValidationError as e:
                user_form.add_error('password', e)
            else:
                user.set_password(user.password)
                user.save()

                profile = profile_form.save(commit=False)
                profile.user = user
                profile.save()

                return redirect('/login')
    else:
        user_form = UserForm()
        profile_form = UserProfileForm()

    return render(request, 'register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })

def custom_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        # First, check if user with that username exists
        try:
            user_obj = User.objects.get(username=username)
        except User.DoesNotExist:
            user_obj = None

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_active:
                login(request, user)

                # Get user role from UserProfile
                role = user.userprofile.role

                # Redirect based on role
                if role == 'citizen':
                    return redirect('citizen_dashboard')
                elif role == 'volunteer':
                    return redirect('volunteer_dashboard')
                elif role == 'authority':
                    return redirect('authority_dashboard')
            else:
                return render(request, 'login.html', {
                    'error': 'Your account has been deactivated. Please contact the administrator.'
                })
        else:
            # If user exists but failed auth, check if account is inactive
            if user_obj and not user_obj.is_active:
                return render(request, 'login.html', {
                    'error': 'Your account has been deactivated. Please contact the administrator.'
                })
            return render(request, 'login.html', {
                'error': 'Invalid username or password.'
            })

    return render(request, 'login.html')

@login_required
def citizen_dash(request):
    disasters = DisasterReport.objects.all()
    aid_requests = AidRequest.objects.all()

    disaster_type = request.GET.get('disaster_type')
    aid_type = request.GET.get('aid_type')

    if disaster_type:
        disasters = disasters.filter(disaster_type=disaster_type)

    if aid_type:
        aid_requests = aid_requests.filter(aid_type=aid_type)

    return render(request, 'citizen_dashboard.html', {
        'disasters': disasters,
        'aid': aid_requests
    })


@login_required
def report_disaster(request):
    if request.method == 'POST':
        form = DisasterReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.save()
            return redirect('citizen_dashboard')
    else:
        form = DisasterReportForm()
    return render(request, 'report_disaster.html', {'form': form})

@login_required
def request_aid(request):
    if request.method == 'POST':
        form = AidRequestForm(request.POST)
        if form.is_valid():
            aid = form.save(commit=False)
            aid.user = request.user
            aid.save()
            return redirect('citizen_dashboard')
    else:
        form = AidRequestForm()
    return render(request, 'request_aid.html', {'form': form})
