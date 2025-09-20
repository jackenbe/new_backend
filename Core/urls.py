from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import report_create, report_get

app_name='Core'
urlpatterns = [
    path('api/token', TokenObtainPairView.as_view(), name='taken_obtain_pair'),
    path('api/token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/create/', report_create, name='report_create'),
    path('api/reports/', report_get, name='report_get')
]