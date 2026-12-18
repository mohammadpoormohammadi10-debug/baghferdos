from django.shortcuts import render, get_object_or_404
from django.db.models import F, Avg
from .models import Article, Article_Group ,Article_Rating


def index(request):
    articles = Article.objects.filter(Status=True).order_by('-Registration_Date')
    return render(request, 'article/article_list.html', {'articles': articles})


def article_category(request, pk):
    category = get_object_or_404(Article_Group, pk=pk)
    articles = Article.objects.filter(Status=True, Article_Category_Code=category).order_by('-Registration_Date')
    return render(request, 'article/article_list.html', {
        'articles': articles,
        'category_title': category,
    })


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk, Status=True)
    Article.objects.filter(pk=pk).update(View_Count=F('View_Count') + 1)
    article.refresh_from_db(fields=['View_Count'])

    related = Article.objects.filter(
        Status=True,
        Article_Category_Code=article.Article_Category_Code
    ).exclude(pk=pk).order_by('-Registration_Date')[:3]

    ratings =Article_Rating.objects.filter(Article_Code=article) 
    avg_rating = ratings.aggregate(avg=Avg('Points_Value'))['avg'] or 0

    return render(request, 'article/article_detail.html', {
        'article': article,
        'related_articles': related,
        'avg_rating': avg_rating,
        'ratings_count': ratings.count(),
    })