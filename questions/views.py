from cmath import log
from datetime import datetime

from django.shortcuts import redirect, render
from git import Repo
from rest_framework import views, status, generics
from questions.models import Answers, Question
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.http import HttpResponse

from django.contrib import messages


def login_view(request):
    file_path = 'file.txt'
    repo_path = 'https://github.com/samir321-pixel/git-streak.git'
    git_token = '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'

    # create or open the file and write the current date/time to it
    with open(file_path, 'a') as f:
        f.write('\n' + datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

    # create a Git Repo object
    repo = Repo(repo_path)
    print(repo)
    # add the file and commit the changes
    repo.index.add([file_path])
    repo.index.commit('Committing daily file')

    # push the changes to the remote repository
    origin = repo.remote(name='origin')
    origin.push()
    return HttpResponse("<h1> Django Deployedssss</h1>")
    # messages.info(request, 'Account not found')
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user_obj = User.objects.filter(username=email)
        if not user_obj.exists():
            messages.info(request, 'Account not found')
            return redirect('/register/')

        user_obj = authenticate(username=email, password=password)

        if user_obj:
            login(request, user_obj)
            return redirect('/dashboard/')

        messages.info(request, 'Invalid password')
        return redirect('/')

    return render(request, 'login.html')


def register_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user_obj = User.objects.filter(username=email)

        if user_obj.exists():
            messages.info(request, 'Username is already taken')
            return redirect('/register/')

        user_obj = User.objects.create(username=email)
        user_obj.set_password(password)
        user_obj.save()
        messages.info(request, 'Account created')
        return redirect('/')

    return render(request, 'register.html')


class cronjob_view(views.APIView):

    def get(self, request):
        file_path = 'file.txt'
        repo_path = 'https://github.com/samir321-pixel/git-streak.git'
        git_token = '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'

        # create or open the file and write the current date/time to it
        with open(file_path, 'a') as f:
            f.write('\n' + datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

        # create a Git Repo object
        repo = Repo(repo_path)
        print(repo)
        # add the file and commit the changes
        repo.index.add([file_path])
        repo.index.commit('Committing daily file')

        # push the changes to the remote repository
        origin = repo.remote(name='origin')
        origin.push()
        return Response("success")


def dashboard(request):
    return render(request, 'dashboard.html')


def create_poll(request):
    if request.method == 'POST':
        question = request.POST.get('question')
        answers = request.POST.getlist('answers')

        question_obj = Question.objects.create(
            user=request.user,
            question_text=question
        )

        for answer in answers:
            Answers.objects.create(answer_text=answer, question=question_obj)

        messages.info(request, 'Your Poll Has been created')

        return redirect('/create_poll/')

    return render(request, 'create_poll.html')


def see_answers(request):
    questions = Question.objects.filter(user=request.user)
    return render(request, 'see_ansswers.html', {'questions': questions})


@api_view(['POST'])
@csrf_exempt
def save_question_result(request):
    data = request.data
    question_uid = data.get('question_uid')
    answer_uid = data.get('answer_uid')

    if question_uid is None and answer_uid is None:
        payload = {'data': 'both question uid and answer uid are required', 'status': False}

        return Response(payload)

    question_obj = Question.objects.get(uid=question_uid)
    answer_obj = Answers.objects.get(uid=answer_uid)
    answer_obj.counter += 1
    answer_obj.save()

    payload = {'data': question_obj.calculate_percentage(), 'status': True}

    return Response(payload)


def question_detail(request, question_uid):
    try:
        question_obj = Question.objects.get(uid=question_uid)
        context = {'question': question_obj}
        return render(request, 'question.html', context)

    except Exception as e:
        print(e)
        # return redirect('/')
