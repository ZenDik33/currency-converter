        self.currency_codes = currencies
        options = sorted(currencies.keys())
        self.from_spinner.values = options
        self.to_spinner.values = options

        for label, code in currencies.items():
            if code == "USD":
                self.from_spinner.text = label
            if code == "EUR":
                self.to_spinner.text = label

        self.result_label.text = f"Доступно валют: {len(options)}"

    def show_currency_error(self, error):
        self.result_label.text = (
            "Не удалось загрузить список валют.\n"
            "Проверьте подключение к интернету.\n"
            + error[:150]
        )

    def convert(self, instance):
        try:
            amount_text = self.amount_input.text.replace(",", ".")
            amount = float(amount_text)
            if not math.isfinite(amount) or amount < 0:
                raise ValueError("Введите корректную сумму")

            from_curr = self.currency_codes.get(self.from_spinner.text)
            to_curr = self.currency_codes.get(self.to_spinner.text)
            if not from_curr or not to_curr:
                raise ValueError("Выберите обе валюты")

            self.btn.disabled = True
            self.result_label.text = "Получаем курс..."
            threading.Thread(
                target=self.convert_worker,
                args=(amount, from_curr, to_curr), daemon=True
            ).start()

        except ValueError as e:
            self.result_label.text = str(e)

    def convert_worker(self, amount, from_curr, to_curr):
        try:
            if from_curr == to_curr:
                result, date = amount, "Без конвертации"
            else:
                url = f"{API_URL}/rate/{from_curr.lower()}/{to_curr.lower()}"
                data = self.get_json(url)
                result = amount * float(data["rate"])
                date = data.get("date", "")

            Clock.schedule_once(
                lambda dt, a=amount, r=result, fc=from_curr,
                tc=to_curr, d=date:
                self.show_result(a, r, fc, tc, d)
            )

        except urllib.error.HTTPError as e:
            message = (
                f"Сервис не смог найти курс для этой пары валют "
                f"(HTTP {e.code})."
            )
            Clock.schedule_once(lambda dt, msg=message: self.show_error(msg))

        except urllib.error.URLError:
            message = (
                "Нет подключения к интернету.\n"
                "Проверьте Wi-Fi или мобильную сеть."
            )
            Clock.schedule_once(lambda dt, msg=message: self.show_error(msg))

        except Exception as e:
            message = "Не удалось получить курс.\n" + str(e)[:150]
            Clock.schedule_once(lambda dt, msg=message: self.show_error(msg))

    def show_result(self, amount, result, from_curr, to_curr, date):
        self.result_label.text = (
            f"{amount:,.2f} {from_curr}\n=\n"
            f"{result:,.2f} {to_curr}\n\nДата курса: {date}"
        )
        self.btn.disabled = False

    def show_error(self, message):
        self.result_label.text = "Ошибка:\n" + message
        self.btn.disabled = False


if __name__ == "__main__":
    ConverterApp().run()
