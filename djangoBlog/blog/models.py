from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=30) # name of a category for blog post, max 30 letter 

    class Meta: 
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=255)
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True) 
    # auto_now_add=True assigns the current date and time to this field 
    # whenever you create an instance of this class
    last_modified = models.DateTimeField(auto_now=True)
    # auto_now=True assigns the current date and time to this field 
    # whenever an instance of this class is saved
    categories = models.ManyToManyField("Category", related_name="posts")
    # ManyToManyField takes two arguments 
    # - The first is the model that it applies to—in this case, Category
    # - The second allows you to access the relationship from a Category object
    # By adding a related_name of posts, you can access category.posts
    # to get a list of posts with that category

    def __str__(self):
        return self.title

class Comment(models.Model):
    # author field for users to add a name or alias
    # body field for the body of the comment
    author = models.CharField(max_length=60)
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    post = models.ForeignKey("Post", on_delete=models.CASCADE)
    # ForeignKey field is similar to the ManyToManyField 
    # but instead defines a many-to-one relationship
    # (many comments can be assigned to one post)
    # on_delete=models.CASCADE when a post is deleted, delete all its comments
     
    def __str__(self):
        return f"{self.author} on '{self.post}'"