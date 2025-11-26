from django.contrib.auth import login
from django.views.generic import CreateView, TemplateView, ListView, FormView
from django.urls import reverse_lazy
from django.core.mail import send_mail
from django.conf import settings

from .forms import CustomUserCreationForm


# ------------------- User signup -------------------
class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'signup.html'
    success_url = reverse_lazy('jlptapp:index')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        self.object = user
        return super().form_valid(form)

class SignUpSuccessView(TemplateView):
    template_name = 'signup_success.html'

# ------------------- Contact -------------------
