from django.http import HttpResponse
from datetime import date

# Create your views here.
def index(request):
    template = "<html>"\
                "<head><title>First App</title></head>"\
                "<body>"\
                "<h1>Welcome to the First App!</h1>"\
                "<p>This is a simple Django application.</p>"\
                "</body>"\
                "</html>"
    return HttpResponse(content=template)

def about(request):
    template = "<html>"\
                "<head><title>About Us</title></head>"\
                "<body>"\
                "<h1>About Us</h1>"\
                "<p>This app is built to demonstrate Django's capabilities.</p>"\
                "</body>"\
                "</html>"
    return HttpResponse(content=template)

def get_date(request):
    today = date.today()
    template = f"<html>"\
                f"<head><title>Today's Date</title></head>"\
                f"<body>"\
                f"<h1>Today's Date</h1>"\
                f"<p>Today's date is: {today.strftime('%B %d, %Y')}</p>"\
                f"</body>"\
                f"</html>"
    return HttpResponse(content=template)

