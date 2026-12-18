from django.shortcuts import render
from django.db.models import Q
from apps.article.models import Article
from apps.workshops.models import Workshop
from apps.memories.models import Memory
from apps.locations.models import Location


def search_results(request):
    query = request.GET.get('q', '').strip()

    articles = Article.objects.none()
    workshops = Workshop.objects.none()
    memories = Memory.objects.none()
    locations = Location.objects.none()

    if query:

        articles = Article.objects.filter(
            Q(Article_Title__icontains=query) |
            Q(Abstract__icontains=query) |
            Q(Main_Article_Text__icontains=query) |
            Q(Keywords__icontains=query),
            Status=True
        ).order_by('-Registration_Date')


        workshops = Workshop.objects.select_related('Workshop_Status_Code').filter(
            Q(Workshop_Title__icontains=query) |
            Q(Description__icontains=query) |
            Q(Instructor_Full_Name__icontains=query) |
            Q(Venue__icontains=query)
        ).order_by('-Registration_Date')


        memories = Memory.objects.filter(
            Q(Memory_Text__icontains=query),
            Status=True
        ).order_by('-Date_of_Entry')

        locations = Location.objects.filter(
            Q(Location_Title__icontains=query) |
            Q(Description__icontains=query)
        )

    total_results = (
        articles.count() +
        workshops.count() +
        memories.count() +
        locations.count()
    )

    context = {
        'query': query,
        'articles': articles,
        'workshops': workshops,
        'memories': memories,
        'locations': locations,
        'total_results': total_results,
    }
    return render(request, 'search/search_results.html', context)