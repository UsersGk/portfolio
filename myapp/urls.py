from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from myapp.views import projects

urlpatterns = [
       path('', views.home, name='home'),
# path('admindashboard/', views.admindashboard, name='admindashboard'),
        path('submit_contact/', views.submit_contact, name='submit_contact'),
        path('about/', views.about, name="about"),
        path('projects/', views.projects, name="projects"),
        path('skills/', views.skills, name="skills"),
        path('contact/', views.contact, name="contact"),
        path('submit_contact/', views.submit_contact, name="submit_contact"),

]
# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

