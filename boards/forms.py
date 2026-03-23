from django import forms
from boards.models import Topic, Post

class NewTopicForm(forms.ModelForm):
    '''Form to handle new topic creation'''
    message = forms.CharField(widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'What is on your mind?'}), max_length=3000,
                              help_text='The max length of the text is 3000.')
    class Meta:
        model = Topic
        fields = ['subject', 'message']

class PostForm(forms.ModelForm):
    '''Form to handle post creation'''
    class Meta:
        model = Post
        fields = ['message',]         
        