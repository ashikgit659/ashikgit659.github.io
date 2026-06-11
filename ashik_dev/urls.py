from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin Back-office
    path('admin/', admin.site.urls),
    
    # Root paths lead directly to the corporate portal app
    path('', include('portal.urls')),
]

# Serves user media files (logos, custom service images) in development mode
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
