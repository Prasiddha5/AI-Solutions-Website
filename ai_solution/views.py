from django.contrib import messages
from django.shortcuts import render
from ai_solution.models import Contact
from ai_solution.forms import ContactForm
from django.http import HttpResponseRedirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ContactSerializer
from rest_framework import generics, request
from rest_framework import viewsets
from django.db.models import Q
from django.core.paginator import Paginator
import csv
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.
def contact_list(request):
    query = request.GET.get("q")
    country = request.GET.get("country")
    company = request.GET.get("company")

    contacts = Contact.objects.all()

    if query:
        contacts = contacts.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(company_name__icontains=query) |
            Q(country__icontains=query) |
            Q(job_title__icontains=query)
        )
    if country:
        contacts = contacts.filter(country=country)
    if company:
        contacts = contacts.filter(company_name=company)
    paginator = Paginator(contacts, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
    request,
    "contact_response.html",
    {
        "lists": page_obj,
        "page_obj": page_obj,
        "query": query,
        "country": country,
        "company": company,
        "countries": Contact.objects.values_list("country", flat=True).distinct(),
        "companies": Contact.objects.values_list("company_name", flat=True).distinct(),
    },
)


def index(request):
    return render(
        request,
        "index.html"
    )




from django.core.mail import send_mail
from django.conf import settings

def contact_form(request):
    if request.method == "GET":
        form = ContactForm()
        return render(request, "contact_us.html", {"form": form})

    form = ContactForm(request.POST)

    if form.is_valid():
        contact = form.save()

    # Admin email
    send_mail(
        subject="📩 New Contact Form Submission",
        message=f"""
A new enquiry has been submitted.

Name: {contact.name}
Email: {contact.email}
Company: {contact.company_name}
Country: {contact.country}
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.EMAIL_HOST_USER],
        fail_silently=False,
    )

    # Customer confirmation email
    send_mail(
        subject="Thank you for contacting AI Solutions",
        message=f"""
Dear {contact.name},

Thank you for contacting AI Solutions.

We have successfully received your enquiry.

Our team will carefully review your request and get back to you soon.

Summary of your enquiry:

Name: {contact.name}
Company: {contact.company_name}
Country: {contact.country}
Job Title: {contact.job_title}

Kind regards,

AI Solutions Team
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[contact.email],
        fail_silently=False,
    )

    messages.success(
        request,
        "Thank you! Your enquiry has been sent successfully."
    )

    return redirect("contact_form")
def about(request):
    return render(
        request,
        "aboutus.html"
    )


def image(request):
    return render(
        request,
        "gallery.html"
    )


def testimonial(request):
    return render(
        request,
        "testimonial.html"
    )


def past_solutions(request):
    return render(
        request,
        "past_solutions.html"
    )


def contact_delete(request, id):
    contact = Contact.objects.get(id=id)
    contact.delete()
    return HttpResponseRedirect("/")
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages


def admin_login_view(request):
    # Redirect if already logged in
    if request.user.is_authenticated:
        return redirect('/admin/')

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check credentials
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("/admin/")  # Go to Django Admin
        else:
            messages.error(request, "❌ Invalid username or password. Please try again.")

    return render(request, "admin_login.html")


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from django.utils import timezone
from django.contrib.auth.decorators import login_required


@login_required
def admin_dashboard(request):

    total_contacts = Contact.objects.count()

    total_companies = Contact.objects.values(
        "company_name"
    ).distinct().count()

    total_countries = Contact.objects.values(
        "country"
    ).distinct().count()

    today_contacts = Contact.objects.filter(
        submitted_at__date=timezone.now().date()
    ).count()

    recent_contacts = Contact.objects.order_by(
        "-submitted_at"
    )[:5]

    context = {
        "total_contacts": total_contacts,
        "total_companies": total_companies,
        "total_countries": total_countries,
        "today_contacts": today_contacts,
        "recent_contacts": recent_contacts,
    }
    return render(request, "admin_dashboard.html", context)


@api_view(["GET", "POST"])
def contact_api(request):

    if request.method == "GET":
        contacts = Contact.objects.all()
        serializer = ContactSerializer(contacts, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        serializer = ContactSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


@api_view(["GET"])
def contact_detail_api(request, pk):
    try:
        contact = Contact.objects.get(pk=pk)
    except Contact.DoesNotExist:
        return Response({"error": "Contact not found"}, status=404)

    serializer = ContactSerializer(contact)
    return Response(serializer.data)


def export_contacts_csv(request):

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="contacts.csv"'

    writer = csv.writer(response)

    writer.writerow([
        "Name",
        "Email",
        "Phone",
        "Company",
        "Country",
        "Job Title",
        "Job Details",
        "Submitted At",
    ])

    contacts = Contact.objects.all()

    for contact in contacts:
        writer.writerow([
            contact.name,
            contact.email,
            contact.phone_number,
            contact.company_name,
            contact.country,
            contact.job_title,
            contact.job_details,
            contact.submitted_at,
        ])

    return response