class MixinLog:
    """Миксин для логирования создания объектов."""

    def __init__(self, *args, **kwargs):
        """Выводит информацию о создании объекта."""
        super().__init__(*args, **kwargs)
        print(f"{self.__class__.__name__}{args}")

    def __repr__(self) -> str:
        """Строковое представление для логирования."""
        return f"{self.__class__.__name__}(...)"