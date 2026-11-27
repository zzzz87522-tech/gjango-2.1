from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .forms import RegistrationForm, LoginForm, RequestForm
from .models import Request


def home(request):
    return render(request, 'home.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = RegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        return redirect('accounts:login')
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    error = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(request, username=form.cleaned_data['username'],
                                password=form.cleaned_data['password'])
            if user is not None:
                login(request, user)
                return redirect('accounts:cabinet')
        error = 'Неверная пара логин-пароль'
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form, 'error': error})


@login_required
def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def cabinet(request):
    user_requests = Request.objects.filter(user=request.user)

    status = request.GET.get('status')
    if status in ('new', 'in_progress', 'done'):
        user_requests = user_requests.filter(status=status)

    paginator = Paginator(user_requests, 10)
    page = request.GET.get('page')
    requests_page = paginator.get_page(page)

    return render(request, 'cabinet.html', {'requests_page': requests_page, 'current_status': status})


@login_required
def request_create(request):
    if request.method == 'POST':
        form = RequestForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, 'Заявка отправлена!')
            return redirect('accounts:cabinet')
    else:
        form = RequestForm()
    return render(request, 'request_form.html', {'form': form})


@login_required
def request_delete(request, pk):
    obj = get_object_or_404(Request, pk=pk, user=request.user, status='new')
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Заявка удалена.')
    return redirect('accounts:cabinet')
