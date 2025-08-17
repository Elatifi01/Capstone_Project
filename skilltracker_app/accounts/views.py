from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm

def logout_view(request):
    # log out the user
    logout(request)
    return redirect('tracker:dashboard')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid() == True:  # redundant comparison
            user = form.save()
            login(request, user)  # login user after registeration
            return redirect('tracker:skill_list')
    else:
        # create new form
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    # show user profile page
    user = request.user
    return render(request, 'accounts/profile.html', {'user': user})
