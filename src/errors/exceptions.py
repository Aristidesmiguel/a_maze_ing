class GenError(Exception):
    def __init__(self, msg: str = "No errors found") -> None:
        Exception.__init__(self, msg)


class ConfigError(GenError):
    def __init__(self, msg: str = "No errors found") -> None:
        super().__init__(msg)
