from datetime import datetime
from rest_framework import views, status, generics
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from django.shortcuts import redirect, render
from questions.models import Answers, Question
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from github import Github
from django.contrib import messages


def upload_to_git(access_tocken, github_repo, git_branch, initial_file, folder_empl_in_git, commit):
    g = Github(access_tocken)
    repo = g.get_user().get_repo(github_repo)
    all_files = []
    contents = repo.get_contents("")
    while contents:

        file_content = contents.pop(0)
        if file_content.type == "dir":
            contents.extend(repo.get_contents(file_content.path))
        else:
            file = file_content
            all_files.append(str(file).replace('ContentFile(path="', '').replace('")', ''))
    file = open("sam.txt", "w")
    file.write("Hello There\n")
    file.close()

    with open("sam.txt", 'r') as file:
        content = file.read()
    # Upload to github
    if folder_empl_in_git in all_files:
        contents = repo.get_contents(folder_empl_in_git)
        repo.update_file(contents.path, f"{commit}", content, contents.sha, branch=git_branch)
        return folder_empl_in_git + ' UPDATED'
    else:
        repo.create_file(folder_empl_in_git, f"{commit}", content, branch=git_branch)
        return folder_empl_in_git + ' CREATED'


class Git_Streak_view(views.APIView):

    def get(self, request):
        try:
            txt = datetime.now()
            x = str(txt).replace(":", "-")
            upload_file = "./views.py"
            FOLDER_EMPL_IN_GIT = f"{x}/daily/sam"
            commit = "test"
            # ACCESS_TOKEN = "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"
            # ACCESS_TOKEN = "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"
            no_expire = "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"
            GITHUB_REPO = "test"
            GIT_BRANCH = "master"
            upload_to_git(no_expire, GITHUB_REPO, GIT_BRANCH, upload_file, FOLDER_EMPL_IN_GIT, commit)
            return Response("success", status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response(str(e), status=status.HTTP_400_BAD_REQUEST)


def login_view(request):
    return HttpResponse("<h1> Django Deployed</h1>")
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
