from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .forms import (RegistrationForm, LoginForm, RequestForm,
                    StatusInProgressForm, StatusDoneForm, CategoryForm)
from .models import Request, Category

admin_required = user_passes_test(lambda u: u.is_superuser,
                                  login_url='accounts:login')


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


@admin_required
def admin_panel(request):
    all_requests = Request.objects.select_related('user', 'category')
    return render(request, 'superadmin_panel.html', {
        'requests_list': all_requests,
        'in_progress_form': StatusInProgressForm(),
        'done_form': StatusDoneForm(),
    })


@admin_required
def request_status(request, pk, action):
    obj = get_object_or_404(Request, pk=pk)
    if obj.status != 'new':
        messages.error(request, 'Смена статуса невозможна: заявка уже в работе или выполнена.')
        return redirect('accounts:admin_panel')

    if request.method == 'POST':
        if action == 'in_progress':
            form = StatusInProgressForm(request.POST, instance=obj)
            if form.is_valid():
                obj.status = 'in_progress'
                form.save()
                messages.success(request, 'Статус изменён на «Принято в работу».')
            else:
                messages.error(request, 'Укажите комментарий — без него заявка не принимается в работу.')
        elif action == 'done':
            form = StatusDoneForm(request.POST, request.FILES, instance=obj)
            if form.is_valid():
                obj.status = 'done'
                form.save()
                messages.success(request, 'Статус изменён на «Выполнено».')
            else:
                messages.error(request, 'Прикрепите изображение дизайна (jpg, jpeg, png, bmp до 2 МБ).')
    return redirect('accounts:admin_panel')


@admin_required
def admin_categories(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Категория добавлена.')
            return redirect('accounts:admin_categories')
    else:
        form = CategoryForm()
    return render(request, 'superadmin_categories.html',
                  {'categories': Category.objects.all(), 'form': form})


@admin_required
def category_delete(request, pk):
    obj = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Категория и её заявки удалены.')
    return redirect('accounts:admin_categories')

def admin_edit_category(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        if name:
            category.name = name
            category.save()
            return redirect('accounts:admin_categories')

    return render(request, 'superadmin_edit_category.html', {'category': category})