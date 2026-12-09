from rest_framework import serializers

from submission_management.models import (
    Submission,
    StudentAnswer
)


class StudentAnswerSerializer(serializers.ModelSerializer):

    question_text = serializers.CharField(
        source="question.question_text",
        read_only=True
    )

    class Meta:
        model = StudentAnswer
        fields = "__all__"

        read_only_fields = [
            "id",
            "submission",
            "is_correct",
            "marks_awarded",
            "feedback",
            "answered_at"
        ]


class SubmissionSerializer(serializers.ModelSerializer):

    answers = StudentAnswerSerializer(
        many=True,
        read_only=True
    )

    assessment_title = serializers.CharField(
        source="assessment.title",
        read_only=True
    )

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
            "evaluated_at"
        ]