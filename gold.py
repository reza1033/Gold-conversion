while True:
    g_24 = int(input('Enter the weight of 24-karat gold:'))
    result = g_24 * 995 / 750
    print(f'Your gold weight in 18 carats is:{result:.2f}')

    cont = input('Do you want us to calculate again?(y or n)')
    if cont.lower() == 'n':
        print('Bye')
        break
