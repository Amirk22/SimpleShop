from django.urls import path


from  . import views
urlpatterns = [
    #Register
    path('register/',views.RegisterView.as_view(), name='register'),
    path('register-code/',views.VerifyRegisterView.as_view(), name='Verify'),
    path('resend_code/',views.ResendCodeView.as_view(), name='resend_code'),
    # Login , Logout
    path('login/',views.LoginView.as_view(), name='login'),
    path('logout/',views.LogoutView.as_view(), name='logout'),
    #Profile
    path('profile/',views.ProfileView.as_view(), name='profile'),
    #ForgetPassword , ChangePassword
    path('forgot-password/',views.ForgotPasswordView.as_view(), name='forgot_password'),
    path('forgot-password-code/',views.VerifyForForgotPasswordView.as_view(), name='verify_forgot_password'),
    path('change-password/',views.ChangePasswordView.as_view(), name='change_password'),
    path('forgot-password/resend-code/',views.ResendCodeForForgotPasswordView.as_view(), name='resend_code_for_forgot_password'),
]