def add_numbers(a,b):
    return a + b
    
def multiply_number(value):
    return 2 * value

def show_result(final_value):
    print("FINAL RESSULT: ", final_value)

num1 = 10
num2 = 5

sum_result = add_numbers(num1,num2)
multiply_result = multiply_number(sum_result)
show_result(multiply_result)