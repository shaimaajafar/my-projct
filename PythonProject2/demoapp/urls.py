

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='function1'),
    path('demo',views.product_demo,name='function2'),
    path('read',views.product_read,name='function3'),
    path('p_edit/<int:id>)',views.product_edit,name='edit'),
    path('p_delete/<int:id>)',views.product_delete,name='delete')
]