from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test

from .models import Complaint
from django.contrib.auth.decorators import login_required
from .models import Complaint
from django.contrib.admin.views.decorators import staff_member_required


# ================= HOME =================
def home(request):
    return render(request, 'home.html')

@login_required
def my_complaints(request):
    complaints = Complaint.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_complaints.html', {'complaints': complaints})


@staff_member_required
def admin_dashboard(request):
    complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'admin_dashboard.html', {'complaints': complaints})

@staff_member_required
def update_status(request, cid):
    complaint = Complaint.objects.get(id=cid)

    if request.method == 'POST':
        complaint.status = request.POST.get('status')
        complaint.save()
        return redirect('admin_dashboard')

    return render(request, 'update_status.html', {'complaint': complaint})


# ================= SIGNUP =================
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not all([username, email, password]):
            messages.error(request, "All fields are required")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('signup')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. Please login.")
        return redirect('login')

    return render(request, 'signup.html')


# ================= LOGIN (EMAIL BASED) =================
def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect('complaint')
            else:
                messages.error(request, "Invalid password")

        except User.DoesNotExist:
            messages.error(request, "Email not registered")

    return render(request, 'login.html')


# ================= LOGOUT =================
def logout_view(request):
    logout(request)
    return redirect('login')


# ================= USER COMPLAINT =================
@login_required(login_url='login')
def complaint(request):
    if request.method == "POST":
        subject = request.POST.get('subject')
        description = request.POST.get('description')

        if not subject or not description:
            messages.error(request, "All fields are required")
            return redirect('complaint')

        Complaint.objects.create(
            user=request.user,
            subject=subject,
            description=description
        )

        messages.success(request, "Complaint submitted successfully")
        return redirect('complaint')

    return render(request, 'complaint.html')


# ================= ADMIN DASHBOARD =================
def is_admin(user):
    return user.is_staff


@user_passes_test(is_admin, login_url='login')
def admin_dashboard(request):
    if request.method == "POST":
        cid = request.POST.get('id')
        status = request.POST.get('status')

        try:
            c = Complaint.objects.get(id=cid)
            c.status = status
            c.save()
            messages.success(request, "Status updated successfully")
        except Complaint.DoesNotExist:
            messages.error(request, "Complaint not found")

    complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'admin_dashboard.html', {'complaints': complaints})


# ================= TRACK COMPLAINT =================
def track_complaint(request):
    complaint = None

    if request.method == "POST":
        cid = request.POST.get('complaint_id')
        complaint = Complaint.objects.filter(id=cid).first()

        if not complaint:
            messages.error(request, "Invalid Complaint ID")

    return render(request, 'track_complaint.html', {'complaint': complaint})
