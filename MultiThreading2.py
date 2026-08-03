# multhithreading

import threading 

def Display():
    print("Inside Display : ",threading.get_ident())    # get_ident() for thread ID

def main():
    print("Inside main : ",threading.get_ident())

    tobj = threading.Thread(target=Display)              # object of thread

    tobj.start()

if __name__ == "__main__":
    main()