from typing import Optional
from pydantic import BaseModel, Field


class NamedAPIResource(BaseModel):
    name: str
    url: str


class AbilitySlot(BaseModel):
    is_hidden: bool
    slot: int
    ability: Optional[NamedAPIResource] = None


class PastAbility(BaseModel):
    generation: NamedAPIResource
    abilities: list[AbilitySlot]


class GameIndex(BaseModel):
    game_index: int
    version: NamedAPIResource


class ItemVersionDetail(BaseModel):
    rarity: int
    version: NamedAPIResource


class HeldItem(BaseModel):
    item: NamedAPIResource
    version_details: list[ItemVersionDetail]


class MoveVersionGroupDetail(BaseModel):
    level_learned_at: int
    version_group: NamedAPIResource
    move_learn_method: NamedAPIResource
    order: Optional[int] = None
    enhancement_level: Optional[int] = None


class PokemonMove(BaseModel):
    move: NamedAPIResource
    version_group_details: list[MoveVersionGroupDetail]


class HomeSprites(BaseModel):
    front_shiny: Optional[str] = None
    front_female: Optional[str] = None
    front_default: Optional[str] = None
    front_shiny_female: Optional[str] = None


class ShowdownSprites(BaseModel):
    back_shiny: Optional[str] = None
    back_female: Optional[str] = None
    front_shiny: Optional[str] = None
    back_default: Optional[str] = None
    front_female: Optional[str] = None
    front_default: Optional[str] = None
    back_shiny_female: Optional[str] = None
    front_shiny_female: Optional[str] = None


class OtherSprites(BaseModel):
    home: HomeSprites
    showdown: ShowdownSprites


class YellowSprites(BaseModel):
    back_gbc: Optional[str] = None
    back_gray: Optional[str] = None
    front_gbc: Optional[str] = None
    front_gray: Optional[str] = None
    back_default: Optional[str] = None
    front_default: Optional[str] = None
    back_transparent: Optional[str] = None
    front_transparent: Optional[str] = None
    back_transparent_gray: Optional[str] = None
    front_transparent_gray: Optional[str] = None


class RedBlueSprites(BaseModel):
    back_gray: Optional[str] = None
    front_gray: Optional[str] = None
    back_default: Optional[str] = None
    front_default: Optional[str] = None
    back_transparent: Optional[str] = None
    front_transparent: Optional[str] = None
    back_transparent_gray: Optional[str] = None
    front_transparent_gray: Optional[str] = None


class GenerationISprites(BaseModel):
    yellow: YellowSprites
    red_blue: RedBlueSprites = Field(alias="red-blue")


class IconAnimatedSprites(BaseModel):
    front_default: Optional[str] = None


class IconSprites(BaseModel):
    animated: IconAnimatedSprites
    front_default: Optional[str] = None


class BlackWhiteSprites(BaseModel):
    animated: ShowdownSprites
    back_shiny: Optional[str] = None
    back_female: Optional[str] = None
    front_shiny: Optional[str] = None
    back_default: Optional[str] = None
    front_female: Optional[str] = None
    front_default: Optional[str] = None
    back_shiny_female: Optional[str] = None
    front_shiny_female: Optional[str] = None


class GenerationVSprites(BaseModel):
    icons: IconSprites
    black_white: BlackWhiteSprites = Field(alias="black-white")


class VersionSprites(BaseModel):
    generation_i: GenerationISprites = Field(alias="generation-i")
    generation_v: GenerationVSprites = Field(alias="generation-v")


class Sprites(BaseModel):
    other: OtherSprites
    versions: VersionSprites
    back_shiny: Optional[str] = None
    back_female: Optional[str] = None
    front_shiny: Optional[str] = None
    back_default: Optional[str] = None
    front_female: Optional[str] = None
    front_default: Optional[str] = None
    back_shiny_female: Optional[str] = None
    front_shiny_female: Optional[str] = None


class Cries(BaseModel):
    latest: Optional[str] = None
    legacy: Optional[str] = None


class Stat(BaseModel):
    base_stat: int
    effort: int
    stat: NamedAPIResource


class PastStat(BaseModel):
    generation: NamedAPIResource
    stats: list[Stat]


class PokemonType(BaseModel):
    slot: int
    type: NamedAPIResource


class PastType(BaseModel):
    generation: NamedAPIResource
    types: list[PokemonType]


class Pokemon(BaseModel):
    id: int
    name: str
    base_experience: int
    height: int
    is_default: bool
    order: int
    weight: int
    abilities: list[AbilitySlot]
    past_abilities: list[PastAbility]
    forms: list[NamedAPIResource]
    game_indices: list[GameIndex]
    held_items: list[HeldItem]
    location_area_encounters: str
    moves: list[PokemonMove]
    species: NamedAPIResource
    sprites: Sprites
    cries: Cries
    stats: list[Stat]
    past_stats: list[PastStat]
    types: list[PokemonType]
    past_types: list[PastType]