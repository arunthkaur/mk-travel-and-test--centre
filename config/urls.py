from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from recruitment import views
urlpatterns = [path('admin/',admin.site.urls),path('',views.home,name='home'),path('jobs/<int:pk>/',views.job_detail,name='job_detail'),path('register/',views.register,name='register'),path('login/',views.candidate_login,name='login'),path('logout/',views.candidate_logout,name='logout'),path('dashboard/',views.dashboard,name='dashboard'),path('apply/<int:job_id>/',views.apply,name='apply'),path('enquiry/',views.enquiry,name='enquiry')]
if settings.DEBUG: urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
from django.conf import settings
from django.urls import re_path
from django.views.static import serve

urlpatterns += [
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]
