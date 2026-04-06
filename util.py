from random import randint

special = ['!', #twelve symbols
           '@',
           '#',
           '$',
           '%',
           '^',
           '&',
           '*',
           '(',
           ')',
           '-',
           '+']

characters = ['a', #twentysix symbols
              'b',
              'c',
              'd',
              'e',
              'f',
              'g',
              'h',
              'i',
              'j',
              'k',
              'l',
              'm',
              'n',
              'o',
              'p',
              'q',
              'r',
              's',
              't',
              'u',
              'v',
              'w',
              'x',
              'y',
              'z']


def generator(length):

    password = ''
    for i in range(length):
        nsorc = randint(0, 3)
        if (nsorc == 0):
            s_rand = randint(0, 11)
            password += special[s_rand]
        elif (nsorc == 1):
            n_rand = randint(0, 9)
            n_rand_conv = str(n_rand)
            password += n_rand_conv
        elif (nsorc == 2):
            c_upper_rand = randint(0, 25)
            password += characters[c_upper_rand].upper()
        else:
            c_lower_rand = randint(0, 25)
            password += characters[c_lower_rand]

    print(f'password= {password}')
