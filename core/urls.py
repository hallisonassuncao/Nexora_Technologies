from django.urls import path,include
from django.contrib import admin
from django.contrib.auth import views as auth
from rest_framework import routers,serializers,viewsets
from .models import Product,Supplier,Delivery,Task
from . import views
router=routers.DefaultRouter()
for model in (Product,Supplier,Delivery,Task):
    serializer=type(model.__name__+'Serializer',(serializers.ModelSerializer,),{'Meta':type('Meta',(),{'model':model,'fields':'__all__'})})
    viewset=type(model.__name__+'ViewSet',(viewsets.ModelViewSet,),{'queryset':model.objects.all(),'serializer_class':serializer})
    router.register(model.__name__.lower()+'s',viewset)
urlpatterns=[path('',views.home),path('automacao/',views.automate),path('relatorio/',views.report),path('admin/',admin.site.urls),path('api/',include(router.urls)),path('login/',auth.LoginView.as_view(template_name='login.html')),path('logout/',auth.LogoutView.as_view())]
