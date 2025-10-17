import json
from django.shortcuts import render
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes
from .utilties import *
from authenti.authen import authenticate, create_sha256_hash

# Create your views here.
@extend_schema(
    tags=['General'],
    summary="Get Current Academic Period",
    description="Retrieve the current academic year and term information. This endpoint provides the active academic period for the system.",
    responses={
        200: {
            'description': 'Current academic period retrieved successfully',
            'type': 'object',
            'properties': {
                'CurrentYear': {
                    'type': 'string',
                    'description': 'Current academic year',
                    'example': '2024'
                },
                'CurrentTerm': {
                    'type': 'string',
                    'description': 'Current academic term',
                    'example': 'Fall'
                }
            }
        },
        500: {
            'description': 'Internal server error',
            'type': 'object',
            'properties': {
                'error': {
                    'type': 'string',
                    'example': 'Unable to retrieve current period'
                }
            }
        }
    },
    examples=[
        OpenApiExample(
            'Success Response',
            value={
                'CurrentYear': '2024',
                'CurrentTerm': 'Fall'
            },
            response_only=True,
            status_codes=['200']
        ),
        OpenApiExample(
            'Error Response',
            value={'error': 'Unable to retrieve current period'},
            response_only=True,
            status_codes=['500']
        )
    ]
)
class GetCurrentPeriod(APIView):
    def get(self, request, *args, **kwargs):
        
        app_id = request.headers.get('App-id')
        app_secret_key = request.headers.get('App-secret-key')
                
        # Validate required parameters
        if not app_id:
            return Response({"error": "App Id is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not app_secret_key:
            return Response({"error": "App Secret Key is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not authenticate(app_id, create_sha256_hash(app_secret_key)):
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        general = General()
        currentYear, currentTerm = str(general.get_current_period()[0]).split("/")
        responseData = {
            "CurrentYear": currentYear,
            "CurrentTerm": currentTerm
        }
        
        return Response(responseData, status=status.HTTP_200_OK)
    
