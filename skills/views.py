from django.shortcuts import render, get_object_or_404, redirect
from .models import Skill
from .forms import SkillForm
from django.contrib import messages
import ast

def skills(request):
    skills = Skill.objects.all().order_by('name')
    return render(request, 'skills/skills.html', {'skills': skills})

def skill_detail(request, skill_slug):
    skill = get_object_or_404(Skill, slug=skill_slug)

    # Calculate stroke-dasharray and stroke-dashoffset for the circular progress
    # For SVG circle with r=85, circumference = 2 * π * 85 ≈ 534
    circumference = 534
    skill.stroke_dasharray = circumference
    skill.stroke_dashoffset = circumference - (circumference * skill.level / 100)

    # Parse string fields to dictionaries
    try:
        skill.key_features = ast.literal_eval(skill.key_features) if skill.key_features else {}
    except (ValueError, SyntaxError):
        skill.key_features = {}

    try:
        skill.use_cases = ast.literal_eval(skill.use_cases) if skill.use_cases else {}
    except (ValueError, SyntaxError):
        skill.use_cases = {}

    try:
        skill.related_skills = ast.literal_eval(skill.related_skills) if skill.related_skills else {}
    except (ValueError, SyntaxError):
        skill.related_skills = {}

    try:
        parsed = ast.literal_eval(skill.certifications) if skill.certifications else []
        if isinstance(parsed, list):
            skill.certifications = parsed
        else:
            skill.certifications = []
    except (ValueError, SyntaxError):
        skill.certifications = []

    return render(request, 'main/skill_detail.html', {'skill': skill})

def skill_create(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Compétence créée avec succès!')
            return redirect('skills')
    else:
        form = SkillForm()
    return render(request, 'skills/skill_form.html', {'form': form, 'action': 'Créer'})

def skill_edit(request, skill_slug):
    skill = get_object_or_404(Skill, slug=skill_slug)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, 'Compétence mise à jour avec succès!')
            return redirect('skills')
    else:
        form = SkillForm(instance=skill)
    return render(request, 'skills/skill_form.html', {'form': form, 'action': 'Modifier', 'skill': skill})
