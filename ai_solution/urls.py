from django.contrib import admin
from django.urls import path
from ai_solution import views

urlpatterns = [
    path("contact/", views.contact_list, name="contact_list"),
    path("", views.index, name="index"),
    path("contact_create/", views.contact_form, name="contact_form"),
    path("about/", views.about, name="about"),
    path("image/", views.image, name="image"),
    path("testimonial/", views.testimonial, name="testimonial"),
    path("past_solutions/", views.past_solutions, name="past_solutions"),
    path("contact_delete/<int:id>/", views.contact_delete, name="contact_delete"),   
      path("custom-admin-login/", views.admin_login_view, name="admin_login"),
       path('dashboard/', views.admin_dashboard, name='admin_dashboard'),

]
