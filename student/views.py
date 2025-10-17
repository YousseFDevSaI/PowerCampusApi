import json
from django.shortcuts import render
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes

from authenti.authen import authenticate, create_sha256_hash
from .utilties import *

# Create your views here.
@extend_schema(
    tags=['Student'],
    summary="Get Student ID by Email",
    description="Retrieve a student's ID using their email address. This endpoint is used to identify students in the system.",
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'email': {
                    'type': 'string',
                    'format': 'email',
                    'description': 'Student email address',
                    'example': 'student@university.edu'
                }
            },
            'required': ['email']
        }
    },
    responses={
        200: {
            'description': 'Student ID retrieved successfully',
            'type': 'object',
            'properties': {
                'StudentId': {
                    'type': 'array',
                    'items': {
                        'type': 'array',
                        'items': {
                            'type': 'string'
                        }
                    },
                    'description': 'The student ID from database query result',
                    'example': [['STU123456']]
                }
            }
        },
        400: {
            'description': 'Invalid email format or missing email',
            'type': 'object',
            'properties': {
                'error': {
                    'type': 'string',
                    'example': 'Email is required'
                }
            }
        },
        404: {
            'description': 'Student not found',
            'type': 'object',
            'properties': {
                'error': {
                    'type': 'string',
                    'example': 'Student not found'
                }
            }
        }
    },
    examples=[
        OpenApiExample(
            'Success Response',
            value={'StudentId': [['STU123456']]},
            response_only=True,
            status_codes=['200']
        ),
        OpenApiExample(
            'Error Response',
            value={'error': 'Student not found'},
            response_only=True,
            status_codes=['404']
        )
    ]
)
class GetStudentId(APIView):
    def post(self, request, *args, **kwargs):
        
        app_id = request.headers.get('App-id')
        app_secret_key = request.headers.get('App-secret-key')
                
        # Validate required parameters
        if not app_id:
            return Response({"error": "App Id is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not app_secret_key:
            return Response({"error": "App Secret Key is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not authenticate(app_id, create_sha256_hash(app_secret_key)):
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        
        data = json.dumps(request.data)
        requestDictionary = json.loads(data)
        
        studentId = Student()
        id = studentId.get_student_id(requestDictionary["email"])
        responseData = {
            "StudentId": id
        }
        
        return Response(responseData, status=status.HTTP_200_OK)

@extend_schema(
    tags=['Student'],
    summary="Get Student Sections",
    description="Retrieve all sections/courses that a student is enrolled in for the current academic period.",
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'studentId': {
                    'type': 'string',
                    'description': 'Student ID to retrieve sections for',
                    'example': 'STU123456'
                }
            },
            'required': ['studentId']
        }
    },
    responses={
        200: {
            'description': 'Student sections retrieved successfully',
            'type': 'array',
            'items': {
                'type': 'object',
                'properties': {
                    'eventId': {'type': 'string', 'example': 'CS101'},
                    'eventSubType': {'type': 'string', 'example': 'LECT'},
                    'section': {'type': 'string', 'example': '01'},
                    'startDate': {'type': 'string', 'example': '01-09-2024'},
                    'endDate': {'type': 'string', 'example': '15-12-2024'},
                    'eventLongName': {'type': 'string', 'example': 'Introduction to Computer Science'}
                }
            }
        },
        400: {
            'description': 'Invalid student ID',
            'type': 'object',
            'properties': {
                'error': {
                    'type': 'string',
                    'example': 'Student ID is required'
                }
            }
        }
    }
)
class GetStudentSections(APIView):
    def post(self, request, *args, **kwargs):
        
        app_id = request.headers.get('App-id')
        app_secret_key = request.headers.get('App-secret-key')
                
        # Validate required parameters
        if not app_id:
            return Response({"error": "App Id is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not app_secret_key:
            return Response({"error": "App Secret Key is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not authenticate(app_id, create_sha256_hash(app_secret_key)):
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        
        data = json.dumps(request.data)
        requestDictionary = json.loads(data)
        
        studentId = Student()
        sections = studentId.get_student_sections(requestDictionary["studentId"])
        
        return Response(sections, status=status.HTTP_200_OK)

@extend_schema(
    tags=['Student'],
    summary="Get Section Events",
    description="Retrieve all events, assignments, and important dates for a student's enrolled sections.",
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'studentId': {
                    'type': 'string',
                    'description': 'Student ID to retrieve events for',
                    'example': 'STU123456'
                }
            },
            'required': ['studentId']
        }
    },
    responses={
        200: {
            'description': 'Section events retrieved successfully',
            'type': 'array',
            'items': {
                'type': 'object',
                'properties': {
                    'eventId': {'type': 'string', 'example': 'CS101'},
                    'eventSubType': {'type': 'string', 'example': 'LECT'},
                    'section': {'type': 'string', 'example': '01'},
                    'startDate': {'type': 'string', 'example': '01-09-2024'},
                    'endDate': {'type': 'string', 'example': '15-12-2024'},
                    'eventLongName': {'type': 'string', 'example': 'Introduction to Computer Science'},
                    'events': {
                        'type': 'array',
                        'items': {
                            'type': 'object',
                            'properties': {
                                'eventId': {'type': 'string', 'example': 'CS101'},
                                'eventSubType': {'type': 'string', 'example': 'LECT'},
                                'section': {'type': 'string', 'example': '01'},
                                'calendarDate': {'type': 'string', 'example': '15-09-2024'},
                                'buildingCode': {'type': 'string', 'example': 'SCI'},
                                'roomId': {'type': 'string', 'example': '101'},
                                'startTime': {'type': 'string', 'example': '10:00:00'},
                                'endTime': {'type': 'string', 'example': '11:15:00'},
                                'dayOfWeek': {'type': 'string', 'example': 'Monday'}
                            }
                        }
                    }
                }
            }
        }
    }
)
class GetSectionEvents(APIView):
    def post(self, request, *args, **kwargs):
        app_id = request.headers.get('App-id')
        app_secret_key = request.headers.get('App-secret-key')
                
        # Validate required parameters
        if not app_id:
            return Response({"error": "App Id is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not app_secret_key:
            return Response({"error": "App Secret Key is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not authenticate(app_id, create_sha256_hash(app_secret_key)):
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        data = json.dumps(request.data)
        requestDictionary = json.loads(data)
        
        student = Student()
        sections = student.get_section_events(requestDictionary["studentId"])
        return Response(sections, status=status.HTTP_200_OK)

@extend_schema(
    tags=['Student'],
    summary="Get Student Grades",
    description="Retrieve academic grades and performance data for a student across all enrolled sections.",
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'studentId': {
                    'type': 'string',
                    'description': 'Student ID to retrieve grades for',
                    'example': 'STU123456'
                }
            },
            'required': ['studentId']
        }
    },
    responses={
        200: {
            'description': 'Student grades retrieved successfully',
            'type': 'array',
            'items': {
                'type': 'object',
                'properties': {
                    'academicYear': {'type': 'string', 'example': '2024'},
                    'academicTerm': {'type': 'string', 'example': 'Fall'},
                    'academicSession': {'type': 'string', 'example': 'Regular'},
                    'eventId': {'type': 'string', 'example': 'CS101'},
                    'eventSubType': {'type': 'string', 'example': 'LECT'},
                    'section': {'type': 'string', 'example': '01'},
                    'startDate': {'type': 'string', 'example': '01-09-2024'},
                    'endDate': {'type': 'string', 'example': '15-12-2024'},
                    'eventLongName': {'type': 'string', 'example': 'Introduction to Computer Science'},
                    'finalGrade': {'type': 'string', 'example': 'A'}
                }
            }
        }
    }
)
class GetStudentGrades(APIView):
    def post(self, request, *args, **kwargs):
        app_id = request.headers.get('App-id')
        app_secret_key = request.headers.get('App-secret-key')
                
        # Validate required parameters
        if not app_id:
            return Response({"error": "App Id is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not app_secret_key:
            return Response({"error": "App Secret Key is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not authenticate(app_id, create_sha256_hash(app_secret_key)):
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        data = json.dumps(request.data)
        requestDictionary = json.loads(data)
        
        student = Student()
        grades = student.get_student_grades(requestDictionary["studentId"])
        return Response(grades, status=status.HTTP_200_OK)

@extend_schema(
    tags=['Student'],
    summary="Get Student Balance",
    description="Retrieve student financial balance information calculated by currency type. Returns totals for credits, debits, refunds, and net balance for each currency.",
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'studentId': {
                    'type': 'string',
                    'description': 'Student ID to retrieve balance for',
                    'example': 'STU123456'
                }
            },
            'required': ['studentId']
        }
    },
    responses={
        200: {
            'description': 'Student balance retrieved successfully',
            'type': 'array',
            'items': {
                'type': 'object',
                'properties': {
                    'currency': {'type': 'string', 'example': 'EGP'},
                    'ctotal': {'type': 'number', 'format': 'float', 'example': 31200.0, 'description': 'Total credits'},
                    'dtotal': {'type': 'number', 'format': 'float', 'example': 11700.0, 'description': 'Total debits'},
                    'rtotal': {'type': 'number', 'format': 'float', 'example': 0.0, 'description': 'Total refunds'},
                    'net_balance': {'type': 'number', 'format': 'float', 'example': 19500.0, 'description': 'Net balance (ctotal - dtotal - rtotal)'}
                }
            }
        },
        400: {
            'description': 'Invalid student ID',
            'type': 'object',
            'properties': {
                'error': {
                    'type': 'string',
                    'example': 'Student ID is required'
                }
            }
        }
    }
)
class GetStudentBalance(APIView):
    def post(self, request, *args, **kwargs):
        app_id = request.headers.get('App-id')
        app_secret_key = request.headers.get('App-secret-key')
                
        # Validate required parameters
        if not app_id:
            return Response({"error": "App Id is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not app_secret_key:
            return Response({"error": "App Secret Key is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not authenticate(app_id, create_sha256_hash(app_secret_key)):
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        data = json.dumps(request.data)
        requestDictionary = json.loads(data)
        
        student = Student()
        balance = student.get_student_balance(requestDictionary["studentId"])
        return Response(balance, status=status.HTTP_200_OK)
    

class GetStudentDetails(APIView):
    def post(self, request, *args, **kwargs):
        app_id = request.headers.get('App-id')
        app_secret_key = request.headers.get('App-secret-key')
        
        # Validate required parameters
        
        
        if not app_id:
            return Response({"error": "App Id is required"}, status=status.HTTP_400_BAD_REQUEST)
        if not app_secret_key:
            return Response({"error": "App Secret Key is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        data = json.dumps(request.data)
        requestDictionary = json.loads(data)
        
        details = Student().get_student_details(requestDictionary["email"])
        return Response(details, status=status.HTTP_200_OK)
    
        