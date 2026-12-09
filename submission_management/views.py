
from django.shortcuts import get_object_or_404
from django.utils import timezone

from rest_framework.generics import ListCreateAPIView,RetrieveAPIView
from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework import (
    permissions,
    authentication,
    serializers,
    status
)

from submission_management.models import StudentAnswer, Submission

from submission_management.serializers import (
    StudentAnswerSerializer,
    SubmissionSerializer
)


# Student Submission List and Create View

class SubmissionListCreateView(ListCreateAPIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = SubmissionSerializer

    def get_queryset(self):

        return Submission.objects.filter(
            student=self.request.user
        )

    def perform_create(self, serializer):

        assessment_id = self.request.data.get("assessment")

        if not assessment_id:
            raise serializers.ValidationError(
                {"assessment": "Assessment ID is required."}
            )

        # Check existing active attempt

        active_submission = Submission.objects.filter(
            student=self.request.user,
            assessment_id=assessment_id,
            status="in_progress"
        ).exists()

        if active_submission:
            raise serializers.ValidationError(
                "You already have an active attempt for this assessment."
            )

        # Create new attempt

        serializer.save(
            student=self.request.user
        )


# Student Answer List and Create View

class StudentAnswerListCreateView(ListCreateAPIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = StudentAnswerSerializer

    def get_queryset(self):

        queryset = StudentAnswer.objects.filter(
            submission__student=self.request.user,
            submission_id=self.kwargs["pk"]
        )

        question_id = self.request.query_params.get(
            "question_id"
        )

        if question_id:
            queryset = queryset.filter(
                question_id=question_id
            )

        return queryset

    def perform_create(self, serializer):

        submission = get_object_or_404(
            Submission,
            id=self.kwargs["pk"],
            student=self.request.user,
            status="in_progress"
        )

        question = serializer.validated_data["question"]

        # Validate question belongs to assessment

        if question.assessment_id != submission.assessment_id:
            raise serializers.ValidationError(
                "This question does not belong to this assessment."
            )

        serializer.save(
            submission=submission
        )


# Submit Assessment View

class SubmitAssessmentView(ListCreateAPIView):
    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = SubmissionSerializer

    def perform_create(self, serializer):

        submission = get_object_or_404(
            Submission,
            id=self.kwargs["pk"],
            student=self.request.user,
            status="in_progress"
        )

        submission.status = "submitted"
        submission.submitted_at = timezone.now()

        submission.save(
            update_fields=[
                "status",
                "submitted_at"
            ]
        )
from decimal import Decimal, InvalidOperation
from django.db import transaction


# Tutor Evaluation View

class EvaluateSubmissionView(APIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    def post(self, request, pk):

        # 1. Get the submission
        submission = get_object_or_404(
            Submission,
            id=pk,
            assessment__tutor=request.user,
            status="submitted"
        )

        # 2. Get student answers
        answers = submission.answers.all()

        # 3. Evaluate each answer
        for answer in answers:

            answer_id = answer.id

            for item in request.data["answers"]:

                if item["answer_id"] == answer_id:

                    answer.marks_awarded = item["marks_awarded"]
                    answer.is_correct = item["is_correct"]
                    answer.feedback = item.get("feedback", "")

                    answer.save()

        # 4. Calculate total marks
        total = sum(
            answer.marks_awarded for answer in answers
        )

        # 5. Update submission
        submission.marks_obtained = total
        submission.total_marks = submission.assessment.total_marks
        submission.status = "evaluated"
        submission.evaluated_at = timezone.now()

        submission.save()

        return Response({
            "message": "Assessment evaluated successfully",
            "marks_obtained": submission.marks_obtained,
            "status": submission.status
        })


    # Student Submission Detail View

class SubmissionDetailView(RetrieveAPIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = SubmissionSerializer

    def get_queryset(self):

        return Submission.objects.filter(
            student=self.request.user
        )