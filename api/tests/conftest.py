"""Fixtures compartidos para las pruebas de la API."""

import sqlite3
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from plataforma.d1 import Sentencia
from principal import crear_app

MIGRACION_0001 = (
    Path(__file__).resolve().parents[1] / "migrations" / "0001_usuarios_tickets_eventos.sql"
)


class _SentenciaSQLite:
    def __init__(self, conn: sqlite3.Connection, sql: str) -> None:
        self._conn = conn
        self._sql = sql
        self._valores: tuple[object, ...] = ()

    def bind(self, *valores: object) -> "_SentenciaSQLite":
        self._valores = valores
        return self

    def _ejecutar(self) -> list[dict[str, Any]]:
        cur = self._conn.execute(self._sql, self._valores)
        if cur.description is None:
            return []
        columnas = [col[0] for col in cur.description]
        return [dict(zip(columnas, fila, strict=True)) for fila in cur.fetchall()]

    async def first(self) -> object:
        filas = self._ejecutar()
        return filas[0] if filas else None

    async def run(self) -> object:
        filas = self._ejecutar()
        self._conn.commit()
        return {"results": filas}

    async def all(self) -> object:
        return {"results": self._ejecutar()}


class BaseSQLite:
    """Adaptador síncrono->asíncrono de SQLite en memoria con la migración 0001."""

    def __init__(self) -> None:
        self.conn = sqlite3.connect(":memory:", check_same_thread=False)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript(MIGRACION_0001.read_text(encoding="utf-8"))

    def prepare(self, sql: str) -> Sentencia:
        return _SentenciaSQLite(self.conn, sql)

    async def batch(self, sentencias: Sequence[Sentencia]) -> object:
        resultados: list[dict[str, Any]] = []
        with self.conn:
            for sentencia in sentencias:
                assert isinstance(sentencia, _SentenciaSQLite)
                resultados.append({"results": sentencia._ejecutar()})
        return resultados


@pytest.fixture
def cliente() -> TestClient:
    return TestClient(crear_app(), raise_server_exceptions=False)


@pytest.fixture
def db_sqlite() -> BaseSQLite:
    return BaseSQLite()
