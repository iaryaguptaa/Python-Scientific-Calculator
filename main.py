# 1. THE IMPORTS
from add import add
from sub import sub
from mul import mul
from div import div
from power import power
from sqrt import square_root
from log import ln, lg
from trig import sine, cosine, tangent, deg_to_rad, rad_to_deg 
from constants import get_pi

def show_menu():
    print("\n Scientific Calculator ")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (x^y)")
    print("6. Square Root (√x)")
    print("7. Trigonometry (sin, cos, tan)")
    print("8. Logarithms (ln, lg)")
    print("9. Angle Conversions (Deg<->Rad)")
    print("10. Pi (π)")
    print("11. Exit")
    print("                                 ")

def run_calculator():
    while True:
        show_menu()
        choice = input("Select an operation (1-11): ")

        if choice == '11':
            print("Exiting calculator. Goodbye!")
            break

        # PI
        if choice == '10':
            print(f"Result: {get_pi()}")
            continue # Skips the rest of the loop and shows menu again

        # TWO-INPUT OPERATIONS
        if choice in ['1', '2', '3', '4', '5']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                if choice == '1': print(f"Result: {add(num1, num2)}")
                elif choice == '2': print(f"Result: {sub(num1, num2)}")
                elif choice == '3': print(f"Result: {mul(num1, num2)}")
                elif choice == '4': print(f"Result: {div(num1, num2)}")
                elif choice == '5': print(f"Result: {power(num1, num2)}")
            except ValueError:
                print("Invalid input! Please enter numerical values.")

        # ONE-INPUT OPERATIONS
        elif choice in ['6', '7', '8', '9']:
            try:
                num = float(input("Enter the number: "))
                
                if choice == '6':
                    print(f"Result: {square_root(num)}")
                
                elif choice == '7':
                    trig_choice = input("Choose (a) sin, (b) cos, (c) tan: ").lower()
                    if trig_choice == 'a': print(f"Result: {sine(num)}")
                    elif trig_choice == 'b': print(f"Result: {cosine(num)}")
                    elif trig_choice == 'c': print(f"Result: {tangent(num)}")
                    else: print("Invalid choice.")
                
                elif choice == '8':
                    log_choice = input("Choose (a) ln, (b) lg: ").lower()
                    if log_choice == 'a': print(f"Result: {ln(num)}")
                    elif log_choice == 'b': print(f"Result: {lg(num)}")
                    else: print("Invalid choice.")
                
                elif choice == '9':
                    conv_choice = input("Choose (a) Deg to Rad, (b) Rad to Deg: ").lower()
                    if conv_choice == 'a': print(f"Result: {deg_to_rad(num)}")
                    elif conv_choice == 'b': print(f"Result: {rad_to_deg(num)}")
                    else: print("Invalid choice.")

            except ValueError:
                print("Invalid input! Please enter numerical values.")
        else:
            print("Invalid choice. Please select from the menu.")

if __name__ == "__main__":
    run_calculator()