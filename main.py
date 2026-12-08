import json
import math
import threading
import urllib.request
import urllib.error

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner


API_URL = "https://api.frankfurter.dev/v2"


class ConverterApp(App):

    def build(self):
        self.title = "Конвертер валют"
        self.currency_codes = {}

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=12
        )

        layout.add_widget(Label(
            text="КОНВЕРТЕР ВАЛЮТ",
            font_size=24,
            size_hint=(1, 0.8)
        ))

        # Сумма
        layout.add_widget(Label(
            text="Введите сумму:",
            size_hint=(1, 0.4)
        ))

        self.amount_input = TextInput(
            text="100",
            input_filter="float",
            multiline=False,
            size_hint=(1, 0.8)
        )
        layout.add_widget(self.amount_input)

        # Исходная валюта
        layout.add_widget(Label(
            text="Из какой валюты:",
            size_hint=(1, 0.4)
        ))

        self.from_spinner = Spinner(
            text="Загрузка валют...",
            values=[],
            size_hint=(1, 0.8)
        )
        layout.add_widget(self.from_spinner)

        # Целевая валюта
        layout.add_widget(Label(
            text="В какую валюту:",
            size_hint=(1, 0.4)
        ))

        self.to_spinner = Spinner(
            text="Загрузка валют...",
            values=[],
            size_hint=(1, 0.8)
        )
        layout.add_widget(self.to_spinner)

        # Кнопка
        self.btn = Button(
            text="Конвертировать",
            size_hint=(1, 0.8)
        )
        self.btn.bind(on_press=self.convert)
        layout.add_widget(self.btn)

        # Результат
        self.result_label = Label(
            text="Выберите валюты и введите сумму",
            halign="center",
            valign="middle",
            size_hint=(1, 1)
        )
        self.result_label.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        layout.add_widget(self.result_label)

        # Загружаем список валют
        threading.Thread(
            target=self.load_currencies,
            daemon=True
        ).start()

        return layout

    def get_json(self, url):
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "CurrencyConverter/1.0"}
        )

        with urllib.request.urlopen(
            request, timeout=20
        ) as response:
            return json.loads(
                response.read().decode("utf-8")
            )

    def load_currencies(self):
        try:
            data = self.get_json(
                API_URL + "/currencies"
            )

            currencies = {}

            for item in data:
                code = item["iso_code"]
                name = item["name"]

                # Название + код валюты
                label = f"{name} ({code})"

                currencies[label] = code

            Clock.schedule_once(
                lambda dt: self.show_currencies(currencies)
            )

        except Exception as e:
            Clock.schedule_once(
                lambda dt: self.show_currency_error(str(e))
            )

    def show_currencies(self, currencies):
        self.currency_codes = currencies

        options = sorted(currencies.keys())

        self.from_spinner.values = options
        self.to_spinner.values = options

        # Валюты по умолчанию
        for label, code in currencies.items():
            if code == "USD":
                self.from_spinner.text = label

            if code == "EUR":
                self.to_spinner.text = label

        self.result_label.text = (
            f"Доступно валют: {len(options)}"
        )

    def show_currency_error(self, error):
        self.result_label.text = (
            "Не удалось загрузить список валют.\n"
            "Проверьте подключение к интернету.\n"
            + error[:150]
        )

    def convert(self, instance):

        try:
            amount_text = self.amount_input.text.replace(
                ",", "."
            )
            amount = float(amount_text)

            if not math.isfinite(amount) or amount < 0:
                raise ValueError(
                    "Введите корректную сумму"
                )

            from_curr = self.currency_codes.get(
                self.from_spinner.text
            )

            to_curr = self.currency_codes.get(
                self.to_spinner.text
            )

            if not from_curr or not to_curr:
                raise ValueError(
                    "Выберите обе валюты"
                )

            self.btn.disabled = True
            self.result_label.text = "Получаем курс..."

            threading.Thread(
                target=self.convert_worker,
                args=(amount, from_curr, to_curr),
                daemon=True
            ).start()

        except ValueError as e:
            self.result_label.text = str(e)

    def convert_worker(self, amount, from_curr, to_curr):

        try:
            if from_curr == to_curr:
                result = amount
                date = "Без конвертации"

            else:
                url = (
                    f"{API_URL}/rate/"
                    f"{from_curr.lower()}/"
                    f"{to_curr.lower()}"
                )

                data = self.get_json(url)

                rate = float(data["rate"])
                result = amount * rate
                date = data.get("date", "")

            Clock.schedule_once(
                lambda dt: self.show_result(
                    amount,
                    result,
                    from_curr,
                    to_curr,
                    date
                )
            )

        except urllib.error.HTTPError as e:
            message = (
                f"Сервис не смог найти курс "
                f"для этой пары валют (HTTP {e.code})."
            )

            Clock.schedule_once(
                lambda dt: self.show_error(message)
            )

        except urllib.error.URLError:
            message = (
                "Нет подключения к интернету.\n"
                "Проверьте Wi-Fi или мобильную сеть."
            )

            Clock.schedule_once(
                lambda dt: self.show_error(message)
            )

        except Exception as e:
            message = (
                "Не удалось получить курс.\n"
                + str(e)[:150]
            )

            Clock.schedule_once(
                lambda dt: self.show_error(message)
            )

    def show_result(
        self, amount, result,
        from_curr, to_curr, date
    ):
        self.result_label.text = (
            f"{amount:,.2f} {from_curr}\n"
            f"=\n"
            f"{result:,.2f} {to_curr}\n"
            f"\nДата курса: {date}"
        )

        self.btn.disabled = False

    def show_error(self, message):
        self.result_label.text = "Ошибка:\n" + message
        self.btn.disabled = False


if __name__ == "__main__":
    ConverterApp().run()
