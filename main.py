from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from forex_python.converter import CurrencyRates

class ConverterApp(App):
    def build(self):
        self.title = "Конвертер валют"
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Поле для суммы
        layout.add_widget(Label(text="Сумма:"))
        self.amount_input = TextInput(text='100', input_filter='float')
        layout.add_widget(self.amount_input)
        
        # Поле для исходной валюты
        layout.add_widget(Label(text="Из валюты (например, USD):"))
        self.from_input = TextInput(text='USD')
        layout.add_widget(self.from_input)
        
        # Поле для целевой валюты
        layout.add_widget(Label(text="В валюту (например, EUR):"))
        self.to_input = TextInput(text='EUR')
        layout.add_widget(self.to_input)
        
        # Кнопка конвертации
        self.btn = Button(text="Конвертировать", size_hint=(1, 0.3))
        self.btn.bind(on_press=self.convert)
        layout.add_widget(self.btn)
        
        # Метка результата
        self.result_label = Label(text="Результат")
        layout.add_widget(self.result_label)
        
        return layout
    
    def convert(self, instance):
        try:
            amount = float(self.amount_input.text)
            from_curr = self.from_input.text.upper()
            to_curr = self.to_input.text.upper()
            
            c = CurrencyRates()
            result = c.convert(from_curr, to_curr, amount)
            self.result_label.text = f"{amount:.2f} {from_curr} = {result:.2f} {to_curr}"
        except Exception as e:
            self.result_label.text = "Ошибка: проверьте данные"

if __name__ == '__main__':
    ConverterApp().run()