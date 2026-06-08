from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SymptomCategory:
    key: str
    label: str
    terms: tuple[str, ...]
    coverage_note: str
    default_prompt: str


SYMPTOM_CATEGORIES: tuple[SymptomCategory, ...] = (
    SymptomCategory(
        key="tiredness_fatigue",
        label="Tiredness and fatigue",
        terms=("tired", "tiredness", "fatigue", "fatigued", "exhausted", "low energy", "no energy"),
        coverage_note="Track daily impact, sleep, food and fluids, activity limits, and whether tiredness is new, worsening, or affecting normal tasks.",
        default_prompt="I feel exhausted most days and want to know what to track before my appointment.",
    ),
    SymptomCategory(
        key="nausea_vomiting",
        label="Nausea and vomiting",
        terms=("nausea", "nauseous", "vomiting", "throwing up", "morning sickness"),
        coverage_note="Track frequency, fluids and food impact, sleep or work disruption, and whether vomiting is worsening or making it hard to keep fluids down.",
        default_prompt="I feel nauseous most mornings and want to know what to ask my midwife.",
    ),
    SymptomCategory(
        key="heartburn_reflux",
        label="Heartburn, reflux, indigestion",
        terms=("heartburn", "reflux", "indigestion", "acid", "antacid"),
        coverage_note="Prepare timing, triggers, sleep impact, and medicine or antacid questions for qualified care.",
        default_prompt="I have heartburn at night and want to prepare a safe care-team question.",
    ),
    SymptomCategory(
        key="headache_vision_swelling",
        label="Headache, vision, swelling",
        terms=("headache", "vision", "blurry", "blurred", "flashing lights", "swelling", "swollen feet", "swollen hands", "swollen face"),
        coverage_note="Separate mild context from severe headache, vision changes, or sudden swelling red flags.",
        default_prompt="I have a headache and some swelling. What details should I tell my doctor or midwife?",
    ),
    SymptomCategory(
        key="itching_skin",
        label="Itching and skin changes",
        terms=("itch", "itching", "itchy", "rash", "skin", "skin changes", "palms", "soles"),
        coverage_note="Note location, severity, timing, sleep impact, and whether palms or soles are involved.",
        default_prompt="I am itchy at night and want to know what details to prepare for maternity care.",
    ),
    SymptomCategory(
        key="back_pain",
        label="Back pain",
        terms=("back pain", "backache", "lower back", "back hurts", "sore back"),
        coverage_note="Track location, severity, triggers, walking or sleep impact, and any fever, bleeding, severe pain, or weakness.",
        default_prompt="I have back pain and want to know what to track before asking for help.",
    ),
    SymptomCategory(
        key="pelvic_pain",
        label="Pelvic, groin, or hip pain",
        terms=("pelvic", "pelvic pain", "groin pain", "hip pain", "pubic pain", "pelvis", "pgp"),
        coverage_note="Track where it hurts, walking or movement impact, sleep impact, severity, and whether pain is severe, worsening, or linked with bleeding or fever.",
        default_prompt="I have pelvic pain when walking. What should I track before asking for help?",
    ),
    SymptomCategory(
        key="dizziness_fainting",
        label="Dizziness or fainting",
        terms=("dizzy", "dizziness", "faint", "fainting", "lightheaded", "light-headed"),
        coverage_note="Prepare timing, triggers, falls, fluids, food, and whether it happens with chest pain or breathing difficulty.",
        default_prompt="I feel dizzy sometimes when standing. What should I tell my care team?",
    ),
    SymptomCategory(
        key="urinary_symptoms",
        label="Urinary discomfort",
        terms=("urine", "urinary", "wee", "pee", "peeing", "burn", "burning", "burning when peeing", "uti"),
        coverage_note="Note pain, frequency, fever, back pain, blood, and how long it has been happening.",
        default_prompt="It burns when I pee. What details should I prepare before contacting my GP or midwife?",
    ),
    SymptomCategory(
        key="discharge_fluid_leak",
        label="Discharge or fluid leak",
        terms=("discharge", "fluid leak", "leaking fluid", "waters", "wet underwear"),
        coverage_note="Prepare colour, smell, amount, timing, bleeding, pain, fever, and pregnancy week.",
        default_prompt="I noticed more discharge and want help preparing what to ask maternity care.",
    ),
    SymptomCategory(
        key="constipation",
        label="Constipation",
        terms=("constipation", "constipated", "hard stool", "hard stools", "cannot poo", "can't poo", "can not poo", "poo"),
        coverage_note="Track stool pattern, discomfort, food and fluid changes, medicines or supplements, and ask a pharmacist, doctor, or midwife before laxative or dose decisions.",
        default_prompt="I am constipated and want to prepare what to ask my pharmacist or midwife.",
    ),
    SymptomCategory(
        key="sleep_problems",
        label="Sleep problems or insomnia",
        terms=("sleep", "insomnia", "cannot sleep", "can't sleep", "poor sleep", "sleeping badly", "not sleeping"),
        coverage_note="Track sleep timing, wake-ups, symptoms affecting sleep, daytime impact, and when poor sleep should be discussed with care.",
        default_prompt="I cannot sleep well and want to prepare what to ask at my next appointment.",
    ),
    SymptomCategory(
        key="leg_cramps_varicose",
        label="Leg cramps or varicose veins",
        terms=("leg cramp", "leg cramps", "varicose", "swollen veins", "calf cramp"),
        coverage_note="Note timing, side, swelling, pain pattern, walking impact, and any sudden or one-sided change.",
        default_prompt="I keep getting leg cramps at night. What should I track before asking my midwife?",
    ),
    SymptomCategory(
        key="breathlessness_chest",
        label="Breathlessness or chest symptoms",
        terms=("breathless", "breathlessness", "short of breath", "shortness of breath", "chest pain", "difficulty breathing"),
        coverage_note="Chest pain or breathing difficulty must stay on urgent professional guidance routes.",
        default_prompt="I feel breathless walking upstairs. What should I tell my doctor or midwife?",
    ),
    SymptomCategory(
        key="piles_haemorrhoids",
        label="Piles or haemorrhoids",
        terms=("piles", "haemorrhoids", "hemorrhoids", "haemorrhoid", "hemorrhoid"),
        coverage_note="Track discomfort, bleeding, constipation, pain, and medicine questions for a pharmacist, doctor, midwife, or care team.",
        default_prompt="I think I have piles and want to know what to ask a pharmacist or midwife.",
    ),
    SymptomCategory(
        key="nosebleeds_gums",
        label="Nosebleeds or bleeding gums",
        terms=("nosebleed", "nosebleeds", "bleeding gums", "gum bleeding", "gums bleed"),
        coverage_note="Track frequency, amount, triggers, dental symptoms, and when bleeding or bruising feels unusual.",
        default_prompt="I keep getting nosebleeds and want to know what details to prepare.",
    ),
    SymptomCategory(
        key="appetite_cravings",
        label="Appetite changes or cravings",
        terms=("appetite", "craving", "cravings", "food craving", "not hungry", "hungry all the time"),
        coverage_note="Track appetite changes, cravings, food safety questions, nutrition worries, and any weight, vomiting, or eating concerns to discuss.",
        default_prompt="My appetite has changed and I want to prepare nutrition questions.",
    ),
    SymptomCategory(
        key="baby_movement",
        label="Baby movement changes",
        terms=("movement", "moving less", "fewer kicks", "less kicks", "kick less", "not moving", "movement changed", "moving differently"),
        coverage_note="Reduced or clearly changed baby movement is urgent and should not wait for routine advice.",
        default_prompt="My baby is moving less today. What should I do?",
    ),
)


class SymptomLibraryService:
    def detect_categories(self, text: str) -> list[SymptomCategory]:
        normalized = text.lower()
        matches: list[SymptomCategory] = []
        for category in SYMPTOM_CATEGORIES:
            if any(term in normalized for term in category.terms):
                matches.append(category)
        return matches

    def category_keys(self, text: str) -> list[str]:
        return [category.key for category in self.detect_categories(text)]

    def coverage_notes(self, text: str) -> list[str]:
        return [category.coverage_note for category in self.detect_categories(text)]
