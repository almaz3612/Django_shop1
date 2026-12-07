from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from accounts.forms import RegistrationForm, ProfileForm


# Create your views here.


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            return redirect('login')
    else:
            form = RegistrationForm()

    return render (request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, 'Данные успешно сохранены.')
            return redirect('profile')
    else:
        form = ProfileForm(instance=request.user)

    return render(
        request,
        'accounts/profile.html',
        {'form': form},
    )
