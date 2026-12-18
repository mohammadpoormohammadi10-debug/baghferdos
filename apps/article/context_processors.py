def article_groups(request):
    try:
        from .models import Article_Group
        return {
            'article_groups': Article_Group.objects.all()
        }
    except Exception:
        return {'article_groups': []}