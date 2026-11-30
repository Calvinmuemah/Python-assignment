from django.urls import path
from . import views

app_name = 'placements'

urlpatterns = [
    path('', views.host_organization_list, name='host_organization_list'),
    path('apply/', views.apply_attachment, name='apply_attachment'),
    path('apply/<int:org_id>/', views.apply_attachment, name='apply_attachment_for_org'),
    path('applications/', views.application_list, name='application_list'),
]
