class Checker:
    python_positive = [
        "python",
        "backend",
        "back-end",
        "бэкенд",
        "backend-разработчик",
    ]

    python_negative = [
        "qa",
        "test",
        "тест",
        "tester",
        "devops",
        "analyst",
        "аналитик",
        "1с",
        "php",
        "java",
        "golang",
        "go ",
        "c++",
        "c#",
        "frontend",
        "верст",
        "support",
    ]
    allow_false_positive = False

    def is_python_related(self, title: str) -> bool:
        """
        Проверяет имеет ли отношение title к питону
        :param title:
        :return: True если вакансия про питон, False если точно нет. В непонятном случае allow_false_positive
        """
        t = title.lower()
        if any(word in t for word in self.python_negative):
            return False

        if any(word in t for word in self.python_positive):
            return True

        return self.allow_false_positive