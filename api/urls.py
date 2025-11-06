from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet,
    ProjectViewSet,
    ProjectFileViewSet,
    ProjectLinkViewSet,
    ProjectCommentViewSet
)

router = DefaultRouter()
router.register(r'users' , UserViewSet)
router.register(r'projects' , ProjectViewSet)
router.register(r'files' , ProjectFileViewSet)
router.register(r'links' , ProjectLinkViewSet)
router.register(r'comments' , ProjectCommentViewSet)

urlpatterns = router.urls