
from django.contrib import messages
from django.shortcuts import render
from ai_solution.models import Contact
from ai_solution.forms import ContactForm
from django.http import HttpResponseRedirect

# Create your views here.
def contact_list(request):
    lists=Contact.objects.all()
    return render(
        request,
        "contact_response.html",
        {"lists":lists},
    )

def index(request):
    return render(
        request,
        "index.html"
    )
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def contact_form(request):
    if request.method == "GET":
        form = ContactForm()
        return render(request, "contact_us.html", {"form": form})
    else:
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you for your response! Your message has been sent ✅")
              # ✅ Use redirect instead of returning a string
        return render(request, "contact_us.html", {"form": form})

    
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

@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')
