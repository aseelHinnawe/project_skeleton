from accounts.models import UserFile
from common.components import MediaComponent


class UserMediaComponent:

    @staticmethod
    def update_profile_image(user, image):
        result = MediaComponent.upload_file(
            image,
            folder="project_skeleton/profile_images",
            resource_type="image"
        )

        old_public_id = user.profile_image_public_id

        user.profile_image_url = result["secure_url"]
        user.profile_image_public_id = result["public_id"]

        user.save(update_fields=[
            "profile_image_url",
            "profile_image_public_id"
        ])

        if old_public_id:
            MediaComponent.delete_file(old_public_id)

        return result

    @staticmethod
    def upload_user_file(user, file):
        result = MediaComponent.upload_file(
            file,
            folder=f"project_skeleton/user_files/{user.id}",
            resource_type="auto"
        )

        user_file = UserFile.objects.create(
            user=user,
            file_url=result["secure_url"],
            public_id=result["public_id"],
            original_name=file.name,
            resource_type=result["resource_type"]
        )

        return user_file