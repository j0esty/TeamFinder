from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator

# Импортируем юзера из правильного места
from .models import User
from .forms import UserRegistrationForm, UserLoginForm

def register_view(request):
    """Обработка регистрации нового участника платформы."""
    if request.method == 'POST':
        reg_form = UserRegistrationForm(request.POST)
        if reg_form.is_valid():
            fresh_user = reg_form.save()
            # Автоматически логиним после успешной регистрации
            login(request, fresh_user)
            return redirect('projects:project_list')
    else:
        reg_form = UserRegistrationForm()
        
    return render(request, 'users/register.html', {'form': reg_form})

def login_view(request):
    """Аутентификация зарегистрированного пользователя."""
    if request.method == 'POST':
        auth_form = UserLoginForm(request.POST)
        if auth_form.is_valid():
            mail = auth_form.cleaned_data.get('email')
            pwd = auth_form.cleaned_data.get('password')
            
            found_user = authenticate(request, email=mail, password=pwd)
            if found_user is not None:
                login(request, found_user)
                return redirect('projects:project_list')
    else:
        auth_form = UserLoginForm()
        
    return render(request, 'users/login.html', {'form': auth_form})

def logout_view(request):
    """Выход из учетной записи."""
    logout(request)
    return redirect('projects:project_list')

def user_directory(request):
    """Вывод списка пользователей с продвинутой фильтрацией (Вариант 1)."""
    # Изначально берем всех (кроме удаленных), новые регистрации сверху
    users_queryset = User.objects.filter(is_active=True).order_by('-id')
    selected_filter = request.GET.get('filter')
    
    # Логика 4-х фильтров (доступна только залогиненным пользователям)
    if selected_filter and request.user.is_authenticated:
        current_account = request.user
        
        if selected_filter == 'favorite_authors':
            users_queryset = users_queryset.filter(owned_projects__in=current_account.favorites.all()).distinct()
            
        elif selected_filter == 'participating_projects_authors':
            users_queryset = users_queryset.filter(owned_projects__participants=current_account).distinct()
            
        elif selected_filter == 'my_projects_fans':
            users_queryset = users_queryset.filter(favorites__owner=current_account).distinct()
            
        elif selected_filter == 'my_projects_participants':
            users_queryset = users_queryset.filter(participated_projects__owner=current_account).distinct()

    # Разбивка на страницы (по 12 профилей на страницу)
    pager = Paginator(users_queryset, 12)
    current_page = request.GET.get('page')
    
    return render(request, 'users/participants.html', {
        'participants': pager.get_page(current_page),
        'active_filter': selected_filter
    })