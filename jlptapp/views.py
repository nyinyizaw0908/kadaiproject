from django.shortcuts import render


#from blogproject.blogapp.views import IndexView
# Create your views here.
from django.views.generic import CreateView, TemplateView
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
from .models import MessagePost
from .forms import PostForm

from django.views.generic import ListView 
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
from .forms import ContactForm
from django.core.mail import send_mail
from django.conf import settings



class ContactView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('jlptapp:contact_done')

    def form_valid(self, form):
        message = form.save()
        send_mail(
            subject=f"New Contact: {message.subject or 'No Subject'}",
            message=f"From: {message.name} <{message.email}>\n\n{message.message}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.DEFAULT_FROM_EMAIL],
            fail_silently=False,
        )
        return super().form_valid(form)

# ------------------- JLPT Post -------------------
class PostCreateView(CreateView):
    model = MessagePost
    form_class = PostForm
    template_name = 'post.html'
    success_url = reverse_lazy('jlptapp:post_done')

class PostDoneView(TemplateView):
    template_name = 'post_done.html'

# ------------------- Static pages -------------------
class IndexView(TemplateView):
    template_name = 'index.html'

class AboutView(TemplateView):
    template_name = 'about.html'

class QuestionView(TemplateView):
    template_name = 'question.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'JLPT Past Questions'
        context['questions_list'] = ['N5 Sample', 'N4 Sample', 'N3 Sample']
        return context

# ------------------- Message List -------------------
class MessageListView(ListView):
    model = MessagePost
    template_name = 'message_list.html'
    context_object_name = 'messages'
    ordering = ['-created_at']

class CategoryMessageListView(ListView):
    model = MessagePost
    template_name = 'category_messages.html'
    context_object_name = 'messages'

    def get_queryset(self):
        category = self.kwargs.get('category')
        return MessagePost.objects.filter(category=category).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.kwargs.get('category')
        return context
