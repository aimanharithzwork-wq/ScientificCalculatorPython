from model import MathLogic
from view import CalculatorView
from controller import CalculatorController

def main():
    model = MathLogic()
    view = CalculatorView()
    controller = CalculatorController(model, view)
    
    controller.run()

if __name__ == "__main__":
    main()
