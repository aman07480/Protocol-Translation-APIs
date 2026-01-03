# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from translator.rest_to_grpc import translate_rest_to_grpc
from translator.grpc_to_rest import translate_grpc_to_rest
from internal.grpc.user_service import GetUser

class UserAPIView(APIView):

    def post(self, request):
        grpc_request = translate_rest_to_grpc(request.data)
        grpc_response = GetUser(grpc_request)
        rest_response = translate_grpc_to_rest(grpc_response)

        return Response(rest_response)
