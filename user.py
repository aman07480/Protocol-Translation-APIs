# contracts/user_pb.py
from dataclasses import dataclass

@dataclass
class UserRequest:
    user_id: int

@dataclass
class UserResponse:
    id: int
    name: str
    email: str
