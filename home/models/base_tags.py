from django.db import models
from wagtail.snippets.models import register_snippet
from wagtail.images.models import Image
from wagtail.admin.panels import FieldPanel, InlinePanel
from modelcluster.models import ClusterableModel

@register_snippet
class Footer(ClusterableModel):
    pass


@register_snippet
class Header(ClusterableModel):
    logo = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )
    
    name = models.CharField(max_length=255, verbose_name="Название компани")
    service_name = models.CharField(max_length=255, verbose_name="Название услуги")    
    phone_number = models.CharField(max_length=20, verbose_name="Номер телефона", blank=True)

    

    panels = [
        FieldPanel('logo'),
        FieldPanel('name'),
        FieldPanel('service_name'),
        FieldPanel('phone_number'),
        InlinePanel('sm')

    ]

    def __str__(self):
        return "Шапка сайта"
    class Meta:
        verbose_name = "Шапка сайта"
        verbose_name_plural = "Шапки сайтов"
