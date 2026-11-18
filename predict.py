import json

def calculate(kms):
    try :
        with open("params.json", "r") as file:
            data = json.load(file)
            estimated_price = kms * data['theta1'] + data['theta0']
            print(estimated_price)
    except:
        print('invalid file')

def main():
    try :
        kms = int(input('how much kms? :' ))
        price = calculate(kms)
    except valueError :
        print('please enter a valid number')
if __name__ == '__main__':
    main()