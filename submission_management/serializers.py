
from rest_framework import serializers

from .models import Submission, StudentAnswer


class SubmissionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Submission
        fields = "__all__"

        read_only_fields = [
            "id",
            "student",
            "status",
            "total_marks",
            "marks_obtained",
            "started_at",
            "submitted_at",
            "evaluated_at",
        ]


class StudentAnswerSerializer(serializers.ModelSerializer):

    class Meta:
        model = StudentAnswer
        fields = "__all__"

        read_only_fields = [
            "id",
            "submission",
            "is_correct",
            "marks_awarded",
            "feedback",
            "answered_at",
        ]
