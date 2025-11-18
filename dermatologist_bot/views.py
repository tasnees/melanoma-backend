from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .model import DermatologistLocator

class DermatologistChatbotAPI(APIView):
    def __init__(self):
        super().__init__()
        self.bot = DermatologistLocator()
    
    def post(self, request):
        user_message = request.data.get('message', '')
        
        if not user_message:
            return Response(
                {"error": "Message is required"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        response = self.bot.process_message(user_message)
        return Response(response)
