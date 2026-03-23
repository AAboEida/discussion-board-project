from django.shortcuts import redirect, render
from django.contrib.auth import login, authenticate, logout
from django.urls import reverse_lazy
from .form import SignUpForm
from django.views.generic import UpdateView
from django.contrib.auth.models import User

'''View to handle user signup'''
def signup(request):
    form = SignUpForm()
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    context = {'form': form}
    return render(request, 'accounts/signup.html', context)

class AccountView(UpdateView):    
    '''View to handle user account details update'''
    model = User
    fields = ['username', 'email']
    template_name = 'accounts/account.html'
    success_url = reverse_lazy('account')
    
    def get_object(self, queryset = ...):
        '''Get the user object to be updated'''
        return self.request.user
 
def logout_view(request):
    '''View to handle user logout'''
    if request.method == 'POST':
        logout(request)
    return redirect('login')  