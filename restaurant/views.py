from django.shortcuts import redirect, render
from .models import ContactMessage, MenuItem, StaffMember


def home(request):
    return render(request, "restaurant/home.html", {"active_page": "home"})


def menu(request):
    items = MenuItem.objects.all()
    categories = ["All", "Starters", "Mains", "Breads & Rice", "Desserts & Drinks"]
    return render(
        request,
        "restaurant/menu.html",
        {"active_page": "menu", "items": items, "categories": categories},
    )


def administration(request):
    staff = StaffMember.objects.all()
    return render(
        request,
        "restaurant/administration.html",
        {"active_page": "administration", "staff": staff},
    )


def contact(request):
    submitted = request.GET.get("sent") == "1"
    error = ""
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if not name or not email or not message:
            error = "Please fill in your name, email, and message."
        else:
            ContactMessage.objects.create(name=name, email=email, message=message)
            return redirect("/contact/?sent=1")
    return render(
        request,
        "restaurant/contact.html",
        {"active_page": "contact", "submitted": submitted, "error": error},
    )
