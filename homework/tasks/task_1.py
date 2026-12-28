from asyncio import Task
from collections.abc import Callable, Coroutine
from typing import Any


async def await_my_func(f: Callable[..., Coroutine] | Task | Coroutine) -> Any:
    # На вход приходит одна из стадий жизненного цикла корутины, необходимо вернуть результат
    # её выполнения.

    if isinstance(f, (Task, Coroutine)):
        return await f
    if callable(f):
        return await f()
    raise ValueError('invalid argument')
