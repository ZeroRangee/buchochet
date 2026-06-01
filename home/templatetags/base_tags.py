from home.models import Header, Footer

from django import template
from django.db.models import Prefetch

register = template.Library()

@register.inclusion_tag("home/tags/header.html", takes_context=True)
def header_tag(context):
    print(Header.objects.prefetch_related(Prefetch('sm')).first().__dict__)
    return {
        'request': context['request'],
        'header': Header.objects.prefetch_related(Prefetch('sm')).first()
        }


@register.inclusion_tag("home/tags/footer.html", takes_context=True)
def footer_tag(context):
    return {
        'request': context['request'],
        'footer': Footer.objects.first()
        }


