import sys

VERSION_A = 0
VERSION_B = 0
VERSION_C = 0
VERSION_D = 0

if __name__ == '__main__':
    if len(sys.argv) == 2:
        with open(sys.argv[0], 'r') as file: 
            data = file.read() 

            data = data.replace("VERSION_D = 0", f"VERSION_D = {sys.argv[1]}", 1)

        with open(sys.argv[0], 'w') as file: 
            data = file.write(data) 
    else:
        print(f"{VERSION_A}.{VERSION_B}.{VERSION_C}.{VERSION_D}")
