
from typing import List, Optional, Literal
from pydantic import BaseModel, Field, model_validator


AVAILABLE_CATEGORIES = [
    "vegetables",
    "fruits",
    "grains_and_millets",
    "pulses",
    "oilseeds",
    "spices",
    "plantation_crops",
    "commercial_crops",
    "flowers",
    "fodder_crops"
]


AVAILABLE_DURATIONS = [
    "short_term",
    "medium_term",
    "long_term",
    "perennial"
]


class FarmerInput(BaseModel):

    # Location
    location_method: Literal["manual", "map"]

    district: Optional[str] = None
    taluk: Optional[str] = None

    latitude: Optional[float] = Field(
        default=None, ge=-90, le=90
    )

    longitude: Optional[float] = Field(
        default=None, ge=-180, le=180
    )

    # Farmer preferences
    selected_categories: List[str] = Field(min_length=1)
    preferred_durations: List[str] = Field(min_length=1)

    # Land
    land_size_acres: float = Field(gt=0)

    land_shape: Literal[
        "regular",
        "irregular",
        "sloping",
        "terraced",
        "other"
    ]

    # Water
    water_availability: Literal[
        "rainfed",
        "borewell",
        "open_well",
        "canal",
        "multiple_sources",
        "limited",
        "other"
    ]

    # Budget
    budget: float = Field(ge=0)

    @model_validator(mode="after")
    def validate_farmer_input(self):

        if not set(self.selected_categories).issubset(
            AVAILABLE_CATEGORIES
        ):
            raise ValueError("Invalid crop category selected.")

        if not set(self.preferred_durations).issubset(
            AVAILABLE_DURATIONS
        ):
            raise ValueError("Invalid crop duration selected.")

        if self.location_method == "manual":
            if not self.district or not self.taluk:
                raise ValueError(
                    "District and taluk are required for manual location."
                )

        if self.location_method == "map":
            if self.latitude is None or self.longitude is None:
                raise ValueError(
                    "Latitude and longitude are required for map location."
                )

        return self
