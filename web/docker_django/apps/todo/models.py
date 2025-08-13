from django.db import models


class Item(models.Model):
    text = models.TextField(blank=False, null=False)
    date_posted = models.DateTimeField(auto_now_add=True, db_index=True)

    def __str__(self):
        return self.text[:50] if len(self.text) > 50 else self.text

    class Meta:
        ordering = ['-date_posted']
        verbose_name = 'Item'
        verbose_name_plural = 'Items'