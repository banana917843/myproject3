from django.conf import settings
from django.db import models


class BlogPost(models.Model):
    """One article = one database record (Blog + Protected Blog)."""

    title = models.CharField("标题", max_length=200)
    text = models.TextField("正文")
    date_added = models.DateTimeField("发布时间", auto_now_add=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="作者",
        on_delete=models.CASCADE,
        related_name="blog_posts",
    )

    class Meta:
        ordering = ["-date_added"]
        verbose_name = "博文"
        verbose_name_plural = "博文"

    def __str__(self):
        return self.title
