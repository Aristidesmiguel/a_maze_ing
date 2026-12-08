from ast import literal_eval
from typing import Any
from ..errors.exceptions import ConfigError


def parser_of_data(data: str) -> dict[str, str | int | bool]:
    """
    Faz o parsing completo do conteúdo de um ficheiro de configuração.

    Lê o texto linha a linha, ignora linhas vazias e comentários (linhas
    iniciadas por ``#``), separa cada linha em chave e valor e converte
    os valores para os tipos corretos.

    :param data: conteúdo do ficheiro ``config.txt``, em texto.
    :type data: str
    :return: dicionário com todas as configurações já convertidas.
    :rtype: dict
    :raises ValueError: se alguma linha tiver um formato inválido.
    """

    new_data: list[str] = []
    configuration: dict[str, str | int | bool] = {}
    try:
        with open(data, "r") as file:
            for line in file:
                if not line[0] == "#" and not line[0] == " ":
                    new_data.append(line)
                    configuration = parse_configuration(new_data)
    except Exception as error:
        print(f"[ReadError]: {error}")
    return configuration


def convert_value(value: str) -> Any:
    """
    Converte uma string para o tipo de dados correspondente.

    A conversão é feita por esta ordem: ``bool`` (``True``/``False``),
    ``int``, ``tuple`` (valores separados por vírgula, ex.: ``10,20``)
    e, se nenhum se aplicar, mantém-se como ``str``.

    :param value: valor lido da configuração, ainda em formato de texto.
    :type value: str
    :return: valor convertido para ``int``, ``bool``, ``tuple`` ou ``str``.
    :rtype: int | bool | tuple | str
    """

    if value == "True":
        return True
    if value == "False":
        return False
    try:
        return int(value)
    except ValueError:
        pass
    if "," in value:
        try:
            number = literal_eval(f"({value})")
            if any(n < 0 for n in number):
                return None
            return number
        except (ValueError, SyntaxError):
            raise ValueError(f"invalid tuple '{value}'")
    return value


def parse_configuration(args: list[str]) -> dict[str, str | int | bool]:
    """
    Constrói um dicionário de configuração a partir de uma lista de pares.

    Cada item deve ter o formato ``CHAVE=VALOR``. Os pares são separados
    pelo primeiro ``=``, as chaves duplicadas e os valores inválidos são
    detetados, e os valores são convertidos para o tipo adequado.

    :param args: lista de strings no formato ``CHAVE=VALOR``.
    :type args: list[str]
    :return: dicionário de configuração já validado.
    :rtype: dict
    :raises ValueError: se um item não tiver ``=``, se existir uma
    chave duplicada ou se algum valor for inválido.
    """

    configuration: dict[str, str | int | bool] = {}
    for item in args:
        key, sep, value = item.partition("=")
        key, value = key.strip(), value.strip()
        if not sep or key == "" or value == "":
            raise ConfigError(f"invalid parameter {item}")
        if key in configuration:
            raise ConfigError(f"redundant item {key}")
        try:
            configuration[key] = convert_value(value)
        except ValueError as e:
            raise ConfigError(f"value error for '{key}': {e}")
    return configuration
