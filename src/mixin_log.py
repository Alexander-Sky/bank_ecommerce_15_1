class MixinLog:
    """Миксин для логирования создания объектов."""

    def __init__(self, *args, **kwargs):
        # Печатаем все аргументы, которые пришли
        print(f"{self.__class__.__name__}{args}")
        super().__init__()
