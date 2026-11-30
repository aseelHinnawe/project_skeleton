from django.contrib.auth import get_user_model, authenticate

User = get_user_model()


class UserComponent:

    @staticmethod
    def get_user_by_email(email):
        return User.objects.filter(email=email).first()

    @staticmethod
    def authenticate_user(request, email, password):
        user = UserComponent.get_user_by_email(email)

        if user is None:
            return None

        return authenticate(
            request,
            username=user.username,
            password=password
        )