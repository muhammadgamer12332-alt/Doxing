import requests
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView


class DoxApp(App):
    def build(self):
        self.title = "OSINT Client"

        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.input_field = TextInput(
            hint_text='Введите никнейм или телефон',
            size_hint=(1, 0.1),
            multiline=False
        )
        layout.add_widget(self.input_field)

        search_btn = Button(
            text='Запустить поиск',
            size_hint=(1, 0.1),
            background_color=(0.2, 0.6, 0.8, 1)
        )
        search_btn.bind(on_press=self.perform_search)
        layout.add_widget(search_btn)

        self.output_label = Label(
            text='Результаты появятся здесь...',
            size_hint_y=None,
            valign='top',
            halign='left'
        )
        self.output_label.bind(
            texture_size=lambda instance, value: setattr(instance, 'height', value[1])
        )

        scroll = ScrollView(size_hint=(1, 0.8))
        scroll.add_widget(self.output_label)
        layout.add_widget(scroll)

        return layout

    def perform_search(self, instance):
        query = self.input_field.text.strip()
        if not query:
            self.output_label.text = "Ошибка: поле не может быть пустым."
            return

        self.output_label.text = "Сбор данных..."

        # Проверка по соцсетям (базовый OSINT)
        platforms = {
            "GitHub": f"https://github.com/{query}",
            "Twitter": f"https://twitter.com/{query}",
            "Instagram": f"https://instagram.com/{query}",
            "TikTok": f"https://tiktok.com/@{query}"
        }

        found = []
        for name, url in platforms.items():
            try:
                response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=5)
                if response.status_code == 200:
                    found.append(f"[+] {name}: {url}")
                else:
                    found.append(f"[-] {name}: не найден")
            except Exception:
                found.append(f"[!] {name}: ошибка соединения")

        self.output_label.text = "\n".join(found)


if __name__ == '__main__':
    DoxApp().run()
