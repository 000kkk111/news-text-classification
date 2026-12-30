from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import News, Category


def home(request):
    # 获取最新新闻
    latest_news = News.objects.all()[:10]
    # 获取分类
    categories = Category.objects.all()
    
    return render(request, 'news/home.html', {
        'latest_news': latest_news,
        'categories': categories
    })


def news_list(request, category_id=None):
    if category_id:
        news_list = News.objects.filter(category_id=category_id)
        category = get_object_or_404(Category, id=category_id)
    else:
        news_list = News.objects.all()
        category = None
    
    # 分页
    paginator = Paginator(news_list, 10)
    page = request.GET.get('page', 1)
    news = paginator.get_page(page)
    
    # 获取所有分类
    categories = Category.objects.all()
    
    return render(request, 'news/news_list.html', {
        'news': news,
        'category': category,
        'categories': categories
    })


def news_detail(request, news_id):
    news = get_object_or_404(News, id=news_id)
    # 获取相关新闻
    related_news = News.objects.filter(category=news.category).exclude(id=news_id)[:5]
    # 获取所有分类
    categories = Category.objects.all()
    
    return render(request, 'news/news_detail.html', {
        'news': news,
        'related_news': related_news,
        'categories': categories
    })


def search(request):
    query = request.GET.get('q', '').strip()
    if query:
        news_list = News.objects.filter(title__icontains=query) | News.objects.filter(content__icontains=query)
    else:
        news_list = News.objects.none()
    
    # 分页
    paginator = Paginator(news_list, 10)
    page = request.GET.get('page', 1)
    news = paginator.get_page(page)
    
    # 获取所有分类
    categories = Category.objects.all()
    
    return render(request, 'news/search_result.html', {
        'news': news,
        'query': query,
        'categories': categories
    })
