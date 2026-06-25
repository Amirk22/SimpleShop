import string

from django.contrib.auth.decorators import login_required

from django.shortcuts import render , redirect ,reverse
from django.views import View
from .froms import RegisterForm, RegisterActiveCodeForm,LoginForm, ForgotPasswordForm, ForgotPasswordCodeForm,ChangePasswordForm
from .models import User
import secrets
from django.core.cache import cache
from django.core.mail import send_mail
from django.contrib.auth import login,logout
from django.contrib import messages
from django.utils.decorators import method_decorator
from .decorators import require_pending_email, require_password_change
from .decorators import logout_required



# Create your views here.


def generate_5digit_code():
    return ''.join(secrets.choice(string.digits) for _ in range(5))


#......................................................... register
@method_decorator(logout_required(redirect_url='home_page'), name='dispatch')
class RegisterView(View):
    def get(self, request):
        register_form = RegisterForm()
        return render(request,'account/register.html',{'register_form':register_form})
    def post(self, request):
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            email = register_form.cleaned_data['email'].strip().lower()
            password = register_form.cleaned_data['password']

            if User.objects.filter(email__iexact=email).exists():
                register_form.add_error('email','این کاربر قبلا ثبت نام کرده است')
            else:
                request.session['register_data'] = {'email':email,'password':password}

                code = str(generate_5digit_code())
                key = f"activation_{email}"
                cache.set(key, code, timeout=120)

                send_mail(
                    'کد فعال‌سازی حساب',
                    f'کد فعال‌سازی شما: {code}',
                    'noreply@yourdomain.com',
                    [email],
                    fail_silently=False,
                )

                request.session['pending_user_email'] = email

                return redirect(reverse('Verify'))

        return render(request,'account/register.html',{'register_form':register_form})

class VerifyRegisterView(View):
    @method_decorator(require_pending_email('pending_user_email', 'register'))
    def get(self, request):
        form = RegisterActiveCodeForm()
        return render(request, 'account/verify.html', {
            'register_active_code_form': form,
            'error': None,
            'message': None
        })

    @method_decorator(require_pending_email('pending_user_email', 'register'))
    def post(self, request):
        form = RegisterActiveCodeForm(request.POST)
        email = request.session.get('pending_user_email')
        if not email:
            return redirect('register')
        error = None

        if form.is_valid():
            code = form.cleaned_data['code'].strip()
            key = f"activation_{email}"
            saved_code = cache.get(key)

            if saved_code and saved_code == code:
                data = request.session.get('register_data')
                if data:
                    user = User.objects.create_user(
                        username=email,
                        email=email,
                        password=data['password']
                    )
                    login(request, user)
                    cache.delete(key)
                    request.session.pop('pending_user_email', None)
                    request.session.pop('register_data', None)
                    return redirect('home_page')
                else:
                    error = 'مشکل در داده‌های ثبت‌نام.'
            else:
                error = 'کد اشتباه یا منقضی شده است.'
        else:
            error = 'فرم نامعتبر است.'

        return render(request, 'account/verify.html', {
            'register_active_code_form': form,
            'error': error
        })

class ResendCodeView(View):
    def post(self, request):
        email = request.session.get('pending_user_email')
        if not email:
            return redirect('register')

        code = str(generate_5digit_code())
        key = f"activation_{email}"
        cache.set(key, code, timeout=120)

        send_mail(
            'کد فعال‌سازی جدید',
            f'کد جدید فعال‌سازی شما: {code}',
            'noreply@yourdomain.com',
            [email],
            fail_silently=False,
        )

        messages.success(request, 'کد جدید برای شما ارسال شد.')
        return redirect('Verify')
#......................................................... login
@method_decorator(logout_required(redirect_url='home_page'), name='dispatch')
class LoginView(View):
    def get(self, request):
        login_form = LoginForm()
        return render(request, 'account/login.html', {'login_form': login_form})

    def post(self, request):
        login_form = LoginForm(request.POST)
        error = None

        if login_form.is_valid():
            email = login_form.cleaned_data['email'].strip().lower()
            password = login_form.cleaned_data['password']

            user = User.objects.filter(email__iexact=email).first()
            if user is not None:
                if user.check_password(password):
                    login(request, user)
                    return redirect(reverse('home_page'))
                else:
                    error = 'رمز عبور اشتباه است.'
            else:
                error = 'کاربری با این ایمیل وجود ندارد.'
        else:
            error = 'فرم نامعتبر است.'

        return render(request, 'account/login.html', {
            'login_form': login_form,
            'error': error
        })

#......................................................... logout
@method_decorator(login_required, name='dispatch')
class LogoutView(View):
    def post(self, request):
        logout(request)
        return redirect(reverse('home_page'))

#......................................................... forgot_password
@method_decorator(logout_required(redirect_url='home_page'), name='dispatch')
class ForgotPasswordView(View):
    def get(self, request):
        form = ForgotPasswordForm()
        return render(request, 'account/forgot_password.html', {'ForgotPasswordForm': form})
    def post(self, request):
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'].strip().lower()
            if User.objects.filter(email__iexact=email).exists():
                request.session['register_data'] = {'email': email}
                code = str(generate_5digit_code())
                key = f"activation_{email}"
                cache.set(key, code, timeout=120)
                send_mail(
                    'کد فعال‌سازی حساب',
                    f'کد فعال‌سازی شما: {code}',
                    'noreply@yourdomain.com',
                    [email],
                    fail_silently=False,
                )

                request.session['pending_user_email'] = email
                return redirect(reverse('verify_forgot_password'))
            else:
                form.add_error('email', 'این کاربر قبلا ثبت نام نکرده است')

        return render(request, 'account/forgot_password.html', {'ForgotPasswordForm': form})

class VerifyForForgotPasswordView(View):
    @method_decorator(require_pending_email('pending_user_email', 'forgot_password'))
    def get(self, request):
        form = ForgotPasswordCodeForm()
        return render(request, 'account/verify_forgot_password.html', {'ForgotPasswordCodeForm': form})

    @method_decorator(require_pending_email('pending_user_email', 'forgot_password'))
    def post(self, request):
        form = ForgotPasswordCodeForm(request.POST)
        email = request.session.get('pending_user_email')
        if not email:
            return redirect('forgot_password')
        if form.is_valid():
            code = form.cleaned_data['code'].strip()
            key = f"activation_{email}"
            saved_code = cache.get(key)
            if saved_code and saved_code == code:
                request.session['allow_password_change'] = True
                return redirect(reverse('change_password'))
            else:
                form.add_error('code', 'کد اشتباه یا منقضی شده است.')
        return render(request, 'account/verify_forgot_password.html', {'ForgotPasswordCodeForm': form})

class ChangePasswordView(View):
    @method_decorator(require_password_change())
    def get(self, request):
        form = ChangePasswordForm()
        email = request.session.get('pending_user_email')
        error = None
        if not email:
            error = 'کد اشتباه یا منقضی شده است.'
        return render(request, 'account/change_forgot_password.html', {
            'ChangePasswordForm': form,
            'error': error
        })

    @method_decorator(require_password_change())
    def post(self, request):
        form = ChangePasswordForm(request.POST)
        email = request.session.get('pending_user_email')
        error = None

        if not email:
            error = 'کد اشتباه یا منقضی شده است.'
        elif form.is_valid():
            password = form.cleaned_data['password']
            user = User.objects.filter(email=email).first()
            if user:
                user.set_password(password)
                user.save()
                request.session.pop('pending_user_email', None)
                return redirect('login')

        return render(request, 'account/change_forgot_password.html', {
            'ChangePasswordForm': form,
            'error': error
        })

class ResendCodeForForgotPasswordView(View):
    def post(self, request):
        email = request.session.get('pending_user_email')
        if not email:
            return redirect('forgot_password')


        code = str(generate_5digit_code())
        key = f"activation_{email}"
        cache.set(key, code, timeout=120)

        send_mail(
            'کد فعال‌سازی جدید',
            f'کد جدید فعال‌سازی شما: {code}',
            'noreply@yourdomain.com',
            [email],
            fail_silently=False,
        )

        messages.success(request, 'کد جدید با موفقیت برای شما ارسال شد.')

        return redirect(reverse('verify_forgot_password'))

#......................................................... profile
@method_decorator(login_required, name='dispatch')
class ProfileView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return redirect('login')
        return render(request, 'account/profile.html', {'user': request.user})