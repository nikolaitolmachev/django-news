from rest_framework import routers

from . import views


router = routers.SimpleRouter()
router.register(r'news', views.NewsViewSet, basename='api')

urlpatterns = router.urls
