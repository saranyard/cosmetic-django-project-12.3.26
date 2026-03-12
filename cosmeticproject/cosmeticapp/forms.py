# from django import forms
# from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# from django.contrib.auth.models import User
# from django.contrib.auth import authenticate

# # Custom Register Form
# # class CustomRegisterForm(UserCreationForm):
# #     full_name = forms.CharField(
# #         max_length=100,
# #         widget=forms.TextInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Full Name'
# #         }),
# #         label="Full Name"
# #     )
# #     email = forms.EmailField(
# #         widget=forms.EmailInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Email Id'
# #         }),
# #         label="Email Id"
# #     )
# #     password1 = forms.CharField(
# #         widget=forms.PasswordInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Enter Password'
# #         }),
# #         label="Password"
# #     )
# #     password2 = forms.CharField(
# #         widget=forms.PasswordInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Confirm Password'
# #         }),
# #         label="Confirm Password"
# #     )

# #     class Meta:
# #         model = User
# #         fields = ['username', 'email', 'password1', 'password2']
# #         labels = {
# #             'username': 'Username',
# #             'email': 'Email Id',
# #         }
# #         help_texts = {
# #             'username': None,   # removes "150 characters or fewer..." text
# #             'email': None,
# #         }



# class CustomRegisterForm(UserCreationForm):
#     full_name = forms.CharField(
#         max_length=100,
#         widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
#         label="Full Name"
#     )
#     email = forms.EmailField(
#         widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Id'}),
#         label="Email Id"
#     )

#     class Meta:
#         model = User
#         fields = ['username', 'email', 'password1', 'password2']
#         labels = {
#             'username': 'Username',
#             'email': 'Email Id',
#         }
#         help_texts = {
#             'username': None,
#             'email': None,
#         }

#     # ✅ Add this method here
#     def clean_email(self):
#         email = self.cleaned_data.get('email')
#         if User.objects.filter(email=email).exists():
#             raise forms.ValidationError("Email already registered")
#         return email

#     def save(self, commit=True):
#         user = super().save(commit=False)
#         full_name = self.cleaned_data.get('full_name')
#         if full_name:
#             parts = full_name.strip().split(' ', 1)
#             user.first_name = parts[0]
#             if len(parts) > 1:
#                 user.last_name = parts[1]
#         user.email = self.cleaned_data['email']
#         if commit:
#             user.save()
#         return user




# # Custom Login Form
# # class CustomLoginForm(AuthenticationForm):
# #     username = forms.CharField(
# #         widget=forms.TextInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Email Id'
# #         }),
# #         label="Email Id"
# #     )
# #     password = forms.CharField(
# #         widget=forms.PasswordInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Enter Password'
# #         }),
# #         label="Password"
# #     )

# # class CustomLoginForm(AuthenticationForm):
# #     username = forms.EmailField(
# #         widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Id'}),
# #         label="Email Id"
# #     )
# #     password = forms.CharField(
# #         widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'}),
# #         label="Password"
# #     )

# #     def clean(self):
# #         email = self.cleaned_data.get('username')
# #         password = self.cleaned_data.get('password')

# #         # Check if user exists
# #         try:
# #             user = User.objects.get(email=email)
# #         except User.DoesNotExist:
# #             raise forms.ValidationError("Invalid email or password")

# #         if not user.check_password(password):
# #             raise forms.ValidationError("Invalid email or password")

# #         # Authenticate internally by username
# #         self.user_cache = authenticate(username=user.username, password=password)
# #         if self.user_cache is None:
# #             raise forms.ValidationError("Invalid email or password")

# #         return self.cleaned_data





# from django.contrib.auth import authenticate

# class CustomLoginForm(AuthenticationForm):
#     username = forms.EmailField(
#         widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Id'}),
#         label="Email Id"
#     )
#     password = forms.CharField(
#         widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'}),
#         label="Password"
#     )

#     def clean(self):
#         email = self.cleaned_data.get('username')
#         password = self.cleaned_data.get('password')

#         try:
#             user = User.objects.get(email=email)
#         except User.DoesNotExist:
#             raise forms.ValidationError("Invalid email or password")

#         if not user.check_password(password):
#             raise forms.ValidationError("Invalid email or password")

#         self.user_cache = authenticate(username=user.username, password=password)
#         return self.cleaned_data





# # class CustomLoginForm(AuthenticationForm):
# #     username = forms.EmailField(
# #         widget=forms.EmailInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Email Id'
# #         }),
# #         label="Email Id"
# #     )
# #     password = forms.CharField(
# #         widget=forms.PasswordInput(attrs={
# #             'class': 'form-control',
# #             'placeholder': 'Enter Password'
# #         }),
# #         label="Password"
# #     )

# #     def clean(self):
# #         email = self.cleaned_data.get('username')
# #         password = self.cleaned_data.get('password')

# #         # Validate email format automatically (EmailField does regex check)
# #         try:
# #             user = User.objects.get(email=email)
# #         except User.DoesNotExist:
# #             raise forms.ValidationError("Invalid email or password")

# #         if not user.check_password(password):
# #             raise forms.ValidationError("Invalid email or password")

# #         # Authenticate using the username internally
# #         self.user_cache = authenticate(username=user.username, password=password)
# #         return self.cleaned_data














from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

# -------- Custom Register Form --------
class CustomRegisterForm(UserCreationForm):
    full_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
        label="Full Name"
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Id'}),
        label="Email Id"
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {'username': 'Username', 'email': 'Email Id'}
        help_texts = {'username': None, 'email': None}

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already registered")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        full_name = self.cleaned_data.get('full_name')
        if full_name:
            parts = full_name.strip().split(' ', 1)
            user.first_name = parts[0]
            if len(parts) > 1:
                user.last_name = parts[1]
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


# -------- Custom Login Form --------
class CustomLoginForm(AuthenticationForm):
    username = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Id'}),
        label="Email Id"
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'}),
        label="Password"
    )

    def clean(self):
        email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise forms.ValidationError("Invalid email or password")

        if not user.check_password(password):
            raise forms.ValidationError("Invalid email or password")

        self.user_cache = authenticate(username=user.username, password=password)
        if self.user_cache is None:
            raise forms.ValidationError("Invalid email or password")

        return self.cleaned_data