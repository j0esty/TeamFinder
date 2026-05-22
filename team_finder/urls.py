from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Перенаправление с главной страницы на список проектов
    path('', RedirectView.as_view(url='/projects/list/', permanent=False)),
    
    # Подключаем маршруты наших приложений
    path('users/', include('users.urls')),
    path('projects/', include('projects.urls')),
]

# Чтобы сервер умел показывать загруженные картинки (аватарки)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)