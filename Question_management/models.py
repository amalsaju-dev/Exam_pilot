from django.db import models

# Create your models here.

from assessment_management.models import Assessment

from django.utils.text import slugify

class Question(models.Model):

    QUESTION_TYPES = (

        ("mcq","Multiple_choice"),
        ("true_or_false","True or False"),
        ("written_answer","Written Answer "),
        ("fill_blanks", "Fill in the Blanks"),
        ("file_upload", "File Upload"),
    )

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="question"
    )

    slug = models.SlugField(max_length=250, unique=True, blank=True)

    question_text = models.TextField()

    question_type = models.CharField(
        max_length=100,
        choices=QUESTION_TYPES,
        default="mcq"
    )

    question_image = models.ImageField(
        upload_to="questions/image",
        null=True,
        blank=True
    )

    marks = models.PositiveIntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self,*args,**kwargs):

        if not self.slug:

            self.slug = slugify(self.question_text)

        super().save(*args,**kwargs)


    def __str__(self):

        return self.question_text



    

  

