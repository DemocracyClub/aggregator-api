from dataclasses import dataclass, field
from typing import List, Optional

from static_data_helper import BaseDictDataclass, BaseResponse


@dataclass(eq=True, unsafe_hash=True)
class BoundaryChangeModel(BaseDictDataclass):
    change_scenario: str
    division_type: str
    new_division_official_identifier: str
    new_division_slug: str
    new_division_name: str
    new_divisionset_pmtiles_url: str
    old_division_official_identifier: str
    old_division_slug: str
    old_division_name: str
    old_divisionset_pmtiles_url: str
    related_ballots: List[str]

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            change_scenario=data["change_scenario"],
            division_type=data["division_type"],
            new_division_official_identifier=data[
                "new_division_official_identifier"
            ],
            new_division_slug=data["new_division_slug"],
            new_division_name=data["new_division_name"],
            new_divisionset_pmtiles_url=data["new_divisionset_pmtiles_url"],
            old_division_official_identifier=data[
                "old_division_official_identifier"
            ],
            old_division_slug=data["old_division_slug"],
            old_division_name=data["old_division_name"],
            old_divisionset_pmtiles_url=data["old_divisionset_pmtiles_url"],
            related_ballots=data["related_ballots"],
        )


@dataclass(eq=True, unsafe_hash=True)
class ReviewingAuthorityModel(BaseDictDataclass):
    short_name: str
    full_name: str

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            short_name=data["boundary_review_details"][
                "review_body_short_name"
            ],
            full_name=data["boundary_review_details"]["review_body_full_name"],
        )


@dataclass(eq=True, unsafe_hash=True)
class BoundaryReviewModel(BaseDictDataclass):
    id: str
    dc_stage: str
    consultation_url: str
    effective_date: str
    legislation_title: str
    organisation_name: str
    organisation_official_name: str
    reviewing_authority: ReviewingAuthorityModel
    organisation_gss: str
    boundary_changes: List[BoundaryChangeModel]

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=str(data["boundary_review_id"]),
            dc_stage=data["boundary_review_details"]["dc_stage"],
            consultation_url=data["boundary_review_details"][
                "consultation_url"
            ],
            effective_date=data["boundary_review_details"]["effective_date"],
            legislation_title=data["boundary_review_details"][
                "legislation_title"
            ],
            organisation_name=data["boundary_review_details"][
                "organisation_name"
            ],
            organisation_official_name=data["boundary_review_details"][
                "organisation_official_name"
            ],
            reviewing_authority=ReviewingAuthorityModel.from_dict(data),
            organisation_gss=data["boundary_review_details"][
                "organisation_gss"
            ],
            boundary_changes=[
                BoundaryChangeModel.from_dict(change)
                for change in data["changes"]
            ],
        )


@dataclass
class BaseBoundaryReviewsResponse(BaseResponse):
    boundary_reviews: Optional[List[BoundaryReviewModel]] = field(default=None)
