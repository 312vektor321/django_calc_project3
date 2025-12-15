from django.shortcuts import render
import math
from django.shortcuts import redirect
from .models import CalculationHistory

# Create your views here.
def parse_number(value):
    try:
        return float(value), None
    except ValueError:
        return None, "Некорректный ввод. Пожалуйста, вводите только числа."

def perform_calculation(num1, num2, operation):
    result = None
    error = None
    op_symbol = ""
    
    if operation == 'add':
        result = num1 + num2
        op_symbol = '+'
    elif operation == 'subtract':
        result = num1 - num2
        op_symbol = '-'
    elif operation == 'multiply':
        result = num1 * num2
        op_symbol = '*'
    elif operation == 'divide':
        if num2 == 0:
            error = "Ошибка: Деление на ноль."
        else:
            result = num1 / num2
            op_symbol = '/'
    elif operation == 'power':
        result = num1 ** num2
        op_symbol = '^'
    elif operation == 'sqrt':
        if num1 < 0:
            error = "Ошибка: Квадратный корень из отрицательного числа."
        else:
            result = math.sqrt(num1)
            op_symbol = 'sqrt'
            num2 = ""
    else:
        error = "Неизвестная операция."

    if result is not None:
        op_str = f"{num1} {op_symbol} {num2 if operation != 'sqrt' else ''} = {result}"
        return result, error, op_str
        
    return None, error, None

def save_to_history(operation_str):
    CalculationHistory.objects.create(operation_str=operation_str)

def calculator_view(request):
    context = {
        'result': request.session.pop('calc_result', None),
        'error': request.session.pop('calc_error', None),
        'last_op': request.session.pop('last_op', None),
        'last_num1': request.session.pop('last_num1', ''),
        'last_num2': request.session.pop('last_num2', ''),
        'last_operation': request.session.pop('last_operation', 'add')
    }
    return render(request, 'calculator/calculator.html', context)

def calculate(request):
    if request.method == 'POST':

        num1_str = request.POST.get('number1', '').strip()
        num2_str = request.POST.get('number2', '').strip()
        operation = request.POST.get('operation')

        num1, err1 = parse_number(num1_str)
        num2, err2 = parse_number(num2_str)

        final_result = None
        final_error = None
        operation_string = None
        
        if operation == 'sqrt':
            num2 = 0
        
        if err1:
            final_error = err1
        elif operation != 'sqrt' and err2:
            final_error = err2
        else:
            final_result, final_error, operation_string = perform_calculation(num1, num2, operation)

            if final_result is not None and final_error is None:
                save_to_history(operation_string)

        request.session['calc_result'] = final_result
        request.session['calc_error'] = final_error
        request.session['last_op'] = operation_string
        request.session['last_num1'] = num1_str
        request.session['last_num2'] = num2_str
        request.session['last_operation'] = operation

        return redirect('calculator_main')
        
    return redirect('calculator_main')

def history_view(request):
    
    if request.method == 'POST' and 'clear_history' in request.POST:
        CalculationHistory.objects.all().delete()
        return redirect('history')
        
    history = CalculationHistory.objects.all()[:10]
    
    context = {'history_records': history}
    return render(request, 'calculator/history.html', context)