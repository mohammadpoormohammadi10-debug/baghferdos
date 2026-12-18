import random
from datetime import timedelta
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from .forms import (
    RegisterForm, LoginForm, normalize_mobile,
    PasswordResetRequestForm, PasswordResetVerifyForm, SetNewPasswordForm
)
from .models import Profile, PhoneOTP, PasswordResetOTP


def send_sms(mobile, code):
    # در محیط واقعی اینجا API کاوه‌نگار یا SMS.ir را صدا بزن
    print(f"📩 پیامک به {mobile}: کد تایید {code}")
    return True


def send_email_code(email, code):
    subject = 'کد بازیابی رمز عبور | باغ فردوس'
    message = (
        f'کد ۶ رقمی بازیابی رمز عبور شما: {code}\n\n'
        'اگر این درخواست را نداده‌اید، این ایمیل را نادیده بگیرید.'
    )
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email], fail_silently=False)


def register(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            mobile = form.cleaned_data['mobile']
            password = form.cleaned_data['password1']

            PhoneOTP.objects.filter(mobile=mobile, purpose='register', is_used=False).update(is_used=True)
            code = str(random.randint(100000, 999999))
            PhoneOTP.objects.create(mobile=mobile, code=code, full_name=username, purpose='register')
            send_sms(mobile, code)

            request.session['pending_registration'] = {
                'username': username,
                'email': email,
                'mobile': mobile,
                'password': password,
            }
            messages.info(request, 'کد تایید به شماره موبایل شما پیامک شد. لطفاً وارد کنید.')
            return redirect('register_verify')
        else:
            messages.error(request, 'لطفاً خطاهای فرم را بررسی کنید.')
    else:
        form = RegisterForm()

    return render(request, 'user/register.html', {'form': form})


def register_verify(request):
    pending = request.session.get('pending_registration')
    if not pending:
        return redirect('register')
    mobile = pending['mobile']

    if request.method == 'POST':
        code = request.POST.get('code', '').strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789'))
        otp = PhoneOTP.objects.filter(
            mobile=mobile, code=code, purpose='register', is_used=False
        ).order_by('-created_at').first()

        if not otp:
            messages.error(request, 'کد وارد شده اشتباه است.')
        elif timezone.now() - otp.created_at > timedelta(minutes=10):
            messages.error(request, 'کد وارد شده منقضی شده است. لطفاً دوباره درخواست کد کنید.')
        else:
            otp.is_used = True
            otp.save()

            if User.objects.filter(username=pending['username']).exists():
                messages.error(request, 'این نام کاربری قبلاً ثبت شده است.')
                return redirect('register')

            user = User.objects.create_user(
                username=pending['username'],
                email=pending['email'],
                password=pending['password']
            )
            Profile.objects.create(user=user, mobile=mobile)
            login(request, user)
            request.session.pop('pending_registration', None)
            messages.success(request, 'ثبت‌نام با موفقیت انجام شد. خوش آمدید!')
            return redirect('/')

    return render(request, 'user/register_verify.html', {'mobile': mobile})


def resend_register_code(request):
    pending = request.session.get('pending_registration')
    if not pending:
        return redirect('register')
    mobile = pending['mobile']
    PhoneOTP.objects.filter(mobile=mobile, purpose='register', is_used=False).update(is_used=True)
    code = str(random.randint(100000, 999999))
    PhoneOTP.objects.create(
        mobile=mobile, code=code, full_name=pending['username'], purpose='register'
    )
    send_sms(mobile, code)
    messages.info(request, 'کد تایید جدید ارسال شد.')
    return redirect('register_verify')


def user_login(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"خوش آمدید {user.username}")  # type: ignore
            return redirect('/')
        else:
            messages.error(request, "نام کاربری یا رمز عبور اشتباه است.")
    else:
        form = LoginForm()

    return render(request, 'user/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, "با موفقیت خارج شدید.")
    return redirect('/')


def otp_request(request):
    if request.method == 'POST':
        full_name = request.POST.get('username', '').strip()
        mobile = normalize_mobile(request.POST.get('mobile', ''))
        if not mobile.isdigit() or len(mobile) != 11 or not mobile.startswith('09'):
            messages.error(request, "لطفاً شماره موبایل معتبر ۱۱ رقمی وارد کنید.")
            return redirect('/')

        code = str(random.randint(100000, 999999))
        PhoneOTP.objects.create(mobile=mobile, code=code, full_name=full_name, purpose='login')
        send_sms(mobile, code)
        request.session['otp_mobile'] = mobile
        request.session['otp_demo_code'] = code
        return redirect('otp_verify')
    return redirect('/')


def otp_verify(request):
    mobile = request.session.get('otp_mobile', '')
    if request.method == 'POST':
        mobile = normalize_mobile(request.POST.get('mobile', mobile))
        code = request.POST.get('code', '').strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789'))
        otp = PhoneOTP.objects.filter(mobile=mobile, code=code, purpose='login', is_used=False).order_by('-created_at').first()
        if not otp:
            messages.error(request, "کد وارد شده نامعتبر یا منقضی شده است.")
            return render(request, 'user/otp_verify.html', {'mobile': mobile})

        otp.is_used = True
        otp.save()

        profile = Profile.objects.filter(mobile=mobile).select_related('user').first()
        if profile:
            user = profile.user
        else:
            user = User.objects.filter(username=mobile).first()
            if not user:
                user = User.objects.create_user(username=mobile, password=None)
                if otp.full_name:
                    parts = otp.full_name.split(' ', 1)
                    user.first_name = parts[0]
                    if len(parts) > 1:
                        user.last_name = parts[1]
                    user.save()
            Profile.objects.get_or_create(user=user, defaults={'mobile': mobile})

        login(request, user)
        messages.success(request, f"خوش آمدید {user.first_name or user.username}!")
        return redirect('/')

    return render(request, 'user/otp_verify.html', {'mobile': mobile})


def password_reset_request(request):
    if request.method == 'POST':
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'].strip().lower()
            user = User.objects.filter(email__iexact=email).first()
            if not user:
                messages.error(request, 'ایمیلی با این مشخصات یافت نشد.')
            else:
                PasswordResetOTP.objects.filter(email__iexact=email, is_used=False).update(is_used=True)
                code = str(random.randint(100000, 999999))
                PasswordResetOTP.objects.create(email=email, code=code)
                send_email_code(email, code)
                request.session['reset_email'] = email
                messages.info(request, 'کد ۶ رقمی بازیابی به ایمیل شما ارسال شد.')
                return redirect('password_reset_verify')
    else:
        form = PasswordResetRequestForm()

    return render(request, 'user/password_reset_form.html', {'form': form})


def password_reset_verify(request):
    email = request.session.get('reset_email')
    if not email:
        return redirect('password_reset')

    if request.method == 'POST':
        form = PasswordResetVerifyForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code'].strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789'))
            otp = PasswordResetOTP.objects.filter(
                email__iexact=email, code=code, is_used=False
            ).order_by('-created_at').first()

            if not otp:
                messages.error(request, 'کد ورودی اشتباه است.')
            elif timezone.now() - otp.created_at > timedelta(minutes=15):
                messages.error(request, 'کد وارد شده منقضی شده است. لطفاً دوباره درخواست کد کنید.')
            else:
                otp.is_used = True
                otp.save()
                request.session['reset_verified_email'] = email
                return redirect('password_reset_set')
    else:
        form = PasswordResetVerifyForm()

    return render(request, 'user/password_reset_verify.html', {'form': form, 'email': email})


def password_reset_set(request):
    email = request.session.get('reset_verified_email')
    if not email:
        return redirect('password_reset')

    if request.method == 'POST':
        form = SetNewPasswordForm(request.POST)
        if form.is_valid():
            user = User.objects.filter(email__iexact=email).first()
            if not user:
                messages.error(request, 'کاربری با این ایمیل یافت نشد.')
                return redirect('password_reset')
            user.set_password(form.cleaned_data['password1'])
            user.save()
            request.session.pop('reset_email', None)
            request.session.pop('reset_verified_email', None)
            messages.success(request, 'رمز عبور با موفقیت تغییر کرد. اکنون می‌توانید وارد شوید.')
            return redirect('login')
    else:
        form = SetNewPasswordForm()

    return render(request, 'user/password_reset_set.html', {'form': form})