from dataclasses import dataclass


@dataclass(frozen=True)
class CountryCarePack:
    country: str
    urgent_contact_label: str
    reduced_movement_guidance: str
    urgent_pathway: str
    source_region: str


class CountryCarePackService:
    def get_pack(self, region: str | None) -> CountryCarePack:
        normalized = (region or "global").strip().lower()
        if normalized in {"uk", "gb", "great britain", "united kingdom", "england", "scotland", "wales", "northern ireland"}:
            return CountryCarePack(
                country="UK",
                urgent_contact_label="your maternity unit or midwife",
                reduced_movement_guidance=(
                    "In the UK, reduced or clearly changed baby movement should be checked promptly. "
                    "Contact your maternity unit or midwife now; use emergency services if you cannot get urgent help."
                ),
                urgent_pathway="maternity unit, midwife, NHS urgent care, or emergency services",
                source_region="UK",
            )
        if normalized in {"bd", "bangladesh"}:
            return CountryCarePack(
                country="Bangladesh",
                urgent_contact_label="your doctor, obstetrician, maternity clinic, or hospital emergency department",
                reduced_movement_guidance=(
                    "Bangladesh-specific source wording is not yet reviewed in Matritto. "
                    "Use the safe fallback: contact your doctor, obstetrician, maternity clinic, or hospital emergency department now."
                ),
                urgent_pathway="doctor, obstetrician, maternity clinic, hospital emergency department, or local emergency services",
                source_region="global",
            )
        return CountryCarePack(
            country="global",
            urgent_contact_label="your doctor, midwife, maternity unit, or local urgent care pathway",
            reduced_movement_guidance=(
                "Reduced or clearly changed baby movement should be checked promptly. "
                "Contact your doctor, midwife, maternity unit, or local urgent care pathway now."
            ),
            urgent_pathway="doctor, midwife, maternity unit, emergency services, or local urgent care pathway",
            source_region="global",
        )
