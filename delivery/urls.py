
from django.urls import path
from . import views 
urlpatterns = [
    path('', views.index),
    path('open_signup',views.open_signup,name="open_signup"),
    path("signup",views.signup,name="signup"),
    path("open_signin",views.open_signin,name="open_signin"),
    path("signin",views.signin,name="signin"),
    path("signout",views.signout,name="signout"),

    #admin-URLs
    path("open_add_job",views.open_add_job,name="open_add_job"),
    path("add_job",views.add_job,name="add_job"),
    path("admin_home",views.admin_home,name="admin_home"),
    path("show_job",views.show_job,name="show_job"),
    path("open_update_job/<int:job_id>",views.open_update_job,name="open_update_job"),
    path("update_job/<int:job_id>",views.update_job,name="update_job"),
    path("delete_job/<int:job_id>",views.delete_job,name="delete_job"),
    path('manage_openings/<int:job_id>', views.manage_openings, name='manage_openings'),

    #user-URLs
    path('job_seeker_home/<str:username>/',views.job_seeker_home, name='job_seeker_home'),
    path('add_job_openings/<int:job_id>', views.add_job_openings, name='add_job_openings'),
    path('job_details/<int:job_id>/<str:username>/', views.job_details, name='job_details'),
    path('save_job/<int:job_id>/<str:username>/', views.save_job, name='save_job'),
    path('saved_job/<str:username>', views.saved_job, name='saved_job'),
    path('remove_saved_job/<int:saved_id>/<str:username>/', views.remove_saved_job, name="remove_saved_job"),
    path('apply_job/<int:job_id>/<str:username>/', views.apply_job, name="apply_job"),
    path('application_history/<str:username>/', views.application_history, name='application_history'),
]
