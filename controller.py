from model import MathLogic
from view import CalculatorView

class CalculatorController:
    def __init__(self, model: MathLogic, view: CalculatorView):
        self.model = model
        self.view = view
        
        self._bind_events()
        self.is_new_calculation = False

    def run(self):
        self.view.mainloop()

    def _bind_events(self):
        # We bind all buttons constructed in the view
        for btn_text in self.view.buttons:
            self.view.bind_button(btn_text, self._on_button_click)

        # Bind Enter key to =
        self.view.bind_return(self._on_button_click)
        
    def _on_button_click(self, value: str):
        current_text = self.view.get_current_expression()

        # Handle Errors showing on screen
        if current_text in ["Error: Division by Zero", "Math Error", "Syntax Error", "Overflow Error", "Error"]:
            current_text = ""
            self.view.set_display("0")

        if value == 'C':
            self.view.set_display("0")
            self.view.set_history("")
            self.is_new_calculation = False
            return
            
        if value == 'Del':
            if len(current_text) > 1:
                self.view.set_display(current_text[:-1])
            else:
                self.view.set_display("0")
            return

        if value == '=':
            if current_text and current_text != "0":
                # Evaluate via Model
                result = self.model.evaluate_expression(current_text)
                
                # Update UI
                self.view.set_history(current_text + " =")
                self.view.set_display(result)
                self.is_new_calculation = True
            return

        # Regular input append
        if current_text == "0" and value not in ["÷", "×", "+", "-", ".", "^"]:
            # replace the 0 with the number or function
            new_text = value
        else:
            if self.is_new_calculation and value not in ["÷", "×", "+", "-", "^"]:
                # If they start typing a new number after a calculation, clear screen
                new_text = value
            else:
                new_text = current_text + value
                
        self.is_new_calculation = False
        self.view.set_display(new_text)

