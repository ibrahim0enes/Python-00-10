def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        100 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        "Moo" + 5

def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    for operation_number in range(5):
        print(f"Testing operation {operation_number}...")
    
        try:
            garden_operations(operation_number)
        except ValueError as error:
            print(f"Caught ValueErr: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundErr {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")
        else:
            print("Operation completed successfully")

    print("\nAll error types tested successfully!")
    

if __name__ == "__main__":
    test_error_types()
