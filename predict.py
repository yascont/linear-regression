import json
from pathlib import Path

PARAMS_FILE = Path(__file__).resolve().with_name("params.json")

def calculate(kms):
    try :
        with PARAMS_FILE.open("r") as file:
            data = json.load(file)
            estimated_price = data['theta0'] + (data['theta1'] * kms)
            print(estimated_price)
    except:
        print('invalid file')

def main():
    try :
        kms = int(input('enter your car\'s mileage :' ))
        price = calculate(kms)
    except :
        print('please enter a valid number')
if __name__ == '__main__':
    main()
