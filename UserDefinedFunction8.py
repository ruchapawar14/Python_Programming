def BigBazar():
    print("Inside BigBazar")

    def Amul():
        print("Inside Amul Icecream parlour")
    
def main():
   BigBazar()                            # Allowed  
   Amul()                                # NameError
   BigBazar.Amul()                   # AttributeError

if __name__ == "__main__":
    main()