from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from soil_formulas import calculate_water_content

class MainLayout(BoxLayout):
    def calculate(self):
        mass_of_water_str = self.ids.mass_of_water_input.text
        mass_of_solids_str = self.ids.mass_of_solids_input.text

        result = calculate_water_content(mass_of_water_str, mass_of_solids_str)

        if result is not None:
            self.ids.result_label.text = f"Water Content: {result:.2f}%"
        else:
            self.ids.result_label.text = "Invalid input"

class SoilApp(App):
    def build(self):
        return MainLayout()

if __name__ == '__main__':
    SoilApp().run()
