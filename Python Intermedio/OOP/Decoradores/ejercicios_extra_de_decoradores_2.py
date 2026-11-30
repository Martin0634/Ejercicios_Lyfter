user_logged_in = False

def requires_login(func):
    def wrapper(*args):
        if not user_logged_in:
            raise PermissionError("User not logged in. Please log in first.")
        else:
            return func(*args)
    return wrapper

@requires_login
def view_profile():
    print("Showing user profile.")

def main():
    try:
        view_profile()
    except PermissionError as err:
        print(f"Access denied. {err}")

if __name__ == '__main__':
    main()