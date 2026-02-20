from silabador import silabador
from entonar import entonacion
import sys


def run_demo(word: str) -> None:
    syllables = silabador(word)
    stressed = entonacion(syllables)
    print(f"Palabra: {word}")
    print("Sílabas:", "-".join(syllables))
    print("Acentuación:", "-".join(stressed))


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else "murciélago"
    run_demo(word)
