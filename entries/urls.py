from rest_framework.routers import DefaultRouter
from .views import EntryViewSet, SkillViewSet, TagViewSet

router = DefaultRouter()
router.register(r'entries', EntryViewSet, basename='entry')
router.register(r'skills', SkillViewSet, basename='skill')
router.register(r'tags', TagViewSet, basename='tag')

urlpatterns = router.urls
