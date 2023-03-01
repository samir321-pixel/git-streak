from rest_framework import views, status
from questions.git_streak import upload_to_git
from rest_framework.response import Response
from django.http import HttpResponse


def login_view(request):
    return HttpResponse("<h1> Django Deployed</h1>")


class cronjob_view(views.APIView):

    def get(self, request):
        try:
            for i in range(1, 5):
                upload_to_git(commit="streak uploaded")
            return Response({"success"}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"failed"}, status=status.HTTP_400_BAD_REQUEST)
