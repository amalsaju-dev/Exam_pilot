from django.db import models
# Create your models here.
from accounts.models import User
from assessment_management.models import Assessment
from Question_management.models import Question

class Submission(models.Model):


    STATUS_CHOICES = [
        ("in_progress", "In Progress"),
        ("submitted", "Submitted"),
        ("evaluated", "Evaluated"),
    ]

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="in_progress"
    )

    total_marks = models.PositiveIntegerField(default=0)

    marks_obtained = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    started_at = models.DateTimeField(auto_now_add=True)

    submitted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    evaluated_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.student} - {self.assessment}"


class StudentAnswer(models.Model):

    submission = models.ForeignKey(
        Submission,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="student_answers"
    )

    answer_text = models.TextField(blank=True)

    selected_option = models.CharField(
        max_length=500,
        blank=True
    )

    uploaded_file = models.FileField(
        upload_to="submissions/answers/",
        null=True,
        blank=True
    )

    is_correct = models.BooleanField(
        null=True,
        blank=True
    )

    marks_awarded = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    feedback = models.TextField(blank=True)

    answered_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["submission", "question"],
                name="unique_question_per_submission"
            )
        ]

    def __str__(self):
        return f"{self.submission} - {self.question}"