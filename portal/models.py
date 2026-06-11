from django.db import models

class Product(models.Model):
    """
    Represents corporate software products (e.g. Smart Business 24, IUMS).
    """
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, help_text="Used in URL path (e.g. smart-business-24)")
    summary = models.CharField(max_length=400, help_text="Brief description shown on cards")
    description = models.TextField(help_text="Full detailed product writeup page")
    icon_class = models.CharField(max_length=50, default="fas fa-cube", help_text="Font Awesome class (e.g. fas fa-hospital)")
    category = models.CharField(max_length=50, default="Web Development", help_text="Category for filtering on the frontend")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']


class Service(models.Model):
    """
    Represents consulting and custom development services.
    """
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    icon_class = models.CharField(max_length=50, default="fas fa-cogs", help_text="FontAwesome icon class")
    summary = models.TextField(help_text="Short description shown on landing page grids")
    description = models.TextField(help_text="Full description of what the service details entail")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']


class ContactLead(models.Model):
    """
    Represents inquiries submitted via the public contact form.
    """
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=250)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lead from {self.name} - {self.subject}"

    class Meta:
        ordering = ['-created_at']


class BlogPost(models.Model):
    """
    Represents company news, articles, and announcements.
    """
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=400)
    content = models.TextField()
    read_time = models.IntegerField(default=5, help_text="Estimated minutes to read")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
