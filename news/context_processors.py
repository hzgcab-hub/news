from .models import WOREDA_CHOICES, CATEGORY_CHOICES

def woredas_and_categories(request):
    # Exclude 'zone' from the dropdown so users only see the four woredas
    woredas = [choice for choice in WOREDA_CHOICES if choice[0] != 'zone']
    return {
        'woredas': woredas,
        'categories': CATEGORY_CHOICES,
    }