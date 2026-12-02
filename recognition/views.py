from rest_framework.parsers import MultiPartParser

from .models import Auto
from .serializers import AutoSerializer
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet
from fast_alpr import ALPR

class Recognition(ModelViewSet):
    permission_classes = (AllowAny,)
    queryset = Auto.objects.all()
    serializer_class = AutoSerializer
    parser_classes = [MultiPartParser]
    http_method_names = ['get', 'post', 'delete']

    lookup_field = "uuid"
    lookup_url_kwarg = "auto_uuid"

    def get_queryset(self):
        return Auto.objects.filter(uuid=self.kwargs['auto_uuid'])

    def perform_create(self, serializer):
        data_car = serializer.save()
        photo_url = data_car.photo.path

        alpr = ALPR(
            detector_model="yolo-v9-t-384-license-plate-end2end",
            ocr_model="cct-xs-v2-global-model",
        )

        alpr_results = alpr.predict(photo_url)

        list_numbers = []
        for car in alpr_results:
            num = car.ocr.text
            if num != "":
                list_numbers.append(num)

        data_car.numbers = list_numbers
        data_car.save(update_fields=["numbers"])
