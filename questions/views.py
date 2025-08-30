from rest_framework import views, status
from questions.git_streak import upload_to_git
from rest_framework.response import Response
from django.http import HttpResponse
from questions.models import UserData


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


class TrackVisitorAPIView(views.APIView):
    """
    Handles HTTP POST requests for saving user visitor data.

    The `TrackVisitorAPIView` class is a Django REST Framework API view that processes
    incoming HTTP POST requests to collect and save visitor information. The main
    purpose of this view is to gather the visitor's ID and their IP address
    from the request, store this data in the database, and provide a response to
    confirm the operation's success.

    Attributes:
        None
    """

    def post(self, request, *args, **kwargs):
        """
        Handles HTTP POST requests for saving user visitor data.

        The method extracts the 'visitor_id' from the request data and the client IP
        address from the request metadata. It then creates and saves a new UserData
        record using the extracted IP address. Finally, it returns a response
        containing the visitor ID, the IP address, and a success status.

        Parameters:
            request (Request): The HTTP request object containing the request data.
            *args: Additional positional arguments.
            **kwargs: Additional keyword arguments.

        Returns:
            Response: An HTTP response object containing the operation's success
            status, the provided visitor ID, and the extracted IP address.

        Raises:
            None
        """
        visitor_id = request.data.get("visitor_id", "")
        print(request.data)
        # Get client IP
        ip = request.META.get("HTTP_X_FORWARDED_FOR", "Not Found")
        if ip:
            ip = ip.split(",")[0]
        else:
            ip = request.META.get("REMOTE_ADDR", "Not Found")

        # Save visitor_id (you can also save IP if you add a field)
        UserData.objects.create(user_id=ip)

        return Response(
            {"success": True, "visitor_id": visitor_id, "ip": ip},
            status=status.HTTP_201_CREATED
        )
