# internal/grpc/user_service.py
from contracts.user_pb import UserRequest, UserResponse
from users.models import User

def GetUser(request: UserRequest) -> UserResponse:
    user = User.objects.get(id=request.user_id)

    return UserResponse(
        id=user.id,
        name=user.name,
        email=user.email
    )
