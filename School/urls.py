from django.contrib import admin
from django.urls import path
from student.views import ListAPIView,CategoryAPIView,DeleteProduct

urlpatterns = [
    path('admin/', admin.site.urls),  
    path('list/', ListAPIView.as_view()),
    path('list/<int:pk>/', ListAPIView.as_view()),
    
    path('post/', CategoryAPIView.as_view()),
     path('patch/<int:pk>/', CategoryAPIView.as_view()),
   
     path('del/<int:pk>/',DeleteProduct.as_view()),
   
]

