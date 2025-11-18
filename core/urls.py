from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/detection/', include('detection.urls')),      # ADD COMMA
    path('api/dermatologist/', include('dermatologist_bot.urls')),  # ADD COMMA
    path('api/skincare/', include('skincare_bot.urls')),    # ADD COMMA
]