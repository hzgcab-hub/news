from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.core.paginator import Paginator
from .models import News, WOREDA_CHOICES, CATEGORY_CHOICES

def home(request):
    news_list = News.objects.filter(woreda='zone')
    paginator = Paginator(news_list, 9)
    page = request.GET.get('page')
    news = paginator.get_page(page)
    return render(request, 'news/home.html', {'news': news})

def woreda_news(request, woreda_code):
    if woreda_code == 'zone':
        return redirect('home')
    news_list = News.objects.filter(woreda=woreda_code)
    paginator = Paginator(news_list, 9)
    page = request.GET.get('page')
    news = paginator.get_page(page)
    woreda_name = dict(WOREDA_CHOICES).get(woreda_code, '')
    return render(request, 'news/woreda.html', {
        'news': news,
        'woreda_name': woreda_name,
        'woreda_code': woreda_code,
    })

def category_news(request, woreda_code, category_code):
    if woreda_code == 'zone':
        return redirect('home')
    news_list = News.objects.filter(woreda=woreda_code, category=category_code)
    paginator = Paginator(news_list, 9)
    page = request.GET.get('page')
    news = paginator.get_page(page)
    woreda_name = dict(WOREDA_CHOICES).get(woreda_code, '')
    category_name = dict(CATEGORY_CHOICES).get(category_code, '')
    return render(request, 'news/category.html', {
        'news': news,
        'woreda_name': woreda_name,
        'category_name': category_name,
        'woreda_code': woreda_code,
    })

def news_detail(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    return render(request, 'news/detail.html', {'news': news_item})

def about_view(request):
    return render(request, 'news/about.html')

@login_required
def news_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        woreda = request.POST.get('woreda')
        category = request.POST.get('category')
        image = request.FILES.get('image')
        News.objects.create(
            title=title,
            content=content,
            woreda=woreda,
            category=category,
            image=image,
            author=request.user
        )
        messages.success(request, 'News posted successfully!')
        return redirect('home')
    return render(request, 'news/news_form.html', {
        'woredas': WOREDA_CHOICES,
        'categories': CATEGORY_CHOICES,
    })

@login_required
def news_update(request, pk):
    news = get_object_or_404(News, pk=pk)
    if request.user != news.author and not request.user.is_superuser:
        messages.error(request, 'You are not allowed to edit this news.')
        return redirect('home')
    if request.method == 'POST':
        news.title = request.POST.get('title')
        news.content = request.POST.get('content')
        news.woreda = request.POST.get('woreda')
        news.category = request.POST.get('category')
        if request.FILES.get('image'):
            news.image = request.FILES.get('image')
        news.save()
        messages.success(request, 'News updated!')
        return redirect('news_detail', pk=news.pk)
    return render(request, 'news/news_form.html', {
        'news': news,
        'woredas': WOREDA_CHOICES,
        'categories': CATEGORY_CHOICES,
    })
def zone_category(request, category_code):
    news_list = News.objects.filter(woreda='zone', category=category_code)
    paginator = Paginator(news_list, 9)
    page = request.GET.get('page')
    news = paginator.get_page(page)
    category_name = dict(CATEGORY_CHOICES).get(category_code, '')
    return render(request, 'news/zone_category.html', {
        'news': news,
        'category_name': category_name,
        'category_code': category_code,
    })
@login_required
def news_delete(request, pk):
    news = get_object_or_404(News, pk=pk)
    if request.user == news.author or request.user.is_superuser:
        news.delete()
        messages.success(request, 'News deleted.')
    else:
        messages.error(request, 'You are not allowed to delete this news.')
    return redirect('home')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome {username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})