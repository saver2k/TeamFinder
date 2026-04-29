from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages
from django.core.paginator import Paginator
from .forms import RegisterForm, LoginForm, ProfileEditForm
from .models import User
from projects.models import Project


def register_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Регистрация прошла успешно! Войдите в систему.')
        return redirect('accounts:login')
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get('next', '/'))
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('/')


def profile_view(request, pk):
    user = get_object_or_404(User, pk=pk)
    projects = Project.objects.filter(author=user)
    return render(request, 'accounts/profile.html', {'profile_user': user, 'projects': projects})


@login_required
def profile_edit_view(request):
    form = ProfileEditForm(request.POST or None, request.FILES or None, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, 'Профиль успешно обновлён.')
        return redirect('accounts:profile', pk=request.user.pk)
    return render(request, 'accounts/profile_edit.html', {'form': form})


@login_required
def change_password_view(request):
    form = PasswordChangeForm(request.user, request.POST or None)
    if form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, 'Пароль успешно изменён.')
        return redirect('accounts:profile', pk=request.user.pk)
    return render(request, 'accounts/change_password.html', {'form': form})


def users_list_view(request):
    filter_type = request.GET.get('filter', '')
    users = User.objects.filter(is_active=True)

    if request.user.is_authenticated and filter_type:
        if filter_type == 'favorite_authors':
            # Авторы избранных проектов
            fav_projects = request.user.favorite_projects.all()
            users = User.objects.filter(projects__in=fav_projects).distinct()
        elif filter_type == 'project_authors':
            # Авторы проектов, в которых я участвую
            my_joined = request.user.joined_projects.all()
            users = User.objects.filter(projects__in=my_joined).distinct()
        elif filter_type == 'fans':
            # Пользователи, которым нравятся мои проекты
            my_projects = request.user.projects.all()
            users = User.objects.filter(favorite_projects__in=my_projects).distinct()
        elif filter_type == 'my_members':
            # Участники моих проектов
            my_projects = request.user.projects.all()
            users = User.objects.filter(joined_projects__in=my_projects).distinct()

    paginator = Paginator(users, 12)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)

    return render(request, 'accounts/users_list.html', {
        'page_obj': page_obj,
        'filter_type': filter_type,
    })
