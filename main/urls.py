from django.urls import path
from . import views

urlpatterns = [
    # path('review/success/', views.review_success, name='review_success'),
    path('review/<str:terminal_id>/', views.leave_review, name='leave_review'),
]

