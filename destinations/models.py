from django.db import models


class Region(models.Model):
    name        = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class DestinationType(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Destination(models.Model):
    name               = models.CharField(max_length=200)
    region             = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='destinations')
    destination_type   = models.ForeignKey(DestinationType, on_delete=models.SET_NULL, null=True, related_name='destinations')
    short_description  = models.CharField(max_length=300)
    full_description   = models.TextField()
    highlights         = models.TextField(help_text='One highlight per line')
    best_time_to_visit = models.CharField(max_length=200)
    travel_tips        = models.TextField()
    image              = models.ImageField(upload_to='destinations/', blank=True)
    latitude           = models.FloatField()
    longitude          = models.FloatField()
    is_featured        = models.BooleanField(default=False)
    created_at         = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def get_highlights_list(self):
        return [h.strip() for h in self.highlights.splitlines() if h.strip()]

    def get_travel_tips_list(self):
        return [t.strip() for t in self.travel_tips.splitlines() if t.strip()]

    class Meta:
        ordering = ['name']
