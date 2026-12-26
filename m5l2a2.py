class employee:

    def __init__(self):
        print("i am a constructer")

    def __del__(self):
        print("i am a destructor")

def creat_object():
    print("object creating...")
    obj = employee()
    print("object formed...")
    return obj

print("i am calling the function")

store = creat_object()
print("program is finished...")







