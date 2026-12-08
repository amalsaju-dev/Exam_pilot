from rest_framework import serializers

from assessment_management.models import Assessment

from Question_management.models import Question

from Question_management.serializers import QuestionSerializer

class AssessmentSerializer(serializers.ModelSerializer):

    question_count = serializers.SerializerMethodField(read_only=True)
    questions = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Assessment

        fields = "__all__"

        read_only_fields = ["id","tutor","slug","created_at","updated_at"]


    def get_question_count(self,obj):

        return Question.objects.filter(assessment = obj).count()

    def get_questions(self,obj):

        qs = Question.objects.filter(assessment=obj)

        serializers_instance = QuestionSerializer(qs,many=True)

        return serializers_instance.data


        