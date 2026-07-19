from django.contrib import admin
from django.urls import path
from ai_solution import views

urlpatterns = [
   path("", views.index, name="index"),
    path("contact_create/", views.contact_form, name="contact_form"),
    path("about/", views.about, name="about"),
    path("image/", views.image, name="image"),
    path("testimonial/", views.testimonial, name="testimonial"),
    path("past_solutions/", views.past_solutions, name="past_solutions"),
    path("contact/", views.contact_list, name="contact_list"),
    path("contact_delete/<int:id>/", views.contact_delete, name="contact_delete"),   
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path("custom-admin-login/", views.admin_login_view, name="admin_login"),
    path("api/contacts/", views.contact_api, name="contact_api"),
    path("api/contacts/<int:pk>/", views.contact_detail_api, name="contact_detail_api"),
    path("export-csv/",views.export_contacts_csv,name="export_csv",
),
]
