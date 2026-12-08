
from django.shortcuts import render, get_object_or_404

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from submission_management.models import StudentAnswer, Submission

from submission_management.serializers import StudentAnswerSerializer, SubmissionSerializer

from rest_framework import permissions, authentication


class SubmissionListCreateView(ListCreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    serializer_class = SubmissionSerializer

    def get_queryset(self):

        return Submission.objects.filter(student=self.request.user)

    def perform_create(self, serializer):

        serializer.save(student=self.request.user)


class StudentAnswerListCreateView(ListCreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    serializer_class = StudentAnswerSerializer

    def get_queryset(self):

        queryset = StudentAnswer.objects.filter(
        submission__student=self.request.user,
        submission_id=self.kwargs["pk"]
    )

        question_id = self.request.query_params.get("question_id")

        if question_id:
            queryset = queryset.filter(question_id=question_id)

        return queryset




    def perform_create(self, serializer):

        submission = get_object_or_404(
            Submission,
            id=self.kwargs["pk"],
            student=self.request.user,
            status="in_progress"
        )

        serializer.save(submission=submission)
