from silabador import silabador
from entonar import entonacion


def run_demo(word: str) -> None:
    syllables = silabador(word)
    stressed = entonacion(syllables)
    print(f"Palabra: {word}")
    print("Sílabas:", "-".join(syllables))
    print("Acentuación:", "-".join(stressed))


if __name__ == "__main__":
    run_demo("murcielago")
