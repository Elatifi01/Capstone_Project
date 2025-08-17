from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Skill
from .forms import SkillForm

@login_required
def dashboard(request):
    # get user skills for dashboard
    user_skills = Skill.objects.filter(user=request.user)
    recent_skills = user_skills[:5]  # get first 5
    skills_count = user_skills.count()
    context = {
        'skills_count': skills_count,
        'recent_skills': recent_skills,
    }
    return render(request, 'tracker/dashboard.html', context)

@login_required
def skill_list(request):
    # get all skills for current user
    skills = Skill.objects.filter(user=request.user)
    return render(request, 'tracker/skill_list.html', {'skills': skills})

@login_required
def skill_create(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.user = request.user  # asign current user
            skill.save()
            messages.success(request, 'Skill created successfully!')
            return redirect('tracker:skill_list')
    else:
        # create empty form
        form = SkillForm()
    return render(request, 'tracker/skill_form.html', {'form': form, 'title': 'Add New Skill'})

@login_required
def skill_edit(request, pk):
    skill = get_object_or_404(Skill, pk=pk, user=request.user)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, 'Skill updated successfully!')
            return redirect('tracker:skill_list')
    else:
        form = SkillForm(instance=skill)
    return render(request, 'tracker/skill_form.html', {'form': form, 'title': 'Edit Skill'})

@login_required
def skill_delete(request, pk):
    # delete skill function
    skill = get_object_or_404(Skill, pk=pk, user=request.user)
    if request.method == 'POST':
        skill.delete()
        messages.success(request, 'Skill deleted successfully!')
        return redirect('tracker:skill_list')
    return render(request, 'tracker/skill_confirm_delete.html', {'skill': skill})
