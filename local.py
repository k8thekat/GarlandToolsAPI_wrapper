# noqa: D100
# pyright: reportUnusedImport=false
from __future__ import annotations

import logging
from pathlib import Path
from pprint import pformat, pprint
from typing import TYPE_CHECKING

from aiohttp_client_cache.session import CachedSession
from neko_devkit import Launcher, build_parser, run_launcher, write_data_to_file

from async_garlandtools import GarlandToolsAsync as GarlandTools, IconType, Job, Language, Object
from async_garlandtools.errors import GarlandToolsKeyError

if TYPE_CHECKING:
    from async_garlandtools._types import GearResponse, ItemResponse


LOCAL_DATA_PATH: Path = Path.cwd().joinpath(".local_data")
RESPONSE_PATH: Path = Path.cwd().joinpath("_responses")
LOGGER: logging.Logger = logging.getLogger(__name__)
TIMESTAMP_FORMAT = "%d/%m | %H:%M(%Z)"


async def local_test() -> None:
    garland_tools = GarlandTools(cache_location=LOCAL_DATA_PATH)
    npc_id = 1016902  # Dreamer Egg NPC
    icon_id = 38316
    data = await garland_tools.npc(npc_id)
    print(data)
    # res = await garland_tools.item(8)
    # nodes = res["item"]["nodes"]

    # print(nodes)
    # # print(await garland_tools.node(197))
    # for node in nodes:
    #     print(node)
    #     print(await garland_tools.node(node))
    # TODO: Remove the ignore once neko_devkit is pinned to v0.2.0.
    # v0.1.0's `write_data_to_file` doesn't take a TypedDict.
    write_data_to_file(file_name="npc.json", data=data, path=RESPONSE_PATH)  # pyright: ignore[reportArgumentType]
    await garland_tools.close()


async def build() -> None:
    garland_tools = GarlandTools(cache_location=LOCAL_DATA_PATH)
    achievement = 19  # "Stick Them with the Pointy End I"
    res = await garland_tools.achievement(achievement)
    job = Job.WHITE_MAGE
    res = await garland_tools.endgame_gear(job)
    fate = 441  # "Harder, Bigger, Faster, Stronger",
    res = await garland_tools.fate(fate)
    icon_id = 2565  # Achievement, "To Crush Your Enemies IV"
    icon_type = IconType.achievement
    res = await garland_tools.icon(icon_id, icon_type)
    # https://www.garlandtools.org/files/icons/achievement/2565.png
    instance_id = 20027  # Urth's Fount
    res = await garland_tools.instance(instance_id)
    item_id = 10373
    res = await garland_tools.item(item_id)
    leve_id = 23  # "A Clogful of Camaraderie"
    res = await garland_tools.leve(leve_id)
    job = Job.DANCER
    res = await garland_tools.leveling_gear(job)
    zone = "La Noscea/Lower La Noscea"
    res = await garland_tools.map_zone(zone)
    mob_id = 18000000001446  # Gorgimera
    res = await garland_tools.mob(mob_id)
    node_id = 155  # Black Brush
    res = await garland_tools.node(node_id)
    npc_id = 1025610  # Gyotaku
    res = await garland_tools.npc(npc_id)
    quest_id = 69682  # Perfectly Awful
    res = await garland_tools.quest(quest_id)
    status_id = 2  # Stun
    res = await garland_tools.status(status_id)
    await garland_tools.close()


if __name__ == "__main__":
    # Logging section.
    LOGGER.name = "Local Logging - "
    # Add a repo's own flags to the parser, and to a `Launcher` subclass for their type def.
    _parsed_args: Launcher = build_parser().parse_known_args(namespace=Launcher())[0]
    run_launcher(_parsed_args, local=local_test, build=build)
