from django.shortcuts import render,get_object_or_404

# Create your views here.

from assessment_management.models import Assessment

from Question_management.models import Question

from Question_management.serializers import QuestionSerializer

from rest_framework.generics import CreateAPIView,RetrieveUpdateDestroyAPIView

from rest_framework import authentication,permissions

class QuestionCreateView(CreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    serializer_class = QuestionSerializer

    def perform_create(self, serializer):
         
         assessment_id = self.kwargs.get("pk")

         assessment_object = get_object_or_404(Assessment,id=assessment_id)

         return serializer.save(assessment = assessment_object)

class QuestionRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

     authentication_classes = [authentication.TokenAuthentication]
     
     permission_classes = [permissions.IsAuthenticated]
     
     serializer_class = QuestionSerializer

     queryset = Question.objects.all()

     

     


        
        

    
