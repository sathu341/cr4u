from django.urls  import path
from .views import index
from . import views
urlpatterns=[
    path('',index,name="index"),
    path('aboutus',views.aboutus,name="aboutus"),
    path('register/',views.register_view,name="register"),
    path('login/',views.login_view,name="login"),
    path("customer-dashboard/",views.customer_dashboard,name="customer_dashboard"),
    path("owner-dashboard",views.owner_dashboard,name="owner_dashboard"),
    path("mechanic-dashboard",views.mechanic_dashboard,name="mechanic_dashboard"),
    path('logout/', views.logout_view, name='logout'),
    path('list-mechanic',views.list_mechanic,name="list_mechanic"),
     path("prediction", views.predict_maintenance, name="predict"),
]