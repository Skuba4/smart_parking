from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularRedocView, SpectacularSwaggerView, SpectacularAPIView
from recognition.views import Recognition


urlpatterns = [
    path('admin/', admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    path("auto/", Recognition.as_view(
                {
                    "post": "create",
                }
            ),
        ),
    path("auto/<uuid:auto_uuid>/", Recognition.as_view(
                {
                    "get": "retrieve",
                    "delete": "destroy",
                }
            ),
        ),
]
