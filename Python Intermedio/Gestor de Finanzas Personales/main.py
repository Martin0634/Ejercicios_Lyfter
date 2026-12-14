from interfaces import main_interface

def main():
    try:
        main_interface()
    except Exception as err:
        print(f"Something went wrong. {err}")

if __name__ == '__main__':
    main()
