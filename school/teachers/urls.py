
from django.urls import path
from . import views

from rest_framework.routers import DefaultRouter
from .views import TeacherViewSet
router = DefaultRouter()
router.register(r'teachers', TeacherViewSet)
urlpatterns = router.urls

# urlpatterns = [
   
#     path('', views.teacher_list, name='all-teachers'),
#     path('add-teacher/', views.add_teacher, name="addteacher"),
#     path('update-teacher/<str:id>', views.update_teacher, name="update"),
#     path('delete/<str:id>', views.delete_teacher, name="delete")

# ]