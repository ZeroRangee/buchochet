from django.db import models
from modelcluster.fields import ParentalKey




class SocialMedia(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название социальной сети") 
    logo = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        verbose_name="Иконка социальной сети"
    ) 
    url = models.URLField(verbose_name="Ссылка на социальную сеть")

    header = ParentalKey(
            'Header',
            on_delete=models.CASCADE,
            related_name="sm",
    )


    def __str__(self):
        return self.name
