from time import timezone
from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from .models import Board, Post, Topic
from .forms import NewTopicForm, PostForm
from django.db.models import Count
from django.views.generic import FormView, CreateView, ListView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin


class BoardListView(ListView):
    '''View to list all boards'''
    model = Board
    context_object_name = 'boards'
    template_name = 'boards/home.html'
     

class BoardTopicsView(ListView):
    '''View to list all topics in a board'''
    model = Topic
    context_object_name = 'topics'
    template_name = 'boards/topics.html'
    paginate_by = 2
    
    def get_queryset(self, **kwargs):
        '''Get the board and its topics, and annotate the topics with the number of posts'''
        self.board = get_object_or_404(Board, id=self.kwargs['board_id'])
        return self.board.topics.annotate(topic_posts_count = Count('posts')).order_by('-created_at')    
    
    def get_context_data(self, **kwargs):
        '''Add board to context data'''
        context = super().get_context_data(**kwargs)
        context['board'] = self.board
        return context

class NewTopicView(CreateView, LoginRequiredMixin):
    '''View to create a new topic in a board'''
    model = Topic
    form_class = NewTopicForm
    template_name = 'boards/new_topic.html'
    
    def dispatch(self, request, **kwargs):
        '''Get the board to which the new topic will be added'''
        self.board = get_object_or_404(Board, id=self.kwargs['board_id'])
        return super().dispatch(request, **kwargs)

    def form_valid(self, form):
        '''Save the new topic and its first post'''
        topic = form.save(commit=False)
        topic.board = self.board
        topic.created_by = self.request.user
        topic.save()
        Post.objects.create(
            message=form.cleaned_data.get('message'),
            topic=topic,
            created_by=self.request.user
        )
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        '''Add board to context data'''
        context = super().get_context_data(**kwargs)
        context['board'] = self.board
        return context
    
    def get_success_url(self):
        '''Redirect to the board topics page after creating a new topic'''
        return reverse('board_topics', kwargs={'board_id': self.board.id})  



class TopicPostsView(ListView):
    '''View to list all posts in a topic'''
    model = Post
    template_name = 'boards/topic_posts.html'
    
    def get_queryset(self, **kwargs):
        '''Get the topic and its posts, and increment the topic's view count'''
        self.topic = get_object_or_404(Topic, board__id=self.kwargs['board_id'], id=self.kwargs['topic_id'])
        session_key = f'topic_viewed_{self.topic.id}'
        if not self.request.session.get(session_key,False):
            self.topic.views += 1
            self.topic.save()
            self.request.session[session_key] = True
        return self.topic.posts.order_by('created_at')   
    
    def get_context_data(self, **kwargs):
        '''Add topic to context data'''
        context = super().get_context_data(**kwargs)
        context['topic'] = self.topic
        return context


class ReplyTopicView(LoginRequiredMixin, CreateView):
    '''View to reply to a topic'''
    model = Post
    form_class = PostForm
    template_name = 'boards/reply_topic.html'

    def dispatch(self, request, *args, **kwargs):
        '''Get the topic to be replied to'''
        self.topic = get_object_or_404(
            Topic,
            board__id=self.kwargs['board_id'],
            id=self.kwargs['topic_id']
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        '''Save the new post and update the topic's updated_by and updated_at fields'''
        post = form.save(commit=False)
        post.topic = self.topic
        post.created_by = self.request.user
        post.save()
        self.topic.updated_by = self.request.user
        self.topic.updated_at = self.post.created_at
        self.topic.save()
        return super().form_valid(form)

    def get_success_url(self):
        '''Redirect to the topic posts page after replying to a topic'''
        return reverse(
            'topic_posts',
            kwargs={
                'board_id': self.kwargs['board_id'],
                'topic_id': self.kwargs['topic_id']
            }
        )

    def get_context_data(self, **kwargs):
        '''Add topic to context data'''
        context = super().get_context_data(**kwargs)
        context['topic'] = self.topic
        return context


class ReplyTopicView(LoginRequiredMixin, CreateView):
    '''View to reply to a topic'''
    model = Post
    form_class = PostForm
    template_name = 'boards/reply_topic.html'

    def dispatch(self, request, *args, **kwargs):
        '''Get the topic to be replied to'''
        self.topic = get_object_or_404(
            Topic,
            board__id=self.kwargs['board_id'],
            id=self.kwargs['topic_id']
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        '''Save the new post and update the topic's updated_by and updated_at fields'''
        post = form.save(commit=False)
        post.topic = self.topic
        post.created_by = self.request.user
        post.save()
        return super().form_valid(form)

    def get_success_url(self):
        '''Redirect to the topic posts page after replying to a topic'''
        return reverse(
            'topic_posts',
            kwargs={
                'board_id': self.kwargs['board_id'],
                'topic_id': self.kwargs['topic_id']
            }
        )

    def get_context_data(self, **kwargs):
        '''Add topic to context data'''
        context = super().get_context_data(**kwargs)
        context['topic'] = self.topic
        return context
        
class PostView(UpdateView):    
    '''View to edit a post'''
    model = Post
    fields = ['message']
    template_name = 'boards/edit_post.html'
    
    def get_object(self, queryset = ...):
        '''Get the post to be edited'''
        return self.request.user.posts.get(id = self.kwargs['post_id'])
 
    def get_success_url(self, **kwargs):
        '''Redirect to the topic posts page after editing a post'''
        board_id = self.kwargs['board_id']
        topic_id = self.kwargs['topic_id']
        return reverse('topic_posts', kwargs={'board_id': board_id, 'topic_id': topic_id})
