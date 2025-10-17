from django.urls import path
from . import views

urlpatterns = [
    path('get-student-id/', views.GetStudentId.as_view(), name='get_student_id'),
    path('get-student-sections/', views.GetStudentSections.as_view(), name='get_student_sections'),
    path('get-section-events/', views.GetSectionEvents.as_view(), name='get_section_events'),
    path('get-student-grades/', views.GetStudentGrades.as_view(), name='get_student_grades'),
    path('get-student-balance/', views.GetStudentBalance.as_view(), name='get_student_balance'),
    path('get-student-details/', views.GetStudentDetails.as_view(), name='get_student_details'),
]