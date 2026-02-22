while True:
    try:
        x = int(input("enter x"))
        y = int(input('enter y'))
    except:
        print('Error pa')
    else:
        print(x/y)
        
    
    finally:
        print('completed')


