from django.urls import path
from . import views

app_name = 'jlptapp'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),  
    path('question/', views.QuestionView.as_view(), name='question'),
    path('messages/', views.MessageListView.as_view(), name='message_list'), 
    path('category/<str:category>/', views.CategoryMessageListView.as_view(), name='category_messages'),
 
    path('about/', views.AboutView.as_view(), name='about'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('contact_done/', views.TemplateView.as_view(template_name='contact_done.html'), name='contact_done'),
    path('post/', views.PostCreateView.as_view(), name='post_new'),
    path('post_done/', views.PostDoneView.as_view(), name='post_done'),
    
    
]
