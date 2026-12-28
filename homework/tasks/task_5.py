import asyncio
from typing import Coroutine


async def limit_execution_time(coro: Coroutine, max_execution_time: float) -> None:
    # Функция принимает на вход корутину, которую необходимо запустить, однако иногда она выполняется
    # слишком долго, это время необходимо ограничить переданным на вход количеством секунд.
    #
    # Тест проверяет, что каждая переданная корутина была запущена, и все они завершились за заданное
    # время.
    #
    deadline = asyncio.timeout(max_execution_time)
    try:
        async with deadline:
            await coro
    except TimeoutError:
        if not deadline.expired():
            raise


async def limit_execution_time_many(*coros: Coroutine, max_execution_time: float) -> None:
    # Функция эквивалентна limit_execution_time, но корутин на вход приходит несколько.
    #
    deadline = asyncio.timeout(max_execution_time)
    try:
        async with deadline, asyncio.TaskGroup() as tasks:
            for coro in coros:
                tasks.create_task(coro)
    except TimeoutError:
        if not deadline.expired():
            raise

