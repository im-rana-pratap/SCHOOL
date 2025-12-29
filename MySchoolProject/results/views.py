from django.shortcuts import render
from .models import Student, Mark, ClassLevel, SessionYear

def search_result(request):
    result_data = None
    error_message = None
    all_classes = ClassLevel.objects.all()
    all_sessions = SessionYear.objects.all() # Saare saal HTML ko bhejna

    if request.method == "POST":
        roll = request.POST.get('roll_number')
        class_id = request.POST.get('class_id')
        session_id = request.POST.get('session_id') # Year ID lena
        
        try:
            # Roll No, Class aur Session teeno se filter karna
            student = Student.objects.get(roll_number=roll, class_level_id=class_id, session_id=session_id)
            marks = Mark.objects.filter(student=student)
            
            if marks.exists():
                total_obtained = sum(m.marks_obtained for m in marks)
                total_possible = sum(m.total_marks for m in marks)
                percentage = (total_obtained / total_possible) * 100 if total_possible > 0 else 0
                is_failed = any(m.marks_obtained < 33 for m in marks)
                status = "FAIL" if is_failed else "PASS"
                
                division = "N/A"
                if not is_failed:
                    if percentage >= 60: division = "1st Division"
                    elif percentage >= 45: division = "2nd Division"
                    elif percentage >= 33: division = "3rd Division"
                
                result_data = {
                    'student': student,
                    'marks': marks,
                    'total_obtained': total_obtained,
                    'total_possible': total_possible,
                    'percentage': round(percentage, 2),
                    'status': status,
                    'division': division,
                }
            else:
                error_message = "Marks currently unavailable for this session."
        except Student.DoesNotExist:
            error_message = "Record not found! Please check Roll No, Class and Session."

    return render(request, 'results/index.html', {
        'result': result_data, 
        'error': error_message,
        'all_classes': all_classes,
        'all_sessions': all_sessions # Dropdown ke liye
    })