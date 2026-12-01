import asyncio
from contextlib import AsyncExitStack

from ozobot.evo import EvoHandle
from ozobot.linefollower import LEDMask, NamedColor


async def main():
    colors = {
        "OzoUK14": NamedColor.BLUE, "OzoUK12": NamedColor.GREEN,
        "OzoUk15": NamedColor.WHITE, "OzoUK03": NamedColor.BLUE,
        "OzoUK24": NamedColor.BLUE, "OzoUK09": NamedColor.GREEN,
        # "OzoUK19": NamedColor.WHITE, 
        # "OzoUK27": NamedColor.GREEN,
        }

    async with AsyncExitStack() as stack:
        evos = {}
        for name in colors:
            evos[name] = await stack.enter_async_context(EvoHandle(name=name))

        async with asyncio.TaskGroup() as tasks:
            await asyncio.gather(
                *(tasks.create_task(evo.set_led(LEDMask.TOP, colors[name])) for name, evo in evos.items())
            )
            await asyncio.gather(*(tasks.create_task(evo.move(50, 30)) for evo in evos.values()))
            await asyncio.gather(*(tasks.create_task(evo.rotate(180, 60)) for evo in evos.values()))
            await asyncio.gather(*(tasks.create_task(evo.move(50, 30)) for evo in evos.values()))
            await asyncio.gather(*(tasks.create_task(evo.rotate(180, 60)) for evo in evos.values()))


asyncio.run(main())