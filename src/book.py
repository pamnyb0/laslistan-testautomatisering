from dataclasses import dataclass


# Dataclass skapar konstruktorn automatiskt. Frozen gör boken oföränderlig.
@dataclass(frozen=True)
class Book:
    id: int
    author: str
    title: str
