from rest_framework.generics import GenericAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status

from accounts.serializers.media import ProfileImageSerializer
from accounts.models import UserFile
from accounts.serializers.media import UserFileSerializer
from accounts.components import UserMediaComponent

class ProfileImageView(GenericAPIView):

    serializer_class = ProfileImageSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = UserMediaComponent.update_profile_image(
            request.user,
            serializer.validated_data["image"]
        )

        return Response({
            "success": True,
            "message": "Profile image uploaded successfully.",
            "image_url": result["secure_url"]
        }, status=status.HTTP_200_OK)


class UserFileUploadView(GenericAPIView):

    serializer_class = UserFileSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user_file = UserMediaComponent.upload_user_file(
            request.user,
            serializer.validated_data["file"]
        )

        return Response({
            "success": True,
            "message": "File uploaded successfully.",
            "file": {
                "id": user_file.id,
                "file_url": user_file.file_url,
                "original_name": user_file.original_name,
                "resource_type": user_file.resource_type,
                "uploaded_at": user_file.uploaded_at
            }
        }, status=status.HTTP_201_CREATED)
    