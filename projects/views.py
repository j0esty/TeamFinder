import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

# Импортируем только то, что относится к проектам
from .forms import ProjectForm
from .models import Project

def project_list(request):
    """Отображение главной страницы со всеми актуальными проектами."""
    # Вытаскиваем проекты из базы, сортируя по убыванию даты добавления
    db_projects = Project.objects.all().order_by('-created_at')
    
    # Разбиваем на страницы (строго по 12 карточек, как в ТЗ)
    page_manager = Paginator(db_projects, 12)
    current_page = request.GET.get('page')
    items_to_show = page_manager.get_page(current_page)
    
    return render(request, 'projects/project_list.html', {'projects': items_to_show})

@login_required
def create_project(request):
    """Логика создания новой карточки пет-проекта."""
    if request.method == 'POST':
        project_data = ProjectForm(request.POST)
        if project_data.is_valid():
            # Создаем инстанс, но пока держим его в оперативной памяти
            new_pet_project = project_data.save(commit=False)
            new_pet_project.owner = request.user
            new_pet_project.save()
            
            # По заданию: автор автоматически становится участником своего проекта
            new_pet_project.participants.add(request.user)
            return redirect('projects:project_detail', pk=new_pet_project.id)
    else:
        project_data = ProjectForm()
        
    return render(request, 'projects/create-project.html', {
        'form': project_data, 
        'is_edit': False
    })

def project_detail(request, pk):
    """Детальный просмотр страницы конкретного проекта."""
    target_item = get_object_or_404(Project, pk=pk)
    return render(request, 'projects/project-details.html', {'project': target_item})

@login_required
@require_POST
def toggle_favorite_status(request, project_id):
    """AJAX-обработчик для кнопки 'Добавить в избранное' (Вариант 1)."""
    item = get_object_or_404(Project, pk=project_id)
    current_user = request.user
    
    # Работаем как переключатель (toggle)
    if item in current_user.favorites.all():
        current_user.favorites.remove(item)
        like_status = False
    else:
        current_user.favorites.add(item)
        like_status = True
        
    return JsonResponse({"status": "ok", "favorited": like_status})

@login_required
def favorite_projects_page(request):
    """Страница с отфильтрованными проектами (только лайкнутые текущим юзером)."""
    my_liked_projects = request.user.favorites.all().order_by('-created_at')
    
    pager = Paginator(my_liked_projects, 12)
    page_val = request.GET.get('page')
    
    return render(request, 'projects/favorite_projects.html', {
        'projects': pager.get_page(page_val)
    })