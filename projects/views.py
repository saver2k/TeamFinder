from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import JsonResponse
from .models import Project
from .forms import ProjectForm


def project_list_view(request):
    projects = Project.objects.select_related('author').all()
    paginator = Paginator(projects, 12)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)
    return render(request, 'projects/project_list.html', {'page_obj': page_obj})


def project_detail_view(request, pk):
    project = get_object_or_404(Project.objects.select_related('author'), pk=pk)
    is_favorited = request.user.is_authenticated and project.favorited_by.filter(pk=request.user.pk).exists()
    is_member = request.user.is_authenticated and project.members.filter(pk=request.user.pk).exists()
    members = project.members.all()
    return render(request, 'projects/project_detail.html', {
        'project': project,
        'is_favorited': is_favorited,
        'is_member': is_member,
        'members': members,
    })


@login_required
def project_create_view(request):
    form = ProjectForm(request.POST or None)
    if form.is_valid():
        project = form.save(commit=False)
        project.author = request.user
        project.save()
        messages.success(request, 'Проект успешно опубликован!')
        return redirect('projects:detail', pk=project.pk)
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Создать проект'})


@login_required
def project_edit_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.author != request.user and not request.user.is_staff:
        messages.error(request, 'У вас нет прав для редактирования этого проекта.')
        return redirect('projects:detail', pk=pk)
    form = ProjectForm(request.POST or None, instance=project)
    if form.is_valid():
        form.save()
        messages.success(request, 'Проект успешно обновлён!')
        return redirect('projects:detail', pk=project.pk)
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Редактировать проект', 'project': project})


@login_required
def project_close_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.author != request.user and not request.user.is_staff:
        messages.error(request, 'У вас нет прав.')
        return redirect('projects:detail', pk=pk)
    project.status = Project.STATUS_CLOSED
    project.save()
    messages.success(request, 'Проект завершён.')
    return redirect('projects:detail', pk=pk)


@login_required
def project_join_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.author == request.user:
        messages.error(request, 'Вы являетесь автором этого проекта.')
    elif project.status == Project.STATUS_CLOSED:
        messages.error(request, 'Проект закрыт.')
    else:
        if project.members.filter(pk=request.user.pk).exists():
            project.members.remove(request.user)
            messages.info(request, 'Вы покинули проект.')
        else:
            project.members.add(request.user)
            messages.success(request, 'Вы присоединились к проекту!')
    return redirect('projects:detail', pk=pk)


@login_required
def toggle_favorite_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.favorited_by.filter(pk=request.user.pk).exists():
        project.favorited_by.remove(request.user)
        favorited = False
    else:
        project.favorited_by.add(request.user)
        favorited = True

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'favorited': favorited})
    return redirect(request.META.get('HTTP_REFERER', '/'))


@login_required
def favorites_view(request):
    projects = request.user.favorite_projects.select_related('author').all()
    paginator = Paginator(projects, 12)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)
    return render(request, 'projects/favorites.html', {'page_obj': page_obj})
