from django.urls import path
from . import views

app_name = 'leetcode_solutions'

urlpatterns = [
    path('', views.problem_list, name='problem_list'),
    path('<int:problem_id>/', views.problem_detail, name='problem_detail'),
    path('submit/', views.submit_problem, name='submit_problem'),
]
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('problems/', include('problems.urls')),
]
