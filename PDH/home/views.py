from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth import authenticate, login, get_user_model, logout
from django.http import JsonResponse
from .models import PasswordResetOTP
from .utils import generate_otp, send_email_reset_otp
from django.contrib.auth.hashers import make_password

User = get_user_model()


# Home page
def home_view(request):
    return render(request, 'home/index.html')


# Render registration page
def register_view(request):
    return render(request, 'home/register.html')


# Render login page
def login_view(request):
    return render(request, 'home/login.html')


# Handle registration POST
def register_user(request):
    if request.method == 'POST':
        # Get form data
        organization_name = request.POST.get('organization_name', '').strip()
        drug_license_number = request.POST.get('drug_license_number', '').strip()
        aadhar_number = request.POST.get('aadhar_number', '').strip()
        owner_name = request.POST.get('owner_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone_number = request.POST.get('phone_number', '').strip()
        user_name = request.POST.get('user_name', '').strip()
        password = request.POST.get('password', '').strip()
        role = request.POST.get('role')

        # Validate required fields
        if not all([user_name, password, role]):
            messages.error(request, "Username, password, and role are required.")
            return redirect('register')

        # Check if username already exists
        if User.objects.filter(username=user_name).exists():
            messages.error(request, "Username already taken.")
            return redirect('register')

        # Create user (password is hashed automatically)
        user = User.objects.create_user(
            username=user_name,
            password=password,
            email=email,
            phone_number=phone_number,
            owner_name=owner_name,
            aadhar_number=aadhar_number,
            drug_license_number=drug_license_number,
            organization_name=organization_name,
            role=role
        )

        messages.success(request, "Registration successful. Please log in.")
        return redirect('login')

    # GET request
    return render(request, 'home/register.html')


# Handle login POST
def login_user(request):
    if request.method == 'POST':
        user_name = request.POST.get('user_name', '').strip()
        password = request.POST.get('password', '').strip()

        # Authenticate user
        user = authenticate(request, username=user_name, password=password)

        if user is None:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

        login(request, user)

        # Redirect based on role
        if user.role == 'wholesaler':
            return redirect('/wholesaler/wholesaler_dashboard/')
        elif user.role == 'retailer':
            return redirect('/retailer/retailer_dashboard/')
        else:
            messages.error(request, "User role not assigned.")
            return redirect('login')

    # GET request
    return render(request, 'home/login.html')

def logout_page(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('/')

def request_password_reset_otp(request):
    email = request.POST.get('email')

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return JsonResponse({"error": "User not found"}, status=404)
    
    otp = generate_otp()

    PasswordResetOTP.objects.create(
        user=user,
        otp=otp
    )

    send_email_reset_otp(otp, user)

    return JsonResponse({"message": "OTP sent successfully"})


def forgot_password_view(request):
    if request.method == "POST":
        email = request.POST.get('email')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "User not found.")
            return redirect('forgot_password')
        
        otp = generate_otp()

        PasswordResetOTP.objects.create(
            user=user,
            otp=otp
        )

        send_email_reset_otp(otp, email)
        messages.success(request, "OTP sent successfully.")
        request.session['get_email'] = email
        return redirect('/verify_otp/')
    return render(request, 'home/forgot_password.html')


def verify_otp_and_reset_password(request):
    if request.method != "POST":
        return render(request, 'home/verify_otp.html')
    
    email = request.session.get('get_email')
    otp = request.POST.get('otp')
    new_password = request.POST.get('new_password')
    confirm_password = request.POST.get('confirm_password')

    if new_password != confirm_password:
        messages.error(request, "Passwords do not match.")
        return redirect('verify_otp')
    
    # print(email)

    if not email:
        messages.error(request, "Session expired. Please try again.")
        return redirect('forgot_password')
    
    try:
        user = User.objects.get(email=email)
        
        otp_obj = PasswordResetOTP.objects.filter(
            user=user,
            otp=otp,
            is_used=False
        ).latest('created_at')

    except User.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('forgot_password')
    
    except PasswordResetOTP.DoesNotExist:
        messages.error(request, 'Invalid OTP.')
        return redirect('verify_otp')
    
    if otp_obj.is_expired():
        messages.error(request, "OTP expired. Please generate a new OTP.")
        return redirect('forgot_password')
    
    user.password = make_password(new_password)
    user.save()

    otp_obj.is_used = True
    otp_obj.save()

    del request.session['get_email']
    messages.success(request, "Password reset successfully. Please login.")

    return redirect('login')