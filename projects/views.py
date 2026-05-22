from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Project

def project_list(request):
    # Получаем проекты от новых к старым
    project_queryset = Project.objects.all().order_by('-created_at')
    
    # Пагинация (12 элементов на страницу)
    paginator = Paginator(project_queryset, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Передаем в контекст под ключом 'projects', как того просит фронтенд
    context = {
        'projects': page_obj
    }
    return render(request, 'projects/project_list.html', context)