from django.shortcuts import redirect, render
from git import Repo
from rest_framework import views, status,
from questions.git_streak import upload_to_git
from rest_framework.response import Response
from django.http import HttpResponse


def login_view(request):
    return HttpResponse("<h1> Django Deployedssss</h1>")


class cronjob_view(views.APIView):

    def get(self, request):
        upload_to_git(commit="testing")
        return Response("success")


def dashboard(request):
    return render(request, 'dashboard.html')
