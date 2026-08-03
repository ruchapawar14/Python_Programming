def Display(*Data):                  # * for variable no of arguments 
    print(Data)
    print(type(Data))

def main():
    Display(10,20,30,40,50.50,False,"Python")

    

if __name__ == "__main__":
    main()