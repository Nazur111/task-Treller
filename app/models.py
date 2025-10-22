from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Task(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=100, choices=[('todo', 'To do'),('inwork', 'In work'),('done','Done') ], default='todo')
    priority = models.CharField(max_length=100, choices=[('low', 'Low'), ('medium', 'Medium'), ('high', 'High')])
    date_limit = models.DateField(null = True, blank=True)
    creator = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='tasks')

class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        ordering =['created_at']

    def __str__(self):
        return f'Comment by{self.author.username} on {self.task.name}'

class Like(models.Model):
    comment = models.ForeignKey(Comment,on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='liked_comments')
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        unique_together = ('comment', 'user')