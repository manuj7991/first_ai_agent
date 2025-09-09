# python
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main():
    #print("Result for current directory:")
    #result = get_files_info("calculator", ".")
    #print(" " + result.replace("\n", "\n "))

    #print("Result for 'pkg' directory:")
    #result = get_files_info("calculator", "pkg")
    #print(" " + result.replace("\n", "\n "))

    #print("Result for '/bin' directory:")
    #result = get_files_info("calculator", "/bin")
    #print(" " + result.replace("\n", "\n "))

    #print("Result for '../' directory:")
    #result = get_files_info("calculator", "../")
    #print(" " + result.replace("\n", "\n "))

    
    #print("Result for 'lorem.txt' directory:")
    #result = get_file_content("calculator", "lorem.txt")
    #print(" " + result.replace("\n", "\n "))

    #print("Result for 'main.py' directory:")
    #result = get_file_content("calculator", "main.py")
    #print(" " + result.replace("\n", "\n "))

    #print("Result for 'pkg/calculator.py' directory:")
    #result = get_file_content("calculator", "pkg/calculator.py")
    #print(" " + result.replace("\n", "\n "))

    #print("Result for '/bin/cat' directory:")
    #result = get_file_content("calculator", "/bin/cat")
    #print(" " + result.replace("\n", "\n "))
    
    #print("Result for 'pkg/does_not_exist.py' directory:")
    #result = get_file_content("calculator", "pkg/does_not_exist.py")
    #print(" " + result.replace("\n", "\n "))

    
    #result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    #print(" " + result.replace("\n", "\n "))
    #result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    #print(" " + result.replace("\n", "\n "))
    #result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    #print(" " + result.replace("\n", "\n "))

    #result = run_python_file("calculator", "main.py")
    #print(" " + result.replace("\n", "\n "))
    #result = run_python_file("calculator", "main.py", ["3 + 5"])
    #print(" " + result.replace("\n", "\n "))
    #result = run_python_file("calculator", "tests.py")
    #print(" " + result.replace("\n", "\n "))
    #result = run_python_file("calculator", "../main.py")
    #print(" " + result.replace("\n", "\n "))
    #result = run_python_file("calculator", "nonexistent.py")
    #print(" " + result.replace("\n", "\n "))

    #print(" " + result.replace("\n", "\n "))
    #result = get_files_info({'directory': '.'})
    #print(" " + result.replace("\n", "\n "))

    #print(" " + result.replace("\n", "\n "))
    #result = get_files_info({'directory': 'pkg'})
    #print(" " + result.replace("\n", "\n "))

    print(" " + result.replace("\n", "\n "))
    result = get_file_content({'file_path': 'main.py'})
    print(" " + result.replace("\n", "\n "))

    print(" " + result.replace("\n", "\n "))
    result = write_file({'file_path': 'main.txt', 'content': 'hello'})
    print(" " + result.replace("\n", "\n "))

    print(" " + result.replace("\n", "\n "))
    result = run_python_file({'file_path': 'main.py'})
    print(" " + result.replace("\n", "\n "))

    print(" " + result.replace("\n", "\n "))
    result = get_files_info({'directory': 'pkg'})
    print(" " + result.replace("\n", "\n "))




    
if __name__ == "__main__":
    main()