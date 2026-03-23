from django.urls import path
from . import views

urlpatterns = [
    path('',views.BoardListView.as_view(), name='home'),
    path('board/<int:board_id>/', views.BoardTopicsView.as_view(), name='board_topics'),
    path ('board/<int:board_id>/new/', views.NewTopicView.as_view(), name='new_topic'),
    path('board/<int:board_id>/<int:topic_id>/', views.TopicPostsView.as_view(), name='topic_posts'),
    path('board/<int:board_id>/<int:topic_id>/reply/', views.ReplyTopicView.as_view(), name='reply_topic'),
    path('board/<int:board_id>/<int:topic_id>/post/<int:post_id>/edit/', views.PostView.as_view(), name='edit_post'),
]