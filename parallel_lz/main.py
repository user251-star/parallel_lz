
import task1 as t1
import task2 as t2
import task3 as t3

def main():
    user_choise = input('Введите 1 если task1\n Введите 2 если task2\n Введите 3 если task3\n Ввод:')
    if user_choise.lower() == '1':
        t1.main()
    elif user_choise.lower() == '2':
        t2.main()
    elif user_choise.lower() == '3':
        t3.main()
    else:
        print('не верно')
        main()


if __name__ == '__main__':
    main()