import cloudinary.uploader


class MediaComponent:

    @staticmethod
    def upload_file(file, folder, resource_type="auto"):
        return cloudinary.uploader.upload(
            file,
            folder=folder,
            resource_type=resource_type
        )

    @staticmethod
    def delete_file(public_id, resource_type="image"):
        return cloudinary.uploader.destroy(
            public_id,
            resource_type=resource_type
        )